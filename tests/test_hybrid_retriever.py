import asyncio

from fakes import FakeEmbeddingService, FakeLLMService, build_document_service
from pdf_factory import build_pdf
from services.hybrid_retriever import HybridRetriever
from services.reranker import LLMReranker

PAGES = [
    "The cafeteria serves lunch at noon every weekday.",
    "Quarterly revenue grew twenty percent thanks to new customers.",
    "The parking garage closes at midnight.",
    "Employee vacation policy allows twenty days per year.",
]


def build(tmp_path, llm: FakeLLMService | None = None, enable_rerank: bool = False, embedding=None):
    embedding = embedding or FakeEmbeddingService()
    _, service, alice_id, bob_id = build_document_service(tmp_path, embedding_service=embedding)
    document = asyncio.run(
        service.ingest(alice_id, "handbook.pdf", "application/pdf", build_pdf(PAGES))
    )
    llm = llm or FakeLLMService()
    retriever = HybridRetriever(
        document_service=service,
        embedding_service=embedding,
        reranker=LLMReranker(llm),
        top_k=2,
        rerank_candidates=4,
        enable_rerank=enable_rerank,
    )
    return retriever, service, document, alice_id, bob_id, llm


def test_hybrid_retrieval_returns_the_relevant_page_first(tmp_path) -> None:
    retriever, _, document, alice_id, _, _ = build(tmp_path)

    results = asyncio.run(retriever.retrieve(alice_id, "How much did revenue grow?"))

    assert len(results) == 2
    assert results[0].page == 2
    assert results[0].document_id == document.id
    assert results[0].filename == "handbook.pdf"
    assert 0 < results[0].score <= 1


def test_retrieval_is_isolated_per_user_and_scope(tmp_path) -> None:
    retriever, service, document, alice_id, bob_id, _ = build(tmp_path)
    other = asyncio.run(
        service.ingest(alice_id, "other.pdf", "application/pdf", build_pdf(["revenue revenue"]))
    )

    assert asyncio.run(retriever.retrieve(bob_id, "revenue")) == []
    scoped = asyncio.run(retriever.retrieve(alice_id, "revenue", [other.id]))
    assert {result.document_id for result in scoped} == {other.id}
    assert asyncio.run(retriever.retrieve(bob_id, "revenue", [document.id])) == []


def test_llm_rerank_reorders_candidates(tmp_path) -> None:
    llm = FakeLLMService()
    retriever, _, _, alice_id, _, _ = build(tmp_path, llm=llm, enable_rerank=True)

    async def generate(prompt: str) -> str:
        llm.prompts.append(prompt)
        passages = prompt.split("Passages:")[1].split("Return only")[0]
        blocks = [block for block in passages.strip().split("\n\n") if block]
        # Give the top score to whichever candidate holds the vacation page.
        best = next(i for i, block in enumerate(blocks) if "vacation" in block)
        return f'[{{"index": {best}, "score": 10}}]'

    llm.generate = generate
    results = asyncio.run(retriever.retrieve(alice_id, "twenty revenue vacation"))

    assert results[0].page == 4
    assert results[0].score == 1.0
    assert "search relevance judge" in llm.prompts[0]


def test_rerank_failure_falls_back_to_fused_order(tmp_path) -> None:
    llm = FakeLLMService(default="sorry, no JSON")
    retriever, _, _, alice_id, _, _ = build(tmp_path, llm=llm, enable_rerank=True)

    results = asyncio.run(retriever.retrieve(alice_id, "How much did revenue grow?"))

    assert results[0].page == 2
    assert len(llm.prompts) == 1


def test_dense_failure_falls_back_to_bm25(tmp_path) -> None:
    embedding = FakeEmbeddingService()
    retriever, _, _, alice_id, _, _ = build(tmp_path, embedding=embedding)
    embedding.fail = True

    results = asyncio.run(retriever.retrieve(alice_id, "parking garage"))

    assert results[0].page == 3


def test_index_cache_is_reused_and_invalidated_by_new_documents(tmp_path) -> None:
    retriever, service, _, alice_id, _, _ = build(tmp_path)
    calls = []
    original = service.load_chunks

    def counting_load(*args, **kwargs):
        calls.append(args)
        return original(*args, **kwargs)

    service.load_chunks = counting_load
    asyncio.run(retriever.retrieve(alice_id, "revenue"))
    asyncio.run(retriever.retrieve(alice_id, "parking"))
    assert len(calls) == 1

    asyncio.run(
        service.ingest(alice_id, "new.pdf", "application/pdf", build_pdf(["new text"]))
    )
    asyncio.run(retriever.retrieve(alice_id, "revenue"))
    assert len(calls) == 2
