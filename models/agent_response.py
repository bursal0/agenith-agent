from pydantic import BaseModel, Field

from models.agent_trace import AgentStep, SourceReference


class AgentResponse(BaseModel):
    response: str
    sources: list[SourceReference] = Field(default_factory=list)
    steps: list[AgentStep] = Field(default_factory=list)
