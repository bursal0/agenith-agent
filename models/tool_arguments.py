from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field, WithJsonSchema, field_validator


def _drop_default(schema: dict[str, Any]) -> None:
    """Keep ``"default": null`` out of schemas sent to the LLM provider."""
    schema.pop("default", None)


class ToolArguments(BaseModel):
    """Base model for data produced by the LLM for a specific tool."""

    model_config = ConfigDict(extra="forbid")


class SearchDocumentsArguments(ToolArguments):
    question: str = Field(
        description="A self-contained question to answer from the documents."
    )
    document_ids: list[int] = Field(
        default_factory=list,
        description=(
            "Optional document ids to search. Leave empty to search the "
            "documents selected for this request or the whole library."
        ),
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("question must not be empty.")

        return value


class DocumentAnalysisArguments(ToolArguments):
    instruction: str = Field(
        description="What to do with the whole document, e.g. summarize it."
    )
    # A plain integer schema keeps the function declaration simple for the
    # LLM provider while Python still accepts a missing value as None.
    document_id: Annotated[
        int | None,
        WithJsonSchema(
            {
                "type": "integer",
                "description": (
                    "Optional id of the document to analyze. Omit it when the "
                    "request is scoped to one document."
                ),
            }
        ),
    ] = Field(default=None, json_schema_extra=_drop_default)

    @field_validator("instruction")
    @classmethod
    def validate_instruction(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("instruction must not be empty.")

        return value


class ListDocumentsArguments(ToolArguments):
    """list_documents takes no arguments."""
