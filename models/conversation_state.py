from enum import Enum

from pydantic import BaseModel, Field, field_validator

from models.agent_trace import AgentStep, SourceReference


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"


class ConversationMessage(BaseModel):
    role: MessageRole
    content: str
    # Transparency data of assistant messages (citations and tool trace).
    sources: list[SourceReference] = Field(default_factory=list)
    steps: list[AgentStep] = Field(default_factory=list)

    @field_validator("content")
    @classmethod
    def validate_content(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message content must not be empty.")

        return value


class ConversationState(BaseModel):
    """Session-scoped conversation history that survives separate requests."""

    session_id: str
    messages: list[ConversationMessage] = Field(default_factory=list)

    @field_validator("session_id")
    @classmethod
    def validate_session_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("session_id must not be empty.")

        return value
