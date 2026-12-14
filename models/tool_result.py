from typing import Any

from pydantic import BaseModel, model_validator


class ToolResult(BaseModel):
    success: bool
    output: Any | None = None
    error: str | None = None
    # Short human-readable description for the agent trace shown in the UI.
    # It is not sent back to the LLM.
    summary: str | None = None

    @model_validator(mode="after")
    def validate_result(self):
        if self.success:
            if self.output is None:
                raise ValueError("Successful ToolResult must contain output.")
            if self.error is not None:
                raise ValueError("Successful ToolResult must not contain error.")
        else:
            if self.output is not None:
                raise ValueError("Failed ToolResult must not contain output.")
            if self.error is None:
                raise ValueError("Failed ToolResult must contain error.")

        return self