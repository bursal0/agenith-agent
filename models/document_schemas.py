from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):
    """Public representation of one document in a user's library."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    filename: str
    page_count: int
    chunk_count: int
    size_bytes: int
    created_at: datetime
