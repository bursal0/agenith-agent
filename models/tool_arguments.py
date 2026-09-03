from pydantic import BaseModel, ConfigDict, field_validator


class ToolArguments(BaseModel):
    """Base model for data produced by the LLM for a specific tool."""

    model_config = ConfigDict(extra="forbid")


class PdfQAArguments(ToolArguments):
    question: str

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("question must not be empty.")

        return value


class DocumentAnalysisArguments(ToolArguments):
    instruction: str

    @field_validator("instruction")
    @classmethod
    def validate_instruction(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("instruction must not be empty.")

        return value
