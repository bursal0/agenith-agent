import json
import logging
import re
from typing import Any, Protocol

from prompts.rerank_prompt import build_rerank_prompt

logger = logging.getLogger(__name__)

_CODE_FENCE = re.compile(r"```(?:json)?", re.IGNORECASE)


class TextGenerator(Protocol):
    async def generate(self, prompt: str) -> str: ...


def parse_rerank_response(text: str, passage_count: int) -> dict[int, float] | None:
    """Extract {passage_index: score} from an LLM reply.

    Tolerates code fences and prose around the JSON array, string numbers and
    out-of-range scores (clamped to 0-10). Invalid or duplicate entries are
    skipped. Returns None when nothing usable is found.
    """
    cleaned = _CODE_FENCE.sub("", text or "")
    start, end = cleaned.find("["), cleaned.rfind("]")
    if start == -1 or end <= start:
        return None

    try:
        items: Any = json.loads(cleaned[start : end + 1])
    except json.JSONDecodeError:
        return None

    if not isinstance(items, list):
        return None

    scores: dict[int, float] = {}
    for item in items:
        if not isinstance(item, dict):
            continue
        try:
            index = int(item["index"])
            score = float(item["score"])
        except (KeyError, TypeError, ValueError):
            continue
        if 0 <= index < passage_count and index not in scores and score == score:
            scores[index] = min(max(score, 0.0), 10.0)

    return scores or None


class LLMReranker:
    """Reorder retrieval candidates with an LLM relevance judgement."""

    def __init__(self, llm_service: TextGenerator, max_passage_chars: int = 1500):
        self._llm_service = llm_service
        self._max_passage_chars = max_passage_chars

    async def rerank(
        self,
        question: str,
        passages: list[str],
    ) -> list[tuple[int, float | None]] | None:
        """Return (passage_index, score 0-10) best first, or None on failure.

        Passages the model did not score keep their original order after the
        scored ones, with a score of None.
        """
        if not passages:
            return []

        prompt = build_rerank_prompt(
            question,
            [passage[: self._max_passage_chars] for passage in passages],
        )
        try:
            reply = await self._llm_service.generate(prompt)
        except Exception:
            logger.warning("LLM reranking failed; using fused order.", exc_info=True)
            return None

        scores = parse_rerank_response(reply, len(passages))
        if scores is None:
            logger.warning("LLM reranking reply could not be parsed.")
            return None

        scored = sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))
        unscored = [
            (index, None) for index in range(len(passages)) if index not in scores
        ]
        return [*scored, *unscored]
