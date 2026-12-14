import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import ValidationError

from agent.orchestrator import Orchestrator
from core.exceptions import (
    AgentLoopLimitError,
    DuplicateToolError,
    InvalidBrainResponseError,
    LLMServiceError,
    ToolNotFoundError,
)
from database.models import User
from models.context import Context
from models.schemas import AskRequest, AskResponse

CurrentUserDependency = Callable[..., User]


def create_router(
    orchestrator: Orchestrator,
    get_current_user: CurrentUserDependency,
) -> APIRouter:
    router = APIRouter()

    @router.post("/ask", response_model=AskResponse)
    async def ask(
        message: Annotated[str, Form()],
        current_user: Annotated[User, Depends(get_current_user)],
        session_id: Annotated[str | None, Form()] = None,
        file: Annotated[UploadFile | None, File()] = None,
    ) -> AskResponse:
        try:
            request = AskRequest(message=message, session_id=session_id)
        except ValidationError as error:
            raise HTTPException(
                status_code=422,
                detail="message must not be empty.",
            ) from error

        if file is not None and file.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are accepted.",
            )

        pdf_path: Path | None = None

        try:
            if file is not None:
                pdf_path = Path(tempfile.gettempdir()) / f"{uuid4()}.pdf"
                pdf_path.write_bytes(await file.read())

            context = Context(
                user_input=request.message,
                user_id=current_user.id,
                session_id=request.session_id or str(uuid4()),
                pdf_path=str(pdf_path) if pdf_path is not None else None,
            )
            agent_response = await orchestrator.run(context)

            return AskResponse(
                response=agent_response.response,
                session_id=context.session_id,
            )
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
        finally:
            if file is not None:
                await file.close()

            if pdf_path is not None:
                pdf_path.unlink(missing_ok=True)

    return router
