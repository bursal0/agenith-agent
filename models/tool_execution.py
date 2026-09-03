from pydantic import BaseModel

from models.tool_call import ToolCall
from models.tool_result import ToolResult


class ToolExecution(BaseModel):
    """One completed tool call within a single agent run."""

    tool_call: ToolCall
    tool_result: ToolResult
