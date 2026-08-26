def build_chunk_analysis_prompt(user_request: str, chunk: str) -> str:
    return f"""
Analyze the document chunk below according to the user's request.
Use only information contained in this chunk.
Do not invent information that is not present in the chunk.
Remember that this chunk may represent only part of the full document.
Write the analysis in the same language as the user's request.

User request:
{user_request}

Document chunk:
{chunk}
""".strip()


def build_final_analysis_prompt(
    user_request: str,
    analyses: list[str],
) -> str:
    analysis_text = "\n\n".join(
        f"[Analysis {index}]\n{analysis}"
        for index, analysis in enumerate(analyses, start=1)
    )

    if not analysis_text:
        analysis_text = "No chunk analyses were produced."

    return f"""
Create one coherent final document analysis using the intermediate analyses below.
Follow the user's requested format and language.
Combine the analyses, reduce unnecessary repetition, and do not invent information that is not present in them.

User request:
{user_request}

Intermediate analyses:
{analysis_text}
""".strip()
