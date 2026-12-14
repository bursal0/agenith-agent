import asyncio
from pathlib import Path

import pytest
from sqlalchemy import func, select

from core.exceptions import (
    DocumentNotFoundError,
    DocumentTooLargeError,
    InvalidDocumentError,
    LLMServiceError,
)
from database.models import DocumentChunk
from fakes import FakeEmbeddingService, build_document_service
from pdf_factory import build_pdf

PDF_TYPE = "application/pdf"


def ingest(service, user_id: int, pages: list[str], filename: str = "report.pdf"):
    return asyncio.run(service.ingest(user_id, filename, PDF_TYPE, build_pdf(pages)))


def test_ingest_stores_file_chunks_and_metadata(tmp_path) -> None:
    session_factory, service, alice_id, _ = build_document_service(tmp_path)

    document = ingest(service, alice_id, ["Revenue grew strongly.", "", "Costs fell."])

    assert document.filename == "report.pdf"
    assert document.page_count == 3
    assert document.chunk_count == 2
    assert document.size_bytes > 0
    stored = Path(document.stored_path)
    assert stored.exists()
    assert stored.parent == tmp_path / "uploads" / str(alice_id)
    chunks = service.load_chunks(alice_id)
    assert [(chunk.page, chunk.text) for chunk in chunks] == [
        (1, "Revenue grew strongly."),
        (3, "Costs fell."),
    ]
    assert all(len(chunk.embedding) == 32 * 4 for chunk in chunks)


def test_ingest_embeds_in_batches_of_at_most_100(tmp_path) -> None:
    embedding_service = FakeEmbeddingService()
    _, service, alice_id, _ = build_document_service(
        tmp_path,
        embedding_service=embedding_service,
        chunk_size=20,
        chunk_overlap=0,
    )
    long_page = " ".join(f"word{index}" for index in range(500))

    document = ingest(service, alice_id, [long_page])

    assert document.chunk_count > 100
    assert max(embedding_service.batch_sizes) <= 100
    assert sum(embedding_service.batch_sizes) == document.chunk_count


@pytest.mark.parametrize(
    ("content_type", "data", "error"),
    [
        ("text/plain", build_pdf(["x"]), InvalidDocumentError),
        (PDF_TYPE, b"not a pdf at all", InvalidDocumentError),
        (PDF_TYPE, b"%PDF-1.4 broken", InvalidDocumentError),
        (PDF_TYPE, build_pdf(["", ""]), InvalidDocumentError),
        (PDF_TYPE, b"%PDF" + b"0" * 2048, DocumentTooLargeError),
    ],
)
def test_ingest_rejects_invalid_uploads(tmp_path, content_type, data, error) -> None:
    _, service, alice_id, _ = build_document_service(tmp_path, max_upload_bytes=1024 + 512)

    with pytest.raises(error):
        asyncio.run(service.ingest(alice_id, "x.pdf", content_type, data))

    assert service.list_for_user(alice_id) == []
    assert not any((tmp_path / "uploads").rglob("*.pdf"))


def test_embedding_failure_is_reported_as_llm_error_and_saves_nothing(tmp_path) -> None:
    _, service, alice_id, _ = build_document_service(
        tmp_path,
        embedding_service=FakeEmbeddingService(fail=True),
    )

    with pytest.raises(LLMServiceError):
        ingest(service, alice_id, ["Some text"])

    assert service.list_for_user(alice_id) == []
    assert not any((tmp_path / "uploads").rglob("*.pdf"))


def test_users_cannot_see_or_delete_each_others_documents(tmp_path) -> None:
    _, service, alice_id, bob_id = build_document_service(tmp_path)
    alice_document = ingest(service, alice_id, ["Alice secret"], "alice.pdf")
    ingest(service, bob_id, ["Bob notes"], "bob.pdf")

    assert [d.filename for d in service.list_for_user(alice_id)] == ["alice.pdf"]
    assert [c.text for c in service.load_chunks(bob_id)] == ["Bob notes"]
    assert service.load_chunks(bob_id, [alice_document.id]) == []
    with pytest.raises(DocumentNotFoundError):
        service.delete_for_user(bob_id, alice_document.id)
    with pytest.raises(DocumentNotFoundError):
        service.get_for_user(bob_id, alice_document.id)

    assert len(service.list_for_user(alice_id)) == 1


def test_delete_removes_file_and_rows(tmp_path) -> None:
    session_factory, service, alice_id, _ = build_document_service(tmp_path)
    document = ingest(service, alice_id, ["One", "Two"])

    service.delete_for_user(alice_id, document.id)

    assert service.list_for_user(alice_id) == []
    assert not Path(document.stored_path).exists()
    with session_factory() as session:
        assert session.scalar(select(func.count()).select_from(DocumentChunk)) == 0


def test_list_is_newest_first(tmp_path) -> None:
    _, service, alice_id, _ = build_document_service(tmp_path)
    ingest(service, alice_id, ["first"], "first.pdf")
    ingest(service, alice_id, ["second"], "second.pdf")

    assert [d.filename for d in service.list_for_user(alice_id)] == [
        "second.pdf",
        "first.pdf",
    ]


def test_unsafe_filenames_are_reduced_to_their_base_name(tmp_path) -> None:
    _, service, alice_id, _ = build_document_service(tmp_path)

    document = ingest(service, alice_id, ["text"], "../../etc/evil.pdf")

    assert document.filename == "evil.pdf"
