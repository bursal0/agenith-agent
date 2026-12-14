from datetime import datetime

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator

from models.agent_trace import AgentStep, SourceReference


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
    sources: list[SourceReference] = Field(default_factory=list)
    steps: list[AgentStep] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def unpack_meta(cls, data: Any) -> Any:
        """Expose the stored ``meta`` JSON of a Message row as typed fields."""
        if isinstance(data, dict):
            return data

        meta = getattr(data, "meta", None)
        if not isinstance(meta, dict):
            meta = {}

        return {
            "role": data.role,
            "content": data.content,
            "created_at": data.created_at,
            "sources": meta.get("sources") or [],
            "steps": meta.get("steps") or [],
        }


class ConversationDetail(ConversationSummary):
    """Conversation metadata together with its ordered messages."""

    messages: list[MessageResponse]
