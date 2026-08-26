from typing import Any

from pydantic import BaseModel, model_validator


class ToolResult(BaseModel):
    success: bool
    output: Any | None = None
    error: str | None = None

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