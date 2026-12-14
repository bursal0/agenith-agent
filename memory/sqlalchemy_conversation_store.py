from database.session import SessionFactory
from memory.base_conversation_store import ConversationStore
from models.conversation_state import (
    ConversationMessage,
    ConversationState,
    MessageRole,
)
from repositories.conversation_repository import ConversationRepository


class SQLAlchemyConversationStore(ConversationStore):
    """Persist user-owned conversation memory in the application database."""

    def __init__(self, session_factory: SessionFactory):
        self._session_factory = session_factory

    async def load(
        self,
        user_id: int | None,
        session_id: str,
    ) -> ConversationState:
        resolved_user_id = self._require_user_id(user_id)

        with self._session_factory() as session:
            conversation = ConversationRepository(
                session
            ).get_by_session_for_user(session_id, resolved_user_id)

            if conversation is None:
                return ConversationState(session_id=session_id)

            return ConversationState(
                session_id=session_id,
                messages=[
                    ConversationMessage(
                        role=MessageRole(message.role),
                        content=message.content,
                    )
                    for message in conversation.messages
                ],
            )

    async def append(
        self,
        user_id: int | None,
        session_id: str,
        messages: list[ConversationMessage],
    ) -> None:
        resolved_user_id = self._require_user_id(user_id)

        with self._session_factory() as session:
            repository = ConversationRepository(session)
            conversation = repository.get_by_session_for_user(
                session_id,
                resolved_user_id,
            )
            if conversation is None:
                conversation = repository.create_for_user(
                    resolved_user_id,
                    session_id=session_id,
                )

            for message in messages:
                repository.add_message(
                    conversation,
                    role=message.role.value,
                    content=message.content,
                )

            session.commit()

    @staticmethod
    def _require_user_id(user_id: int | None) -> int:
        if user_id is None:
            raise ValueError(
                "A user_id is required for persistent conversation memory."
            )

        return user_id
