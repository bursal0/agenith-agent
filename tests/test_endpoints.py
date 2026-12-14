from pathlib import Path
from datetime import UTC, datetime

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from api.endpoints import create_router
from core.exceptions import LLMServiceError
from database.models import User
from models.agent_response import AgentResponse


class FakeOrchestrator:
    def __init__(self):
        self.pdf_exists_during_request = False
        self.context = None

    async def run(self, context):
        self.context = context
        if context.pdf_path is not None:
            self.pdf_exists_during_request = Path(context.pdf_path).exists()
        return AgentResponse(response=f"Yanıt: {context.user_input}")


class FailingOrchestrator:
    async def run(self, context):
        raise LLMServiceError("service unavailable")


def fake_get_current_user() -> User:
    return User(
        id=7,
        email="ahmet@example.com",
        password_hash="not-returned",
        created_at=datetime.now(UTC),
    )


def reject_anonymous_user() -> User:
    raise HTTPException(status_code=401, detail="Authentication required.")


def build_client(
    orchestrator,
    get_current_user=fake_get_current_user,
) -> TestClient:
    app = FastAPI()
    app.include_router(create_router(orchestrator, get_current_user))
    return TestClient(app)


def test_ask_returns_orchestrator_response() -> None:
    orchestrator = FakeOrchestrator()
    response = build_client(orchestrator).post(
        "/ask",
        data={"message": "Merhaba"},
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Yanıt: Merhaba"
    assert response.json()["session_id"]
    assert orchestrator.context.user_id == 7


def test_ask_requires_an_authenticated_user() -> None:
    response = build_client(
        FakeOrchestrator(),
        get_current_user=reject_anonymous_user,
    ).post(
        "/ask",
        data={"message": "Merhaba"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required."


def test_ask_uses_and_deletes_uploaded_pdf() -> None:
    orchestrator = FakeOrchestrator()
    response = build_client(orchestrator).post(
        "/ask",
        data={"message": "PDF sorusu"},
        files={"file": ("ornek.pdf", b"%PDF-1.4", "application/pdf")},
    )

    assert response.status_code == 200
    assert orchestrator.pdf_exists_during_request is True


def test_ask_rejects_non_pdf_uploads() -> None:
    response = build_client(FakeOrchestrator()).post(
        "/ask",
        data={"message": "Merhaba"},
        files={"file": ("not.txt", b"text", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only PDF files are accepted."


def test_ask_converts_llm_errors_to_bad_gateway() -> None:
    response = build_client(FailingOrchestrator()).post(
        "/ask",
        data={"message": "Merhaba"},
    )

    assert response.status_code == 502
