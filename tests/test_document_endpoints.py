from fastapi import FastAPI
from fastapi.testclient import TestClient

from api.auth_dependencies import AuthDependencies
from api.document_endpoints import create_document_router
from fakes import TEST_SECRET_KEY, build_document_service
from pdf_factory import build_pdf
from services.token_service import TokenService

COOKIE_NAME = "agenith_access_token"


def build_client(tmp_path, max_upload_bytes: int = 1024 * 1024):
    session_factory, service, alice_id, bob_id = build_document_service(
        tmp_path,
        max_upload_bytes=max_upload_bytes,
    )
    token_service = TokenService(TEST_SECRET_KEY, access_token_expire_minutes=30)
    auth = AuthDependencies(session_factory, token_service, COOKIE_NAME)
    app = FastAPI()
    app.include_router(create_document_router(service, auth.get_current_user))
    client = TestClient(app)

    def login(user_id: int) -> None:
        client.cookies.set(COOKIE_NAME, token_service.create_access_token(user_id))

    return client, login, alice_id, bob_id


def upload(client: TestClient, pages: list[str], name: str = "report.pdf"):
    return client.post(
        "/documents",
        files={"file": (name, build_pdf(pages), "application/pdf")},
    )


def test_upload_list_and_delete_a_document(tmp_path) -> None:
    client, login, alice_id, _ = build_client(tmp_path)
    login(alice_id)

    created = upload(client, ["Page one text", "Page two text"])

    assert created.status_code == 201
    body = created.json()
    assert set(body) == {
        "id",
        "filename",
        "page_count",
        "chunk_count",
        "size_bytes",
        "created_at",
    }
    assert body["filename"] == "report.pdf"
    assert body["page_count"] == 2
    assert body["chunk_count"] == 2

    listed = client.get("/documents")
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == [body["id"]]

    assert client.delete(f"/documents/{body['id']}").status_code == 204
    assert client.get("/documents").json() == []
    assert client.delete(f"/documents/{body['id']}").status_code == 404


def test_another_users_document_is_hidden_and_cannot_be_deleted(tmp_path) -> None:
    client, login, alice_id, bob_id = build_client(tmp_path)
    login(alice_id)
    document_id = upload(client, ["Alice only"]).json()["id"]

    login(bob_id)
    assert client.get("/documents").json() == []
    response = client.delete(f"/documents/{document_id}")
    assert response.status_code == 404
    assert response.json() == {"detail": "Document was not found."}

    login(alice_id)
    assert len(client.get("/documents").json()) == 1


def test_upload_errors_use_contract_status_codes(tmp_path) -> None:
    client, login, alice_id, _ = build_client(tmp_path, max_upload_bytes=2048)
    login(alice_id)

    not_pdf = client.post(
        "/documents",
        files={"file": ("notes.txt", b"plain text", "text/plain")},
    )
    fake_pdf = client.post(
        "/documents",
        files={"file": ("fake.pdf", b"hello", "application/pdf")},
    )
    no_text = upload(client, [""])
    too_large = client.post(
        "/documents",
        files={"file": ("big.pdf", b"%PDF" + b"0" * 4096, "application/pdf")},
    )

    assert not_pdf.status_code == 400
    assert not_pdf.json()["detail"] == "Only PDF files are accepted."
    assert fake_pdf.status_code == 400
    assert no_text.status_code == 400
    assert "extractable text" in no_text.json()["detail"]
    assert too_large.status_code == 413
    assert too_large.json()["detail"]


def test_document_endpoints_require_authentication(tmp_path) -> None:
    client, _, _, _ = build_client(tmp_path)

    assert client.get("/documents").status_code == 401
    assert upload(client, ["x"]).status_code == 401
    assert client.delete("/documents/1").status_code == 401
