import asyncio
from datetime import UTC, datetime

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from api.endpoints import create_router, parse_document_ids
from api.health_endpoints import create_health_router
from core.exceptions import LLMServiceError
from database.models import User
from fakes import build_document_service
from models.agent_response import AgentResponse
from models.agent_trace import AgentStep, SourceReference
from pdf_factory import build_pdf


class FakeOrchestrator:
    def __init__(self):
        self.context = None

    async def run(self, context):
        self.context = context
        return AgentResponse(
            response=f"Yanıt: {context.user_input} [1]",
            sources=[
                SourceReference(
                    index=1,
                    document_id=1,
                    filename="a.pdf",
                    page=2,
                    snippet="snippet",
                    score=0.8,
                )
            ],
            steps=[
                AgentStep(
                    tool="search_documents",
                    arguments={"question": "q"},
                    success=True,
                    summary="1 passages retrieved",
                )
            ],
        )


class FailingOrchestrator:
    async def run(self, context):
        raise LLMServiceError("service unavailable")


def reject_anonymous_user() -> User:
    raise HTTPException(status_code=401, detail="Authentication required.")


@pytest.fixture
def system(tmp_path):
    _, service, alice_id, bob_id = build_document_service(tmp_path)

    def current_user() -> User:
        return User(
            id=alice_id,
            email="alice@example.com",
            password_hash="not-returned",
            created_at=datetime.now(UTC),
        )

    def build_client(orchestrator, get_current_user=current_user) -> TestClient:
        app = FastAPI()
        app.include_router(create_router(orchestrator, get_current_user, service))
        return TestClient(app)

    return build_client, service, alice_id, bob_id


def ingest(service, user_id, name="doc.pdf"):
    return asyncio.run(
        service.ingest(user_id, name, "application/pdf", build_pdf(["text"]))
    )


def test_ask_returns_response_sources_and_steps(system) -> None:
    build_client, _, alice_id, _ = system
    orchestrator = FakeOrchestrator()

    response = build_client(orchestrator).post("/ask", data={"message": "Merhaba"})

    assert response.status_code == 200
    body = response.json()
    assert body["response"] == "Yanıt: Merhaba [1]"
    assert body["session_id"]
    assert body["sources"][0] == {
        "index": 1,
        "document_id": 1,
        "filename": "a.pdf",
        "page": 2,
        "snippet": "snippet",
        "score": 0.8,
    }
    assert body["steps"][0]["tool"] == "search_documents"
    assert body["documents"] == []
    assert orchestrator.context.user_id == alice_id
    assert orchestrator.context.document_ids == []


def test_ask_requires_an_authenticated_user(system) -> None:
    build_client, _, _, _ = system
    response = build_client(
        FakeOrchestrator(),
        get_current_user=reject_anonymous_user,
    ).post("/ask", data={"message": "Merhaba"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required."


def test_ask_accepts_repeated_and_comma_separated_document_ids(system) -> None:
    build_client, service, alice_id, _ = system
    ids = [ingest(service, alice_id, f"{n}.pdf").id for n in range(3)]
    orchestrator = FakeOrchestrator()
    client = build_client(orchestrator)

    repeated = client.post(
        "/ask",
        data={"message": "q", "document_ids": [str(ids[0]), str(ids[1])]},
    )
    assert repeated.status_code == 200
    assert orchestrator.context.document_ids == [ids[0], ids[1]]

    comma = client.post(
        "/ask",
        data={"message": "q", "document_ids": f"{ids[2]}, {ids[0]}"},
    )
    assert comma.status_code == 200
    assert orchestrator.context.document_ids == [ids[2], ids[0]]


def test_ask_rejects_invalid_or_foreign_document_ids(system) -> None:
    build_client, service, _, bob_id = system
    bob_document = ingest(service, bob_id)
    client = build_client(FakeOrchestrator())

    invalid = client.post("/ask", data={"message": "q", "document_ids": "abc"})
    foreign = client.post(
        "/ask",
        data={"message": "q", "document_ids": str(bob_document.id)},
    )

    assert invalid.status_code == 422
    assert foreign.status_code == 404


def test_ask_ingests_an_uploaded_pdf_and_scopes_to_it(system) -> None:
    build_client, service, alice_id, _ = system
    orchestrator = FakeOrchestrator()

    response = build_client(orchestrator).post(
        "/ask",
        data={"message": "PDF sorusu"},
        files={"file": ("ornek.pdf", build_pdf(["Merhaba dunya"]), "application/pdf")},
    )

    assert response.status_code == 200
    documents = response.json()["documents"]
    assert [document["filename"] for document in documents] == ["ornek.pdf"]
    assert documents[0]["page_count"] == 1
    assert orchestrator.context.document_ids == [documents[0]["id"]]
    assert [d.id for d in service.list_for_user(alice_id)] == [documents[0]["id"]]


def test_ask_rejects_non_pdf_uploads(system) -> None:
    build_client, _, _, _ = system
    response = build_client(FakeOrchestrator()).post(
        "/ask",
        data={"message": "Merhaba"},
        files={"file": ("not.txt", b"text", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only PDF files are accepted."


def test_ask_converts_llm_errors_to_bad_gateway(system) -> None:
    build_client, _, _, _ = system
    response = build_client(FailingOrchestrator()).post(
        "/ask",
        data={"message": "Merhaba"},
    )

    assert response.status_code == 502


def test_parse_document_ids() -> None:
    assert parse_document_ids(None) == []
    assert parse_document_ids(["1,2", "3", " ", "2"]) == [1, 2, 3]
    with pytest.raises(ValueError):
        parse_document_ids(["0"])


def test_health_reports_status_and_version() -> None:
    app = FastAPI()
    app.include_router(create_health_router())

    assert TestClient(app).get("/health").json() == {
        "status": "ok",
        "version": "1.0.0",
    }
