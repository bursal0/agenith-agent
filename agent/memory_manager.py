from memory.base_conversation_store import ConversationStore
from models.conversation_state import ConversationMessage, ConversationState


class MemoryManager:
    """Single framework entry point for conversation memory access."""

    def __init__(self, store: ConversationStore, max_messages: int):
        self._store = store
        self._max_messages = max_messages

    async def load(
        self,
        user_id: int | None,
        session_id: str,
    ) -> ConversationState:
        state = await self._store.load(user_id, session_id)
        return state.model_copy(
            update={"messages": state.messages[-self._max_messages :]},
            deep=True,
        )

    async def append(
        self,
        user_id: int | None,
        session_id: str,
        messages: list[ConversationMessage],
    ) -> None:
        await self._store.append(
            user_id,
            session_id,
            messages,
        )
