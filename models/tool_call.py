from typing import Any

from pydantic import BaseModel, Field


class ToolCall(BaseModel):
    """A structured request from the LLM to execute one registered tool."""

    call_id: str | None = None
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
    # Gemini "thinking" models sign each function call. The signature must be
    # sent back unchanged with the call on the next turn, otherwise the API
    # rejects the request with 400 INVALID_ARGUMENT.
    thought_signature: bytes | None = Field(default=None, repr=False)
