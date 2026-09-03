from pydantic import BaseModel, Field

from models.tool_call import ToolCall


class LLMResponse(BaseModel):
    """Provider-neutral result of a model turn that may request a tool."""

    text: str | None = None
    tool_calls: list[ToolCall] = Field(default_factory=list)
