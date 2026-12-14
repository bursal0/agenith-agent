import asyncio

from fakes import FakeEmbeddingService, FakeLLMService, build_document_service
from models.context import Context
from models.tool_arguments import (
    DocumentAnalysisArguments,
    ListDocumentsArguments,
    SearchDocumentsArguments,
)
from pdf_factory import build_pdf
from services.hybrid_retriever import HybridRetriever
from services.reranker import LLMReranker
from tools.document_analysis import DocumentAnalysisTool
from tools.list_documents import ListDocumentsTool
from tools.search_documents import NOT_FOUND_ANSWER, SearchDocumentsTool


def setup(tmp_path, llm: FakeLLMService | None = None):
    embedding = FakeEmbeddingService()
    _, service, alice_id, bob_id = build_document_service(tmp_path, embedding_service=embedding)
    llm = llm or FakeLLMService()
    retriever = HybridRetriever(
        document_service=service,
        embedding_service=embedding,
        reranker=LLMReranker(llm),
        top_k=3,
        rerank_candidates=5,
        enable_rerank=False,
    )
    return service, retriever, llm, alice_id, bob_id


def ingest(service, user_id, pages, name="report.pdf"):
    return asyncio.run(
        service.ingest(user_id, name, "application/pdf", build_pdf(pages))
    )


def test_search_documents_returns_cited_answer_and_sources(tmp_path) -> None:
    service, retriever, llm, alice_id, _ = setup(tmp_path, FakeLLMService(default="Revenue grew 20% [1]."))
    document = ingest(service, alice_id, ["Intro page", "Revenue grew twenty percent"])
    tool = SearchDocumentsTool(service, retriever, llm)

    result = asyncio.run(
        tool.execute(
            Context(user_input="q", user_id=alice_id),
            SearchDocumentsArguments(question="How much did revenue grow?"),
        )
    )

    assert result.success is True
    assert result.output["answer"] == "Revenue grew 20% [1]."
    first = result.output["sources"][0]
    assert first["index"] == 1
    assert first["document_id"] == document.id
    assert first["filename"] == "report.pdf"
    assert first["page"] == 2
    assert first["snippet"] == "Revenue grew twenty percent"
    assert isinstance(first["score"], float)
    assert result.summary.endswith("passages retrieved")
    prompt = llm.prompts[-1]
    assert "[1] report.pdf, page 2" in prompt
    assert "not in the documents" in prompt


def test_search_documents_respects_the_user_selected_scope(tmp_path) -> None:
    service, retriever, llm, alice_id, _ = setup(tmp_path)
    ingest(service, alice_id, ["revenue in first"], "first.pdf")
    second = ingest(service, alice_id, ["revenue in second"], "second.pdf")
    tool = SearchDocumentsTool(service, retriever, llm)

    result = asyncio.run(
        tool.execute(
            Context(user_input="q", user_id=alice_id, document_ids=[second.id]),
            SearchDocumentsArguments(question="revenue"),
        )
    )

    assert {source["filename"] for source in result.output["sources"]} == {"second.pdf"}


def test_search_documents_reports_empty_library_and_foreign_ids(tmp_path) -> None:
    service, retriever, llm, alice_id, bob_id = setup(tmp_path)
    tool = SearchDocumentsTool(service, retriever, llm)

    empty = asyncio.run(
        tool.execute(
            Context(user_input="q", user_id=alice_id),
            SearchDocumentsArguments(question="anything"),
        )
    )
    alice_document = ingest(service, alice_id, ["secret"])
    ingest(service, bob_id, ["bob text"])
    foreign = asyncio.run(
        tool.execute(
            Context(user_input="q", user_id=bob_id),
            SearchDocumentsArguments(question="secret", document_ids=[alice_document.id]),
        )
    )

    assert empty.success is False
    assert "empty" in empty.error
    assert foreign.success is False
    assert "do not exist" in foreign.error
    assert llm.prompts == []


