def build_pdf_qa_prompt(question: str, relevant_chunks: list[str]) -> str:
    context_text = "\n\n".join(
        f"[Context {index}]\n{chunk}"
        for index, chunk in enumerate(relevant_chunks, start=1)
    )

    if not context_text:
        context_text = "No relevant context was found in the document."

    return f"""
Answer the user's question using only the relevant document context below.
Do not invent information that is not present in the context.
If the context is insufficient, clearly say that the document does not provide enough information.
Answer directly, clearly, and in the same language as the user's question.
Do not repeat the full context unnecessarily.

Relevant document context:
{context_text}

User question:
{question}
""".strip()
