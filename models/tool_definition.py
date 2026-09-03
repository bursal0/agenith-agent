from typing import Any

from pydantic import BaseModel, Field


class ToolDefinition(BaseModel):
    """Provider-neutral description of a tool exposed to an LLM."""

    name: str
    description: str
    parameters: dict[str, Any] = Field(default_factory=dict)
