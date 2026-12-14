from uuid import uuid4

from pydantic import BaseModel, Field, field_validator

from models.tool_result import ToolResult


class Context(BaseModel):
    user_input: str
    user_id: int | None = Field(default=None, gt=0)
    session_id: str = Field(default_factory=lambda: str(uuid4()))
    pdf_path: str | None = None
    tool_result: ToolResult | None = None

    @field_validator("user_input")
    @classmethod
    def validate_user_input(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("user_input must not be empty.")

        return value

    @field_validator("session_id")
    @classmethod
    def validate_session_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("session_id must not be empty.")

        return value
