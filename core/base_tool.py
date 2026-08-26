from abc import ABC, abstractmethod

from models.context import Context
from models.tool_result import ToolResult


class BaseTool(ABC):
    name: str
    description: str

    @abstractmethod
    async def execute(self, context: Context) -> ToolResult:
        ...
