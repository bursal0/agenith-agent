import asyncio
import logging
from collections.abc import Sequence
from pathlib import Path
from uuid import uuid4

from core.exceptions import (
    DocumentNotFoundError,
    DocumentTooLargeError,
    InvalidDocumentError,
    LLMServiceError,
)
from database.models import Document, DocumentChunk
from database.session import SessionFactory
from models.retrieval import PageText, StoredChunk, TextChunk
from repositories.document_repository import DocumentRepository
from services.chunker import TextChunker
from services.embedding import RETRIEVAL_DOCUMENT, EmbeddingService
from services.pdf_loader import PDFLoader
from services.vector_store import encode_embedding

logger = logging.getLogger(__name__)

ACCEPTED_CONTENT_TYPES = frozenset({"application/pdf", "application/x-pdf"})
PDF_MAGIC = b"%PDF"
EMBEDDING_BATCH_SIZE = 100


class DocumentService:
    """Business rules for a user's persistent PDF library.

    Ingestion pipeline: validate -> extract pages -> chunk -> embed -> save
    file -> persist rows. The file is written only after the expensive steps
    succeed, and removed again if the database write fails.
    """

    def __init__(
        self,
        session_factory: SessionFactory,
        pdf_loader: PDFLoader,
        chunker: TextChunker,
        embedding_service: EmbeddingService,
        upload_dir: str | Path,
        max_upload_bytes: int,
    ):
        self._session_factory = session_factory
        self._pdf_loader = pdf_loader
        self._chunker = chunker
        self._embedding_service = embedding_service
        self._upload_dir = Path(upload_dir)
        self._max_upload_bytes = max_upload_bytes

    @property
    def max_upload_bytes(self) -> int:
        return self._max_upload_bytes

    def validate_upload(self, content_type: str | None, data: bytes) -> None:
        if content_type not in ACCEPTED_CONTENT_TYPES:
            raise InvalidDocumentError("Only PDF files are accepted.")

        if len(data) > self._max_upload_bytes:
            limit_mb = self._max_upload_bytes // (1024 * 1024)
            raise DocumentTooLargeError(f"PDF files must be at most {limit_mb} MB.")

        if not data.startswith(PDF_MAGIC):
            raise InvalidDocumentError("The uploaded file is not a valid PDF.")

    async def ingest(
        self,
        user_id: int,
        filename: str | None,
        content_type: str | None,
        data: bytes,
    ) -> Document:
        self.validate_upload(content_type, data)
        pages = await asyncio.to_thread(self._extract_pages, data)
        chunks = self._chunker.chunk_pages(pages)
        if not chunks:
            raise InvalidDocumentError(
                "The PDF does not contain extractable text "
                "(scanned documents are not supported)."
            )

        embeddings = await self._embed_chunks(chunks)
        stored_path = await asyncio.to_thread(self._save_file, user_id, data)

        try:
            with self._session_factory() as session:
                document = DocumentRepository(session).create(
                    user_id=user_id,
                    filename=self._safe_filename(filename),
                    stored_path=str(stored_path),
                    page_count=len(pages),
                    size_bytes=len(data),
                    chunks=[
                        DocumentChunk(
                            chunk_index=chunk.chunk_index,
                            page_number=chunk.page_number,
                            text=chunk.text,
                            embedding=encode_embedding(embedding),
                        )
                        for chunk, embedding in zip(chunks, embeddings)
                    ],
                )
                session.commit()
                return document
        except Exception:
            stored_path.unlink(missing_ok=True)
            raise

    def list_for_user(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> list[Document]:
        with self._session_factory() as session:
            return DocumentRepository(session).list_for_user(user_id, document_ids)

    def get_for_user(self, user_id: int, document_id: int) -> Document:
        with self._session_factory() as session:
            document = DocumentRepository(session).get_for_user(document_id, user_id)

        if document is None:
            raise DocumentNotFoundError("Document was not found.")

        return document

    def delete_for_user(self, user_id: int, document_id: int) -> None:
        with self._session_factory() as session:
            repository = DocumentRepository(session)
            document = repository.get_for_user(document_id, user_id)
            if document is None:
                raise DocumentNotFoundError("Document was not found.")

            stored_path = Path(document.stored_path)
            try:
                repository.delete(document)
                session.commit()
            except Exception:
                session.rollback()
                raise

        try:
            stored_path.unlink(missing_ok=True)
        except OSError:
            logger.warning("Could not delete stored file %s", stored_path)

    def chunk_signature(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> tuple[int, int]:
        with self._session_factory() as session:
            return DocumentRepository(session).chunk_signature(user_id, document_ids)

    def load_chunks(
        self,
        user_id: int,
        document_ids: Sequence[int] | None = None,
    ) -> list[StoredChunk]:
        with self._session_factory() as session:
            return DocumentRepository(session).list_chunks_for_user(
                user_id,
                document_ids,
            )

    def _extract_pages(self, data: bytes) -> list[PageText]:
        try:
            return self._pdf_loader.load_pages(data)
        except Exception as error:
            raise InvalidDocumentError(
                "The PDF could not be read. It may be damaged or encrypted."
            ) from error

    async def _embed_chunks(self, chunks: list[TextChunk]) -> list[list[float]]:
        texts = [chunk.text for chunk in chunks]
        embeddings: list[list[float]] = []

        try:
            for start in range(0, len(texts), EMBEDDING_BATCH_SIZE):
                batch = texts[start : start + EMBEDDING_BATCH_SIZE]
                embeddings.extend(
                    await asyncio.to_thread(
                        self._embedding_service.embed_many,
                        batch,
                        RETRIEVAL_DOCUMENT,
                    )
                )
        except Exception as error:
            raise LLMServiceError("Embedding request failed.") from error

        if len(embeddings) != len(chunks):
            raise LLMServiceError("Embedding service returned an unexpected count.")

        return embeddings

    def _save_file(self, user_id: int, data: bytes) -> Path:
        directory = self._upload_dir / str(user_id)
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{uuid4().hex}.pdf"
        path.write_bytes(data)
        return path

    @staticmethod
    def _safe_filename(filename: str | None) -> str:
        name = Path(filename or "").name.strip()
        if not name:
            return "document.pdf"

        return name[:255]
