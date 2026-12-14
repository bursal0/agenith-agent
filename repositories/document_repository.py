from collections.abc import Sequence

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from database.models import Document, DocumentChunk
from models.retrieval import StoredChunk


class DocumentRepository:
    """Read and write user-owned documents and their chunks.

    Every query is filtered by ``user_id`` so one user can never read another
    user's documents, even when a document id is guessed.
    """

    def __init__(self, session: Session):
        self._session = session

    def create(
        self,
        user_id: int,
        filename: str,
        stored_path: str,
        page_count: int,
        size_bytes: int,
        chunks: Sequence[DocumentChunk],
    ) -> Document:
        document = Document(
            user_id=user_id,
            filename=filename,
            stored_path=stored_path,
            page_count=page_count,
            chunk_count=len(chunks),
            size_bytes=size_bytes,
        )
        document.chunks.extend(chunks)
        self._session.add(document)
        self._session.flush()
        return document

    def get_for_user(self, document_id: int, user_id: int) -> Document | None:
        statement = select(Document).where(
            Document.id == document_id,
            Document.user_id == user_id,
        )
        return self._session.scalar(statement)

    def list_for_user(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> list[Document]:
        statement = select(Document).where(Document.user_id == user_id)
        if document_ids:
            statement = statement.where(Document.id.in_(document_ids))

        statement = statement.order_by(Document.created_at.desc(), Document.id.desc())
        return list(self._session.scalars(statement))

    def chunk_signature(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> tuple[int, int]:
        """Return (max chunk id, chunk count) for the scope; cheap cache key."""
        statement = (
            select(func.max(DocumentChunk.id), func.count(DocumentChunk.id))
            .join(Document, Document.id == DocumentChunk.document_id)
            .where(Document.user_id == user_id)
        )
        if document_ids:
            statement = statement.where(Document.id.in_(document_ids))

        max_id, count = self._session.execute(statement).one()
        return int(max_id or 0), int(count or 0)

    def list_chunks_for_user(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> list[StoredChunk]:
        statement = (
            select(DocumentChunk, Document.filename)
            .join(Document, Document.id == DocumentChunk.document_id)
            .where(Document.user_id == user_id)
            .order_by(Document.id, DocumentChunk.chunk_index)
        )
        if document_ids:
            statement = statement.where(Document.id.in_(document_ids))

        return [
            StoredChunk(
                chunk_id=chunk.id,
                document_id=chunk.document_id,
                filename=filename,
                page=chunk.page_number,
                text=chunk.text,
                embedding=chunk.embedding,
            )
            for chunk, filename in self._session.execute(statement)
        ]

    def delete(self, document: Document) -> None:
        # Bulk-delete chunks first so their embeddings are not loaded into
        # memory just to be removed (SQLite foreign keys are off by default).
        self._session.execute(
            delete(DocumentChunk).where(DocumentChunk.document_id == document.id)
        )
        self._session.delete(document)
        self._session.flush()
