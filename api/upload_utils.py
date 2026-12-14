from fastapi import HTTPException, UploadFile, status

from core.exceptions import (
    DocumentTooLargeError,
    InvalidDocumentError,
    LLMServiceError,
)
from database.models import Document
from services.document_service import DocumentService


async def ingest_upload(
    document_service: DocumentService,
    user_id: int,
    file: UploadFile,
) -> Document:
    """Read an uploaded PDF with a size bound and ingest it into the library.

    Reading at most ``max + 1`` bytes detects oversized files without loading
    an arbitrarily large body into memory.
    """
    try:
        data = await file.read(document_service.max_upload_bytes + 1)
        return await document_service.ingest(
            user_id=user_id,
            filename=file.filename,
            content_type=file.content_type,
            data=data,
        )
    except DocumentTooLargeError as error:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail=str(error),
        ) from error
    except InvalidDocumentError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error
    except LLMServiceError as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Embedding service is unavailable.",
        ) from error
    finally:
        await file.close()
