from enum import Enum

from pydantic import BaseModel, Field, field_validator

from models.tool_execution import ToolExecution


class RunStatus(str, Enum):
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    MAX_STEPS_REACHED = "MAX_STEPS_REACHED"
    FAILED = "FAILED"


class AgentRunState(BaseModel):
    """Request-scoped state used while the agent executes its loop."""

    session_id: str
    step_count: int = Field(default=0, ge=0)
    executions: list[ToolExecution] = Field(default_factory=list)
    status: RunStatus = RunStatus.RUNNING

    @field_validator("session_id")
    @classmethod
    def validate_session_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("session_id must not be empty.")

        return value
