from fastapi import FastAPI
from fastapi.testclient import TestClient

from api.auth_endpoints import create_auth_router
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from services.password_service import PasswordService
from services.token_service import TokenService

TEST_SECRET_KEY = "test-secret-key-that-is-at-least-32-bytes-long"
COOKIE_NAME = "agenith_access_token"


def build_client(database_path) -> TestClient:
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    app = FastAPI()
    app.include_router(
        create_auth_router(
            session_factory=create_session_factory(engine),
            password_service=PasswordService(),
            token_service=TokenService(
                TEST_SECRET_KEY,
                access_token_expire_minutes=30,
            ),
            cookie_name=COOKIE_NAME,
            cookie_secure=False,
            access_token_expire_minutes=30,
        )
    )
    return TestClient(app)


def register(client: TestClient, email: str = "ahmet@example.com"):
    return client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "correct-horse-battery-staple",
        },
    )


def test_register_creates_user_and_sets_http_only_cookie(tmp_path) -> None:
    response = register(build_client(tmp_path / "agenith-test.db"))

    assert response.status_code == 201
    assert response.json()["email"] == "ahmet@example.com"
    assert "password" not in response.json()
    assert response.cookies.get(COOKIE_NAME)
    set_cookie = response.headers["set-cookie"].lower()
    assert "httponly" in set_cookie
    assert "samesite=lax" in set_cookie
    assert "path=/" in set_cookie
    assert "max-age=1800" in set_cookie


def test_register_rejects_duplicate_email(tmp_path) -> None:
    client = build_client(tmp_path / "agenith-test.db")
    register(client)

    response = register(client, email="AHMET@example.com")

    assert response.status_code == 409
    assert response.json()["detail"] == "An account already uses this email."


def test_login_sets_cookie_and_me_returns_current_user(tmp_path) -> None:
    client = build_client(tmp_path / "agenith-test.db")
    register(client)
    client.cookies.clear()

    login_response = client.post(
        "/auth/login",
        json={
            "email": "ahmet@example.com",
            "password": "correct-horse-battery-staple",
        },
    )
    me_response = client.get("/auth/me")

    assert login_response.status_code == 200
    assert login_response.cookies.get(COOKIE_NAME)
    assert me_response.status_code == 200
    assert me_response.json()["email"] == "ahmet@example.com"


def test_login_rejects_invalid_credentials(tmp_path) -> None:
    client = build_client(tmp_path / "agenith-test.db")
    register(client)
    client.cookies.clear()

    response = client.post(
        "/auth/login",
        json={
            "email": "ahmet@example.com",
            "password": "wrong-password",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Email or password is incorrect."
    assert response.cookies.get(COOKIE_NAME) is None


def test_me_requires_a_valid_cookie(tmp_path) -> None:
    client = build_client(tmp_path / "agenith-test.db")

    missing_response = client.get("/auth/me")
    client.cookies.set(COOKIE_NAME, "not-a-valid-token")
    invalid_response = client.get("/auth/me")

    assert missing_response.status_code == 401
    assert invalid_response.status_code == 401
    assert invalid_response.json()["detail"] == "Authentication required."


def test_logout_deletes_cookie_and_ends_session(tmp_path) -> None:
    client = build_client(tmp_path / "agenith-test.db")
    register(client)

    logout_response = client.post("/auth/logout")
    me_response = client.get("/auth/me")

    assert logout_response.status_code == 204
    assert COOKIE_NAME not in client.cookies
    assert me_response.status_code == 401
