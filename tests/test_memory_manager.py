import asyncio

from agent.memory_manager import MemoryManager
from memory.in_memory_conversation_store import InMemoryConversationStore
from models.conversation_state import (
    ConversationMessage,
    ConversationState,
    MessageRole,
)


def test_memory_manager_loads_an_empty_state_for_a_new_session() -> None:
    manager = MemoryManager(InMemoryConversationStore(), max_messages=10)

    state = asyncio.run(manager.load(None, "session-1"))

    assert state == ConversationState(session_id="session-1")


def test_memory_manager_saves_an_isolated_copy_of_each_session() -> None:
    manager = MemoryManager(InMemoryConversationStore(), max_messages=10)
    state = ConversationState(
        session_id="session-1",
        messages=[
            ConversationMessage(role=MessageRole.USER, content="Merhaba")
        ],
    )

    asyncio.run(manager.append(None, state.session_id, state.messages))
    state.messages[0].content = "Değiştirildi"

    loaded = asyncio.run(manager.load(None, "session-1"))
    other_session = asyncio.run(manager.load(None, "session-2"))

    assert loaded.messages[0].content == "Merhaba"
    assert other_session.messages == []


def test_memory_manager_keeps_only_the_configured_recent_messages() -> None:
    manager = MemoryManager(InMemoryConversationStore(), max_messages=2)
    state = ConversationState(
        session_id="session-1",
        messages=[
            ConversationMessage(role=MessageRole.USER, content="İlk"),
            ConversationMessage(role=MessageRole.ASSISTANT, content="İkinci"),
            ConversationMessage(role=MessageRole.USER, content="Üçüncü"),
        ],
    )

    asyncio.run(manager.append(None, state.session_id, state.messages))
    loaded = asyncio.run(manager.load(None, "session-1"))

    assert [message.content for message in loaded.messages] == [
        "İkinci",
        "Üçüncü",
    ]
