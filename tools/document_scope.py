from collections.abc import Sequence

from database.models import Document


def describe_documents(documents: Sequence[Document]) -> str:
    """One line per document, used in tool errors so the LLM can recover."""
    if not documents:
        return "The library is empty."

    return "Available documents: " + "; ".join(
        f"id={document.id} {document.filename}" for document in documents
    )


def document_summary(document: Document) -> dict[str, object]:
    return {
        "id": document.id,
        "filename": document.filename,
        "page_count": document.page_count,
        "chunk_count": document.chunk_count,
        "created_at": document.created_at.isoformat(),
    }


def narrow_scope(requested: Sequence[int], context_scope: Sequence[int]) -> list[int]:
    """Combine ids the LLM asked for with the scope the user selected.

    The user's selection is a hard boundary: LLM-requested ids outside of it
    are ignored, and an empty intersection falls back to the user's scope.
    """
    requested_ids = list(dict.fromkeys(requested))
    if not context_scope:
        return requested_ids

    narrowed = [
        document_id for document_id in requested_ids if document_id in context_scope
    ]
    return narrowed or list(dict.fromkeys(context_scope))
