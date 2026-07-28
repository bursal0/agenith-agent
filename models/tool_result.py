from typing import Any
from pydantic import BaseModel, Field

class ToolResult(BaseModel):
    success: bool
    output: Any | None = None
    error: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)