from enum import Enum

from pydantic import BaseModel, model_validator


class DecisionType(str, Enum):
    DIRECT_RESPONSE = "DIRECT_RESPONSE"
    USE_TOOL = "USE_TOOL"
    ASK_USER = "ASK_USER"


class BrainResponse(BaseModel):
    decision: DecisionType
    tool_name: str | None = None
    response: str | None = None

    @model_validator(mode="after")
    def validate_response(self):
        if self.decision == DecisionType.DIRECT_RESPONSE:
            if self.response is None or not self.response.strip():
                raise ValueError(
                    "DIRECT_RESPONSE requires a non-empty response."
                )

            if self.tool_name is not None:
                raise ValueError(
                    "DIRECT_RESPONSE must not contain tool_name."
                )

        elif self.decision == DecisionType.USE_TOOL:
            if self.tool_name is None or not self.tool_name.strip():
                raise ValueError(
                    "USE_TOOL requires a non-empty tool_name."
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

            if self.tool_name is not None:
                raise ValueError(
                    "ASK_USER must not contain tool_name."
                )

        return self