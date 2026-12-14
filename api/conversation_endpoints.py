from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.exceptions import ConversationNotFoundError
from database.models import Conversation, User
from database.session import SessionFactory
from models.conversation_schemas import ConversationDetail, ConversationSummary
from repositories.conversation_repository import ConversationRepository
from services.conversation_service import ConversationService

CurrentUserDependency = Callable[..., User]


def create_conversation_router(
    session_factory: SessionFactory,
    get_current_user: CurrentUserDependency,
) -> APIRouter:
    router = APIRouter(prefix="/conversations", tags=["conversations"])

    def create_service(session: Session) -> ConversationService:
        return ConversationService(
            session=session,
            conversation_repository=ConversationRepository(session),
        )

    @router.get("", response_model=list[ConversationSummary])
    def list_conversations(
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> list[Conversation]:
        with session_factory() as session:
            return create_service(session).list_for_user(current_user.id)

    @router.get("/{session_id}", response_model=ConversationDetail)
    def get_conversation(
        session_id: str,
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> Conversation:
        with session_factory() as session:
            try:
                return create_service(session).get_for_user(
                    user_id=current_user.id,
                    session_id=session_id,
                )
            except ConversationNotFoundError as error:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Conversation was not found.",
                ) from error

    @router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_conversation(
        session_id: str,
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> None:
        with session_factory() as session:
            try:
                create_service(session).delete_for_user(
                    user_id=current_user.id,
                    session_id=session_id,
                )
            except ConversationNotFoundError as error:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Conversation was not found.",
                ) from error

    return router
