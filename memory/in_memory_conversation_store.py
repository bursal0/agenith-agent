from memory.base_conversation_store import ConversationStore
from models.conversation_state import ConversationMessage, ConversationState


class InMemoryConversationStore(ConversationStore):
    """Development storage that keeps conversations until the app stops."""

    def __init__(self):
        self._states: dict[tuple[int | None, str], ConversationState] = {}

    async def load(
        self,
        user_id: int | None,
        session_id: str,
    ) -> ConversationState:
        state = self._states.get((user_id, session_id))

        if state is None:
            return ConversationState(session_id=session_id)

        return state.model_copy(deep=True)

    async def append(
        self,
        user_id: int | None,
        session_id: str,
        messages: list[ConversationMessage],
    ) -> None:
        key = (user_id, session_id)
        state = self._states.setdefault(
            key,
            ConversationState(session_id=session_id),
        )
        state.messages.extend(
            message.model_copy(deep=True) for message in messages
        )
