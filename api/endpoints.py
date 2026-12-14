from collections.abc import Callable
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import ValidationError

from agent.orchestrator import Orchestrator
from api.upload_utils import ingest_upload
from core.exceptions import (
    AgentLoopLimitError,
    DuplicateToolError,
    InvalidBrainResponseError,
    LLMServiceError,
    ToolNotFoundError,
)
from database.models import User
from models.context import Context
from models.document_schemas import DocumentResponse
from models.schemas import AskRequest, AskResponse
from services.document_service import DocumentService

CurrentUserDependency = Callable[..., User]


def parse_document_ids(values: list[str] | None) -> list[int]:
    """Accept repeated form fields and/or comma-separated id strings."""
    document_ids: list[int] = []

    for value in values or []:
        for part in value.split(","):
            part = part.strip()
            if not part:
                continue
            if not part.isdigit() or int(part) <= 0:
                raise ValueError(f"Invalid document id: {part!r}")
            document_ids.append(int(part))

    return list(dict.fromkeys(document_ids))


async def close_upload(file: UploadFile | None) -> None:
    if file is not None:
        await file.close()


def create_router(
    orchestrator: Orchestrator,
    get_current_user: CurrentUserDependency,
    document_service: DocumentService,
) -> APIRouter:
    router = APIRouter()

    @router.post("/ask", response_model=AskResponse)
    async def ask(
        message: Annotated[str, Form()],
        current_user: Annotated[User, Depends(get_current_user)],
        session_id: Annotated[str | None, Form()] = None,
        document_ids: Annotated[list[str] | None, Form()] = None,
        file: Annotated[UploadFile | None, File()] = None,
    ) -> AskResponse:
        try:
            request = AskRequest(
                message=message,
                session_id=session_id,
                document_ids=parse_document_ids(document_ids),
            )
        except ValidationError as error:
            await close_upload(file)
            raise HTTPException(
                status_code=422,
                detail="message must not be empty.",
            ) from error
        except ValueError as error:
            await close_upload(file)
            raise HTTPException(
                status_code=422,
                detail="document_ids must be positive integers.",
            ) from error

        if request.document_ids:
            owned = document_service.list_for_user(
                current_user.id,
                request.document_ids,
            )
            if len(owned) != len(request.document_ids):
                await close_upload(file)
                raise HTTPException(
                    status_code=404,
                    detail="One or more selected documents were not found.",
                )

        ingested: list[DocumentResponse] = []
        scope = list(request.document_ids)
        if file is not None:
            document = await ingest_upload(document_service, current_user.id, file)
            ingested.append(DocumentResponse.model_validate(document))
            scope.append(document.id)

        try:
            context = Context(
                user_input=request.message,
                user_id=current_user.id,
                session_id=request.session_id or str(uuid4()),
                document_ids=scope,
            )
            agent_response = await orchestrator.run(context)
        except LLMServiceError as error:
            raise HTTPException(
                status_code=502,
                detail="Language model service is unavailable.",
            ) from error
        except (
            AgentLoopLimitError,
            ToolNotFoundError,
            DuplicateToolError,
            InvalidBrainResponseError,
        ) as error:
            raise HTTPException(
                status_code=500,
                detail="An internal framework error occurred.",
            ) from error

        return AskResponse(
            response=agent_response.response,
            session_id=context.session_id,
            sources=agent_response.sources,
            steps=agent_response.steps,
            documents=ingested,
        )

    return router
