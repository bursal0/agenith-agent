from models.retrieval import RetrievedChunk


def build_search_answer_prompt(question: str, passages: list[RetrievedChunk]) -> str:
    passage_text = "\n\n".join(
        f"[{index}] {passage.filename}, page {passage.page}\n{passage.text}"
        for index, passage in enumerate(passages, start=1)
    )

    return f"""
Answer the question using only the numbered document passages below.

Rules:
- Cite every factual statement with the passage number in square brackets,
  e.g. [1] or [2][3]. Only use numbers that exist below.
- If the passages do not contain the answer, say clearly that the information
  is not in the documents. Do not guess and do not use outside knowledge.
- Answer in the same language as the question, directly and concisely.

Passages:
{passage_text}

Question:
{question}
""".strip()
