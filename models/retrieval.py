from dataclasses import dataclass

from pydantic import BaseModel


@dataclass(frozen=True)
class PageText:
    """Extracted text of one PDF page; page numbers start at 1."""

    page_number: int
    text: str


@dataclass(frozen=True)
class TextChunk:
    """A page-bounded passage produced by the chunker before persistence."""

    chunk_index: int
    page_number: int
    text: str


@dataclass(frozen=True)
class StoredChunk:
    """A persisted chunk loaded for retrieval, including its raw embedding."""

    chunk_id: int
    document_id: int
    filename: str
    page: int
    text: str
    embedding: bytes


class RetrievedChunk(BaseModel):
    """A passage selected by hybrid retrieval for answering a question."""

    document_id: int
    filename: str
    page: int
    text: str
    score: float
