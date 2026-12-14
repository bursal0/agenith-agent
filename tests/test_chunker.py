import pytest

from models.retrieval import PageText
from pdf_factory import build_pdf
from services.chunker import TextChunker
from services.pdf_loader import PDFLoader


def test_chunks_never_cross_page_boundaries() -> None:
    chunker = TextChunker(chunk_size=40, chunk_overlap=10)
    pages = [
        PageText(1, "alpha " * 20),
        PageText(2, ""),
        PageText(3, "beta " * 3),
    ]

    chunks = chunker.chunk_pages(pages)

    assert {chunk.page_number for chunk in chunks} == {1, 3}
    assert all("beta" not in chunk.text for chunk in chunks if chunk.page_number == 1)
    assert [chunk.chunk_index for chunk in chunks] == list(range(len(chunks)))
    assert all(len(chunk.text) <= 40 for chunk in chunks)


def test_consecutive_chunks_overlap() -> None:
    text = " ".join(f"w{index:03d}" for index in range(60))
    chunker = TextChunker(chunk_size=50, chunk_overlap=15)

    pieces = chunker.split_text(text)

    assert len(pieces) > 2
    for previous, current in zip(pieces, pieces[1:]):
        assert previous.split()[-1] in current.split()[:4]
    assert pieces[-1].endswith("w059")


def test_short_page_becomes_a_single_chunk() -> None:
    assert TextChunker(1200, 200).split_text("  short text  ") == ["short text"]


def test_chunker_rejects_invalid_settings() -> None:
    with pytest.raises(ValueError):
        TextChunker(chunk_size=10, chunk_overlap=10)


def test_pdf_loader_returns_page_numbered_text() -> None:
    pages = PDFLoader().load_pages(build_pdf(["First page", "", "Third page"]))

    assert [(page.page_number, page.text) for page in pages] == [
        (1, "First page"),
        (2, ""),
        (3, "Third page"),
    ]
