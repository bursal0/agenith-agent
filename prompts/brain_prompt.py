from collections.abc import Sequence
from dataclasses import dataclass

from models.conversation_state import ConversationMessage

MAX_LISTED_DOCUMENTS = 50


@dataclass(frozen=True)
class LibraryEntry:
    """The minimal document information the Brain needs for routing."""

    id: int
    filename: str
    page_count: int


def _format_library(library: Sequence[LibraryEntry]) -> str:
    if not library:
        return "The user's document library is empty."

    lines = [
        f"- id={entry.id}: {entry.filename} ({entry.page_count} pages)"
        for entry in library[:MAX_LISTED_DOCUMENTS]
    ]
    if len(library) > MAX_LISTED_DOCUMENTS:
        lines.append(
            f"- … and {len(library) - MAX_LISTED_DOCUMENTS} more "
            "(use list_documents to see all)"
        )
    return "\n".join(lines)


def _format_scope(
    library: Sequence[LibraryEntry],
    scope_ids: Sequence[int],
) -> str:
    if not scope_ids:
        return (
            "No specific documents were selected: document tools search the "
            "whole library."
        )

    names = {entry.id: entry.filename for entry in library}
    selected = ", ".join(
        f"id={document_id} ({names.get(document_id, 'unknown')})"
        for document_id in scope_ids
    )
    return (
        f"The user selected these documents for this request: {selected}. "
        "Document tools are automatically restricted to them; when the user "
        'says "this document" or "the file", they mean these.'
    )


def build_routing_prompt(
    user_input: str,
    conversation_messages: list[ConversationMessage],
    library: Sequence[LibraryEntry] = (),
    scope_ids: Sequence[int] = (),
) -> str:
    history = "\n".join(
        f"{message.role.value}: {message.content}"
        for message in conversation_messages
    )

    if not history:
        history = "No prior conversation is available."

    return f"""
You are Agenith, an AI assistant that answers questions about the user's PDF
document library and can also chat normally.

User's document library:
{_format_library(library)}

Document scope for this request:
{_format_scope(library, scope_ids)}

How to use the tools:
- search_documents: for specific questions, facts, numbers, definitions or
  anything that a few relevant passages can answer. Pass a self-contained
  question (resolve pronouns using the conversation history).
- document_analysis: for tasks that need a whole document, such as summaries,
  overviews, key points, structure or critiques. Pass document_id when more
  than one document could be meant and none is selected.
- list_documents: when the user asks what they have uploaded.
- If the user asks about documents but the library is empty, tell them to
  upload a PDF first instead of calling a tool.
- For greetings and general questions unrelated to the documents, answer
  directly without tools.
- If a tool fails, read its error, then either retry with corrected arguments
  or explain the problem to the user.

How to answer:
- Answer in the same language as the user's current request.
- Keep the [n] citation markers from search_documents output exactly as they
  are, next to the statements they support. Never invent citation numbers.
- If the tool output says the information is not in the documents, say so
  honestly instead of guessing.
- If a required detail is missing, ask the user a concise question.

Conversation history:
{history}

Current user request:
{user_input}
""".strip()
