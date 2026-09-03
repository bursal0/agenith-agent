from memory.base_conversation_store import ConversationStore
from models.conversation_state import ConversationState


class InMemoryConversationStore(ConversationStore):
    """Development storage that keeps conversations until the app stops."""

    def __init__(self):
        self._states: dict[str, ConversationState] = {}

    async def load(self, session_id: str) -> ConversationState:
        state = self._states.get(session_id)

        if state is None:
            return ConversationState(session_id=session_id)

        return state.model_copy(deep=True)

    async def save(self, state: ConversationState) -> None:
        self._states[state.session_id] = state.model_copy(deep=True)
