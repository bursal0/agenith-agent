from typing import Any

from pydantic import BaseModel, Field


class ToolCall(BaseModel):
    """A structured request from the LLM to execute one registered tool."""

    call_id: str | None = None
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
