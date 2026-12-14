from typing import Any

from pydantic import BaseModel, Field


class SourceReference(BaseModel):
    """A document passage that a numbered [n] citation in an answer points to."""

    index: int = Field(ge=1)
    document_id: int
    filename: str
    page: int
    snippet: str
    score: float


class AgentStep(BaseModel):
    """One tool call the agent made while producing an answer."""

    tool: str
    arguments: dict[str, Any] = Field(default_factory=dict)
    success: bool
    summary: str
