import asyncio

from database.session import (
    create_all_tables,
    create_database_engine,
    create_session_factory,
)
from memory.sqlalchemy_conversation_store import SQLAlchemyConversationStore
from models.conversation_state import ConversationMessage, MessageRole
from repositories.conversation_repository import ConversationRepository
from repositories.user_repository import UserRepository


def build_store(database_path):
    engine = create_database_engine(f"sqlite:///{database_path}")
    create_all_tables(engine)
    session_factory = create_session_factory(engine)

    with session_factory() as session:
        users = UserRepository(session)
        alice = users.create("alice@example.com", "alice-hash")
        bob = users.create("bob@example.com", "bob-hash")
        session.commit()

    return session_factory, alice.id, bob.id


def test_store_keeps_messages_after_a_new_store_is_created(tmp_path) -> None:
    session_factory, alice_id, _ = build_store(tmp_path / "agenith-test.db")
    first_store = SQLAlchemyConversationStore(session_factory)
    messages = [
        ConversationMessage(role=MessageRole.USER, content="Merhaba"),
        ConversationMessage(role=MessageRole.ASSISTANT, content="Merhaba Ahmet"),
    ]

    asyncio.run(first_store.append(alice_id, "persistent-session", messages))
    second_store = SQLAlchemyConversationStore(session_factory)
    loaded = asyncio.run(second_store.load(alice_id, "persistent-session"))

    assert [message.content for message in loaded.messages] == [
        "Merhaba",
        "Merhaba Ahmet",
    ]


def test_store_keeps_the_same_session_id_isolated_per_user(tmp_path) -> None:
    session_factory, alice_id, bob_id = build_store(tmp_path / "agenith-test.db")
    store = SQLAlchemyConversationStore(session_factory)

    asyncio.run(
        store.append(
            alice_id,
            "shared-session",
            [ConversationMessage(role=MessageRole.USER, content="Alice mesajı")],
        )
    )

    bob_state = asyncio.run(store.load(bob_id, "shared-session"))

    assert bob_state.messages == []


def test_memory_window_does_not_delete_older_database_messages(tmp_path) -> None:
    from agent.memory_manager import MemoryManager

    session_factory, alice_id, _ = build_store(tmp_path / "agenith-test.db")
    store = SQLAlchemyConversationStore(session_factory)
    manager = MemoryManager(store, max_messages=2)
    messages = [
        ConversationMessage(role=MessageRole.USER, content="Birinci"),
        ConversationMessage(role=MessageRole.ASSISTANT, content="İkinci"),
        ConversationMessage(role=MessageRole.USER, content="Üçüncü"),
    ]

    asyncio.run(manager.append(alice_id, "window-session", messages))
    loaded = asyncio.run(manager.load(alice_id, "window-session"))

    with session_factory() as session:
        conversation = ConversationRepository(session).get_by_session_for_user(
            "window-session",
            alice_id,
        )

    assert [message.content for message in loaded.messages] == [
        "İkinci",
        "Üçüncü",
    ]
    assert conversation is not None
    assert len(conversation.messages) == 3
