from pydantic import BaseModel, field_validator

from models.tool_result import ToolResult


class Context(BaseModel):
    user_input: str
    pdf_path: str | None = None
    tool_result: ToolResult | None = None

    @field_validator("user_input")
    @classmethod
    def validate_user_input(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("user_input must not be empty.")

        return value
