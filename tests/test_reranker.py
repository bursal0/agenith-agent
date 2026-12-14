import asyncio

from services.reranker import LLMReranker, parse_rerank_response


def test_parse_accepts_code_fences_and_surrounding_prose() -> None:
    reply = 'Here you go:\n```json\n[{"index": 1, "score": 9}, {"index": 0, "score": "3"}]\n```'

    assert parse_rerank_response(reply, 2) == {1: 9.0, 0: 3.0}


def test_parse_clamps_scores_and_skips_invalid_entries() -> None:
    reply = (
        '[{"index": 0, "score": 15}, {"index": 1, "score": -2}, '
        '{"index": 9, "score": 5}, {"index": "x", "score": 1}, "junk", '
        '{"index": 0, "score": 1}]'
    )

    assert parse_rerank_response(reply, 2) == {0: 10.0, 1: 0.0}


def test_parse_returns_none_for_unusable_replies() -> None:
    assert parse_rerank_response("I cannot help with that.", 3) is None
    assert parse_rerank_response("[not json]", 3) is None
    assert parse_rerank_response('{"index": 0}', 3) is None
    assert parse_rerank_response("[]", 3) is None


class ScriptedLLM:
    def __init__(self, reply: str | Exception):
        self.reply = reply

    async def generate(self, prompt: str) -> str:
        if isinstance(self.reply, Exception):
            raise self.reply
        return self.reply


def test_rerank_orders_by_score_and_appends_unscored_passages() -> None:
    reranker = LLMReranker(ScriptedLLM('[{"index": 2, "score": 8}, {"index": 0, "score": 4}]'))

    result = asyncio.run(reranker.rerank("q", ["a", "b", "c"]))

    assert result == [(2, 8.0), (0, 4.0), (1, None)]


def test_rerank_returns_none_when_the_llm_fails_or_replies_badly() -> None:
    failing = LLMReranker(ScriptedLLM(RuntimeError("boom")))
    garbled = LLMReranker(ScriptedLLM("no json here"))

    assert asyncio.run(failing.rerank("q", ["a", "b"])) is None
    assert asyncio.run(garbled.rerank("q", ["a", "b"])) is None
