import tempfile
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import ValidationError

from agent.orchestrator import Orchestrator
from core.exceptions import (
    DuplicateToolError,
    InvalidBrainResponseError,
    LLMServiceError,
    ToolNotFoundError,
)
from models.context import Context
from models.schemas import AskRequest, AskResponse


def create_router(orchestrator: Orchestrator) -> APIRouter:
    router = APIRouter()

    @router.post("/ask", response_model=AskResponse)
    async def ask(
        message: Annotated[str, Form()],
        file: Annotated[UploadFile | None, File()] = None,
    ) -> AskResponse:
        try:
            request = AskRequest(message=message)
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
                pdf_path=str(pdf_path) if pdf_path is not None else None,
            )
            agent_response = await orchestrator.run(context)

            return AskResponse(response=agent_response.response)
        except LLMServiceError as error:
            raise HTTPException(
                status_code=502,
                detail="Language model service is unavailable.",
            ) from error
        except (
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
