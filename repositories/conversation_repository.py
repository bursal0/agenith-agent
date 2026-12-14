from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from database.models import Conversation, Message, utc_now


TITLE_MAX_CHARS = 60
DEFAULT_TITLE = "New conversation"


def build_conversation_title(first_message: str) -> str:
    """Use the first user message, whitespace-collapsed, as a <=60 char title."""
    title = " ".join(first_message.split())
    if not title:
        return DEFAULT_TITLE
    if len(title) > TITLE_MAX_CHARS:
        title = title[: TITLE_MAX_CHARS - 1].rstrip() + "…"

    return title


class ConversationRepository:
    """Read and write user-owned conversations and their messages."""

    def __init__(self, session: Session):
        self._session = session

    def create_for_user(
        self,
        user_id: int,
        session_id: str,
        title: str = DEFAULT_TITLE,
    ) -> Conversation:
        conversation = Conversation(
            user_id=user_id,
            session_id=session_id,
            title=title,
        )
        self._session.add(conversation)
        self._session.flush()
        return conversation

    def get_for_user(
        self,
        conversation_id: int,
        user_id: int,
    ) -> Conversation | None:
        statement = (
            select(Conversation)
            .options(selectinload(Conversation.messages))
            .where(
                Conversation.id == conversation_id,
                Conversation.user_id == user_id,
            )
        )
        return self._session.scalar(statement)

    def get_by_session_for_user(
        self,
        session_id: str,
        user_id: int,
    ) -> Conversation | None:
        statement = (
            select(Conversation)
            .options(selectinload(Conversation.messages))
            .where(
                Conversation.session_id == session_id,
                Conversation.user_id == user_id,
            )
        )
        return self._session.scalar(statement)

    def list_for_user(self, user_id: int) -> list[Conversation]:
        statement = (
            select(Conversation)
            .where(Conversation.user_id == user_id)
            .order_by(Conversation.updated_at.desc())
        )
        return list(self._session.scalars(statement))

    def add_message(
        self,
        conversation: Conversation,
        role: str,
        content: str,
        meta: dict[str, Any] | None = None,
    ) -> Message:
        message = Message(role=role, content=content, meta=meta)
        conversation.messages.append(message)
        conversation.updated_at = utc_now()
        self._session.flush()
        return message

    def delete(self, conversation: Conversation) -> None:
        self._session.delete(conversation)
        self._session.flush()
