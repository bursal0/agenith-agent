from pydantic import BaseModel, Field, field_validator

from models.agent_trace import AgentStep, SourceReference
from models.document_schemas import DocumentResponse


class AskRequest(BaseModel):
    message: str
    session_id: str | None = None
    document_ids: list[int] = Field(default_factory=list)

    @field_validator("message")
    @classmethod
    def validate_message(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message must not be empty.")

        return value

    @field_validator("session_id")
    @classmethod
    def validate_session_id(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            raise ValueError("session_id must not be empty.")

        return value


class AskResponse(BaseModel):
    response: str
    session_id: str
    sources: list[SourceReference] = Field(default_factory=list)
    steps: list[AgentStep] = Field(default_factory=list)
    documents: list[DocumentResponse] = Field(default_factory=list)
