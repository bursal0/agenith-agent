from memory.base_conversation_store import ConversationStore
from models.conversation_state import ConversationState


class MemoryManager:
    """Single framework entry point for conversation memory access."""

    def __init__(self, store: ConversationStore, max_messages: int):
        self._store = store
        self._max_messages = max_messages

    async def load(self, session_id: str) -> ConversationState:
        return await self._store.load(session_id)

    async def save(self, state: ConversationState) -> None:
        state_to_save = state.model_copy(
            update={"messages": state.messages[-self._max_messages :]},
            deep=True,
        )
        await self._store.save(state_to_save)
