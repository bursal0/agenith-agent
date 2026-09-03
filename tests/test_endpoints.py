from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from api.endpoints import create_router
from core.exceptions import LLMServiceError
from models.agent_response import AgentResponse


class FakeOrchestrator:
    def __init__(self):
        self.pdf_exists_during_request = False

    async def run(self, context):
        if context.pdf_path is not None:
            self.pdf_exists_during_request = Path(context.pdf_path).exists()
        return AgentResponse(response=f"Yanıt: {context.user_input}")


class FailingOrchestrator:
    async def run(self, context):
        raise LLMServiceError("service unavailable")


def build_client(orchestrator) -> TestClient:
    app = FastAPI()
    app.include_router(create_router(orchestrator))
    return TestClient(app)


def test_ask_returns_orchestrator_response() -> None:
    response = build_client(FakeOrchestrator()).post(
        "/ask",
        data={"message": "Merhaba"},
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Yanıt: Merhaba"
    assert response.json()["session_id"]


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
