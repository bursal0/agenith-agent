from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ConversationSummary(BaseModel):
    """Conversation metadata returned without loading the message history."""

    model_config = ConfigDict(from_attributes=True)

    session_id: str
    title: str
    created_at: datetime
    updated_at: datetime


class MessageResponse(BaseModel):
    """One safe, public message representation."""

    model_config = ConfigDict(from_attributes=True)

    role: str
    content: str
    created_at: datetime


class ConversationDetail(ConversationSummary):
    """Conversation metadata together with its ordered messages."""

    messages: list[MessageResponse]