def test_search_documents_without_matches_answers_honestly(tmp_path) -> None:
    service, retriever, llm, alice_id, _ = setup(tmp_path)
    ingest(service, alice_id, ["apples and pears"])
    retriever._embedding_service.fail = True  # BM25 only: no lexical match
    tool = SearchDocumentsTool(service, retriever, llm)

    result = asyncio.run(
        tool.execute(
            Context(user_input="q", user_id=alice_id),
            SearchDocumentsArguments(question="quantum chromodynamics"),
        )
    )

    assert result.success is True
    assert result.output == {"answer": NOT_FOUND_ANSWER, "sources": []}


def test_document_analysis_map_reduces_a_single_document(tmp_path) -> None:
    service, _, llm, alice_id, _ = setup(tmp_path)
    document = ingest(service, alice_id, ["alpha " * 30, "beta " * 30, "gamma " * 30])
    tool = DocumentAnalysisTool(service, llm, group_chars=200, max_groups=12)

    result = asyncio.run(
        tool.execute(
            Context(user_input="Summarize", user_id=alice_id),
            DocumentAnalysisArguments(instruction="Summarize"),
        )
    )

    assert result.success is True
    assert result.output["documents"] == [{"id": document.id, "filename": "report.pdf"}]
    # Three map calls (one per page-sized group) plus one reduce call.
    assert len(llm.prompts) == 4
    assert "Intermediate analyses" in llm.prompts[-1]
    assert "[report.pdf, page 2]" in "".join(llm.prompts)


def test_document_analysis_bounds_the_number_of_llm_calls(tmp_path) -> None:
    service, _, llm, alice_id, _ = setup(tmp_path)
    ingest(service, alice_id, [f"page {index} " + "text " * 40 for index in range(30)])
    tool = DocumentAnalysisTool(service, llm, group_chars=100, max_groups=3)

    asyncio.run(
        tool.execute(
            Context(user_input="Summarize", user_id=alice_id),
            DocumentAnalysisArguments(instruction="Summarize"),
        )
    )

    assert len(llm.prompts) <= 3 + 1


def test_document_analysis_asks_which_document_when_ambiguous(tmp_path) -> None:
    service, _, llm, alice_id, bob_id = setup(tmp_path)
    first = ingest(service, alice_id, ["one"], "one.pdf")
    ingest(service, alice_id, ["two"], "two.pdf")
    tool = DocumentAnalysisTool(service, llm, group_chars=8000, max_groups=12)

    ambiguous = asyncio.run(
        tool.execute(
            Context(user_input="Summarize", user_id=alice_id),
            DocumentAnalysisArguments(instruction="Summarize"),
        )
    )
    scoped = asyncio.run(
        tool.execute(
            Context(user_input="Summarize", user_id=alice_id, document_ids=[first.id]),
            DocumentAnalysisArguments(instruction="Summarize"),
        )
    )
    foreign = asyncio.run(
        tool.execute(
            Context(user_input="Summarize", user_id=bob_id),
            DocumentAnalysisArguments(instruction="Summarize", document_id=first.id),
        )
    )

    assert ambiguous.success is False
    assert "one.pdf" in ambiguous.error and "two.pdf" in ambiguous.error
    assert scoped.success is True
    assert scoped.output["documents"][0]["filename"] == "one.pdf"
    assert len(llm.prompts) == 1  # one group -> a single direct call
    assert foreign.success is False


def test_list_documents_returns_the_users_library(tmp_path) -> None:
    service, _, _, alice_id, bob_id = setup(tmp_path)
    ingest(service, alice_id, ["text"], "mine.pdf")
    tool = ListDocumentsTool(service)

    mine = asyncio.run(
        tool.execute(Context(user_input="q", user_id=alice_id), ListDocumentsArguments())
    )
    theirs = asyncio.run(
        tool.execute(Context(user_input="q", user_id=bob_id), ListDocumentsArguments())
    )

    assert [item["filename"] for item in mine.output["documents"]] == ["mine.pdf"]
    assert theirs.output == {"documents": []}
