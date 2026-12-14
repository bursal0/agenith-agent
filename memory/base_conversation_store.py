from abc import ABC, abstractmethod

from models.conversation_state import ConversationMessage, ConversationState


class ConversationStore(ABC):
    """Storage contract for session-scoped conversation state."""

    @abstractmethod
    async def load(
        self,
        user_id: int | None,
        session_id: str,
    ) -> ConversationState:
        ...

    @abstractmethod
    async def append(
        self,
        user_id: int | None,
        session_id: str,
        messages: list[ConversationMessage],
    ) -> None:
        ...
