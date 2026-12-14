from sqlalchemy.orm import Session

from core.exceptions import ConversationNotFoundError
from database.models import Conversation
from repositories.conversation_repository import ConversationRepository


class ConversationService:
    """Business rules for reading and deleting user-owned conversations."""

    def __init__(
        self,
        session: Session,
        conversation_repository: ConversationRepository,
    ):
        self._session = session
        self._conversation_repository = conversation_repository

    def list_for_user(self, user_id: int) -> list[Conversation]:
        return self._conversation_repository.list_for_user(user_id)

    def get_for_user(self, user_id: int, session_id: str) -> Conversation:
        conversation = self._conversation_repository.get_by_session_for_user(
            session_id=session_id,
            user_id=user_id,
        )
        if conversation is None:
            raise ConversationNotFoundError("Conversation was not found.")

        return conversation

    def delete_for_user(self, user_id: int, session_id: str) -> None:
        conversation = self.get_for_user(user_id, session_id)

        try:
            self._conversation_repository.delete(conversation)
            self._session.commit()
        except Exception:
            self._session.rollback()
            raise
