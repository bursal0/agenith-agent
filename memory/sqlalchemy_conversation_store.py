from typing import Any

from database.session import SessionFactory
from memory.base_conversation_store import ConversationStore
from models.conversation_state import (
    ConversationMessage,
    ConversationState,
    MessageRole,
)
from repositories.conversation_repository import (
    ConversationRepository,
    build_conversation_title,
)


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
                first_user_message = next(
                    (
                        message.content
                        for message in messages
                        if message.role == MessageRole.USER
                    ),
                    "",
                )
                conversation = repository.create_for_user(
                    resolved_user_id,
                    session_id=session_id,
                    title=build_conversation_title(first_user_message),
                )

            for message in messages:
                repository.add_message(
                    conversation,
                    role=message.role.value,
                    content=message.content,
                    meta=self._build_meta(message),
                )

            session.commit()

    @staticmethod
    def _build_meta(message: ConversationMessage) -> dict[str, Any] | None:
        if message.role != MessageRole.ASSISTANT:
            return None

        return {
            "sources": [source.model_dump() for source in message.sources],
            "steps": [step.model_dump(mode="json") for step in message.steps],
        }

    @staticmethod
    def _require_user_id(user_id: int | None) -> int:
        if user_id is None:
            raise ValueError(
                "A user_id is required for persistent conversation memory."
            )

        return user_id
