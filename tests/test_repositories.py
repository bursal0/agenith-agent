from datetime import UTC, datetime

from database.models import User
from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from repositories.conversation_repository import ConversationRepository
from repositories.user_repository import UserRepository


def build_session_factory(database_path):
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    return create_session_factory(engine)


def test_user_repository_creates_and_finds_a_user_by_email(tmp_path) -> None:
    session_factory = build_session_factory(tmp_path / "agenith-test.db")

    with session_factory() as session:
        repository = UserRepository(session)
        created_user = repository.create(
            email="ahmet@example.com",
            password_hash="not-a-real-password-hash",
        )
        session.commit()

        found_user = repository.get_by_email("ahmet@example.com")

        assert found_user is not None
        assert found_user.id == created_user.id


def test_conversation_repository_only_returns_a_conversation_to_its_owner(
    tmp_path,
) -> None:
    session_factory = build_session_factory(tmp_path / "agenith-test.db")

    with session_factory() as session:
        user_repository = UserRepository(session)
        alice = user_repository.create("alice@example.com", "alice-hash")
        bob = user_repository.create("bob@example.com", "bob-hash")
        conversation_repository = ConversationRepository(session)
        alice_conversation = conversation_repository.create_for_user(
            alice.id,
            session_id="alice-session",
            title="Alice'in konuşması",
        )
        session.commit()

        assert (
            conversation_repository.get_for_user(alice_conversation.id, alice.id)
            is not None
        )
        assert (
            conversation_repository.get_for_user(alice_conversation.id, bob.id)
            is None
        )


def test_adding_a_message_updates_the_conversation_timestamp(tmp_path) -> None:
    session_factory = build_session_factory(tmp_path / "agenith-test.db")

    with session_factory() as session:
        user = User(email="ahmet@example.com", password_hash="password-hash")
        session.add(user)
        session.flush()
        conversation_repository = ConversationRepository(session)
        conversation = conversation_repository.create_for_user(
            user.id,
            session_id="timestamp-session",
            title="Zaman damgası testi",
        )
        conversation.updated_at = datetime(2000, 1, 1, tzinfo=UTC)
        session.commit()

        message = conversation_repository.add_message(
            conversation,
            role="user",
            content="Yeni mesaj",
        )
        session.commit()

        assert message.conversation_id == conversation.id
        assert conversation.updated_at > datetime(2000, 1, 1, tzinfo=UTC)
