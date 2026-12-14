from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from api.upload_utils import ingest_upload
from core.exceptions import DocumentNotFoundError
from database.models import Document, User
from models.document_schemas import DocumentResponse
from services.document_service import DocumentService

CurrentUserDependency = Callable[..., User]


def create_document_router(
    document_service: DocumentService,
    get_current_user: CurrentUserDependency,
) -> APIRouter:
    router = APIRouter(prefix="/documents", tags=["documents"])

    @router.post(
        "",
        response_model=DocumentResponse,
        status_code=status.HTTP_201_CREATED,
    )
    async def upload_document(
        file: Annotated[UploadFile, File()],
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> Document:
        return await ingest_upload(document_service, current_user.id, file)

    @router.get("", response_model=list[DocumentResponse])
    def list_documents(
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> list[Document]:
        return document_service.list_for_user(current_user.id)

    @router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_document(
        document_id: int,
        current_user: Annotated[User, Depends(get_current_user)],
    ) -> None:
        try:
            document_service.delete_for_user(current_user.id, document_id)
        except DocumentNotFoundError as error:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Document was not found.",
            ) from error

    return router
