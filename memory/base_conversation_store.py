from abc import ABC, abstractmethod

from models.conversation_state import ConversationState


class ConversationStore(ABC):
    """Storage contract for session-scoped conversation state."""

    @abstractmethod
    async def load(self, session_id: str) -> ConversationState:
        ...

    @abstractmethod
    async def save(self, state: ConversationState) -> None:
        ...
