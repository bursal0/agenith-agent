from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from api.auth_dependencies import AuthDependencies
from api.conversation_endpoints import create_conversation_router
from database.models import Message
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from repositories.conversation_repository import ConversationRepository
from repositories.user_repository import UserRepository
from services.token_service import TokenService

TEST_SECRET_KEY = "test-secret-key-that-is-at-least-32-bytes-long"
COOKIE_NAME = "agenith_access_token"


def build_test_system(database_path):
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    session_factory = create_session_factory(engine)
    token_service = TokenService(TEST_SECRET_KEY, access_token_expire_minutes=30)
    auth_dependencies = AuthDependencies(
        session_factory=session_factory,
        token_service=token_service,
        cookie_name=COOKIE_NAME,
    )
    app = FastAPI()
    app.include_router(
        create_conversation_router(
            session_factory=session_factory,
            get_current_user=auth_dependencies.get_current_user,
        )
    )
    return TestClient(app), session_factory, token_service


def seed_conversations(session_factory):
    with session_factory() as session:
        users = UserRepository(session)
        alice = users.create("alice@example.com", "alice-hash")
        bob = users.create("bob@example.com", "bob-hash")
        conversations = ConversationRepository(session)
        older = conversations.create_for_user(alice.id, "older-session", "Eski")
        conversations.add_message(older, "user", "İlk soru")
        newer = conversations.create_for_user(alice.id, "newer-session", "Yeni")
        conversations.add_message(newer, "user", "Yeni soru")
        conversations.add_message(
            newer,
            "assistant",
            "Yeni cevap [1]",
            meta={
                "sources": [
                    {
                        "index": 1,
                        "document_id": 4,
                        "filename": "rapor.pdf",
                        "page": 2,
                        "snippet": "metin",
                        "score": 0.9,
                    }
                ],
                "steps": [
                    {
                        "tool": "search_documents",
                        "arguments": {"question": "soru"},
                        "success": True,
                        "summary": "1 passages retrieved",
                    }
                ],
            },
        )
        bob_conversation = conversations.create_for_user(
            bob.id,
            "bob-session",
            "Bob'un konuşması",
        )
        conversations.add_message(bob_conversation, "user", "Gizli soru")
        session.commit()
        return alice.id, bob.id


def authenticate(client: TestClient, token_service: TokenService, user_id: int):
    client.cookies.set(COOKIE_NAME, token_service.create_access_token(user_id))


def test_list_returns_only_current_users_conversations(tmp_path) -> None:
    client, session_factory, token_service = build_test_system(
        tmp_path / "agenith-test.db"
    )
    alice_id, _ = seed_conversations(session_factory)
    authenticate(client, token_service, alice_id)

    response = client.get("/conversations")

    assert response.status_code == 200
    assert [item["session_id"] for item in response.json()] == [
        "newer-session",
        "older-session",
    ]
    assert all("messages" not in item for item in response.json())


def test_detail_returns_messages_in_order(tmp_path) -> None:
    client, session_factory, token_service = build_test_system(
        tmp_path / "agenith-test.db"
    )
    alice_id, _ = seed_conversations(session_factory)
    authenticate(client, token_service, alice_id)

    response = client.get("/conversations/newer-session")

    assert response.status_code == 200
    assert response.json()["title"] == "Yeni"
    assert [message["role"] for message in response.json()["messages"]] == [
        "user",
        "assistant",
    ]
    assert [message["content"] for message in response.json()["messages"]] == [
        "Yeni soru",
        "Yeni cevap [1]",
    ]
    user_message, assistant_message = response.json()["messages"]
    assert user_message["sources"] == [] and user_message["steps"] == []
    assert assistant_message["sources"][0]["filename"] == "rapor.pdf"
    assert assistant_message["sources"][0]["page"] == 2
    assert assistant_message["steps"] == [
        {
            "tool": "search_documents",
            "arguments": {"question": "soru"},
            "success": True,
            "summary": "1 passages retrieved",
        }
    ]


def test_another_users_conversation_is_hidden_as_not_found(tmp_path) -> None:
    client, session_factory, token_service = build_test_system(
        tmp_path / "agenith-test.db"
    )
    alice_id, _ = seed_conversations(session_factory)
    authenticate(client, token_service, alice_id)

    detail_response = client.get("/conversations/bob-session")
    delete_response = client.delete("/conversations/bob-session")

    assert detail_response.status_code == 404
    assert delete_response.status_code == 404


def test_delete_removes_conversation_and_its_messages(tmp_path) -> None:
    client, session_factory, token_service = build_test_system(
        tmp_path / "agenith-test.db"
    )
    alice_id, _ = seed_conversations(session_factory)
    authenticate(client, token_service, alice_id)

    delete_response = client.delete("/conversations/newer-session")
    detail_response = client.get("/conversations/newer-session")

    assert delete_response.status_code == 204
    assert detail_response.status_code == 404
    with session_factory() as session:
        remaining_message_count = session.scalar(
            select(func.count()).select_from(Message)
        )

    assert remaining_message_count == 2


def test_conversation_endpoints_require_authentication(tmp_path) -> None:
    client, _, _ = build_test_system(tmp_path / "agenith-test.db")

    assert client.get("/conversations").status_code == 401
    assert client.get("/conversations/session-id").status_code == 401
    assert client.delete("/conversations/session-id").status_code == 401
