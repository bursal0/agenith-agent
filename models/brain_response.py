from enum import Enum

from pydantic import BaseModel, model_validator

from models.tool_call import ToolCall


class DecisionType(str, Enum):
    DIRECT_RESPONSE = "DIRECT_RESPONSE"
    USE_TOOL = "USE_TOOL"
    ASK_USER = "ASK_USER"


class BrainResponse(BaseModel):
    decision: DecisionType
    tool_call: ToolCall | None = None
    response: str | None = None

    @model_validator(mode="after")
    def validate_response(self):
        if self.decision == DecisionType.DIRECT_RESPONSE:
            if self.response is None or not self.response.strip():
                raise ValueError(
                    "DIRECT_RESPONSE requires a non-empty response."
                )

            if self.tool_call is not None:
                raise ValueError(
                    "DIRECT_RESPONSE must not contain tool_call."
                )

        elif self.decision == DecisionType.USE_TOOL:
            if self.tool_call is None:
                raise ValueError(
                    "USE_TOOL requires a tool_call."
                )

            if self.response is not None:
                raise ValueError(
                    "USE_TOOL must not contain response."
                )

        elif self.decision == DecisionType.ASK_USER:
            if self.response is None or not self.response.strip():
                raise ValueError(
                    "ASK_USER requires a non-empty response."
                )

            if self.tool_call is not None:
                raise ValueError(
                    "ASK_USER must not contain tool_call."
                )

        return self
