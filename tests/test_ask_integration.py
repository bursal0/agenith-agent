"""End-to-end /ask flow with real services and scripted fake Gemini calls."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from agent.brain import Brain
from agent.memory_manager import MemoryManager
from agent.orchestrator import Orchestrator
from agent.registry import Registry
from api.auth_dependencies import AuthDependencies
from api.conversation_endpoints import create_conversation_router
from api.document_endpoints import create_document_router
from api.endpoints import create_router
from fakes import (
    TEST_SECRET_KEY,
    FakeEmbeddingService,
    FakeLLMService,
    build_document_service,
)
from memory.sqlalchemy_conversation_store import SQLAlchemyConversationStore
from models.llm_response import LLMResponse
from models.tool_call import ToolCall
from pdf_factory import build_pdf
from services.hybrid_retriever import HybridRetriever
from services.reranker import LLMReranker
from services.token_service import TokenService
from tools.document_analysis import DocumentAnalysisTool
from tools.list_documents import ListDocumentsTool
from tools.search_documents import SearchDocumentsTool

COOKIE_NAME = "agenith_access_token"


class ScriptedGemini(FakeLLMService):
    """Routes to search_documents first, then answers from the tool output."""

    def __init__(self):
        super().__init__(default="Gelir yüzde yirmi arttı [1].")
        self.routing_prompts: list[str] = []

    async def generate_with_tools(self, prompt, tool_definitions, executions):
        self.routing_prompts.append(prompt)
        if not executions:
            return LLMResponse(
                tool_calls=[
                    ToolCall(
                        call_id="c1",
                        name="search_documents",
                        arguments={"question": "Gelir ne kadar arttı?"},
                    )
                ]
            )
        return LLMResponse(text=executions[-1].tool_result.output["answer"])


def build_app(tmp_path):
    embedding = FakeEmbeddingService()
    session_factory, service, alice_id, bob_id = build_document_service(
        tmp_path,
        embedding_service=embedding,
    )
    llm = ScriptedGemini()
    retriever = HybridRetriever(
        document_service=service,
        embedding_service=embedding,
        reranker=LLMReranker(llm),
        top_k=2,
        rerank_candidates=4,
        enable_rerank=False,
    )
    registry = Registry()
    registry.register(SearchDocumentsTool(service, retriever, llm))
    registry.register(DocumentAnalysisTool(service, llm, 8000, 12))
    registry.register(ListDocumentsTool(service))
    orchestrator = Orchestrator(
        Brain(registry, llm, document_catalog=service),
        registry,
        4,
        MemoryManager(SQLAlchemyConversationStore(session_factory), max_messages=10),
    )
    token_service = TokenService(TEST_SECRET_KEY, access_token_expire_minutes=30)
    auth = AuthDependencies(session_factory, token_service, COOKIE_NAME)
    app = FastAPI()
    app.include_router(create_router(orchestrator, auth.get_current_user, service))
    app.include_router(create_document_router(service, auth.get_current_user))
    app.include_router(create_conversation_router(session_factory, auth.get_current_user))
    client = TestClient(app)
    client.cookies.set(COOKIE_NAME, token_service.create_access_token(alice_id))
    return client, llm


def test_ask_with_document_scope_returns_sources_steps_and_persists_them(tmp_path) -> None:
    client, llm = build_app(tmp_path)
    finance = client.post(
        "/documents",
        files={
            "file": (
                "finans.pdf",
                build_pdf(["Giris sayfasi", "Gelir yuzde yirmi artti bu yil"]),
                "application/pdf",
            )
        },
    ).json()
    client.post(
        "/documents",
        files={"file": ("diger.pdf", build_pdf(["Gelir hakkinda baska bilgi"]), "application/pdf")},
    )

    response = client.post(
        "/ask",
        data={"message": "Gelir ne kadar arttı?", "document_ids": str(finance["id"])},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["response"] == "Gelir yüzde yirmi arttı [1]."
    assert body["documents"] == []
    # Only the cited passage [1] is returned, even though two were retrieved.
    assert len(body["sources"]) == 1
    assert {source["filename"] for source in body["sources"]} == {"finans.pdf"}
    assert body["sources"][0]["index"] == 1
    assert body["sources"][0]["page"] == 2
    assert body["steps"] == [
        {
            "tool": "search_documents",
            "arguments": {"question": "Gelir ne kadar arttı?"},
            "success": True,
            "summary": "2 passages retrieved",
        }
    ]
    assert f"id={finance['id']} (finans.pdf)" in llm.routing_prompts[0]

    conversations = client.get("/conversations").json()
    assert conversations[0]["title"] == "Gelir ne kadar arttı?"
    detail = client.get(f"/conversations/{body['session_id']}").json()
    assistant = detail["messages"][1]
    assert assistant["sources"] == body["sources"]
    assert assistant["steps"] == body["steps"]


def test_ask_with_file_ingests_it_and_reports_the_document(tmp_path) -> None:
    client, _ = build_app(tmp_path)

    response = client.post(
        "/ask",
        data={"message": "Gelir ne kadar arttı?"},
        files={"file": ("yeni.pdf", build_pdf(["Gelir yuzde yirmi artti"]), "application/pdf")},
    )

    assert response.status_code == 200
    body = response.json()
    assert [document["filename"] for document in body["documents"]] == ["yeni.pdf"]
    assert body["sources"][0]["document_id"] == body["documents"][0]["id"]
    assert [d["filename"] for d in client.get("/documents").json()] == ["yeni.pdf"]
