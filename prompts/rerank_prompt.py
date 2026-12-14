def build_rerank_prompt(question: str, passages: list[str]) -> str:
    passage_text = "\n\n".join(
        f"[{index}]\n{passage}" for index, passage in enumerate(passages)
    )

    return f"""
You are a search relevance judge. Score how well each passage helps answer the
question, from 0 (irrelevant) to 10 (directly answers it).
The passages may be in a different language than the question; judge meaning,
not wording.

Question:
{question}

Passages:
{passage_text}

Return only a JSON array with one object per passage, for example:
[{{"index": 0, "score": 7}}, {{"index": 1, "score": 2}}]
""".strip()
