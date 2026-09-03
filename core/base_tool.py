from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel

from models.context import Context
from models.tool_definition import ToolDefinition
from models.tool_result import ToolResult


class BaseTool(ABC):
    name: str
    description: str
    arguments_model: type[BaseModel]

    def get_definition(self) -> ToolDefinition:
        return ToolDefinition(
            name=self.name,
            description=self.description,
            parameters=self.arguments_model.model_json_schema(),
        )

    def parse_arguments(self, arguments: dict[str, Any]) -> BaseModel:
        return self.arguments_model.model_validate(arguments)

    @abstractmethod
    async def execute(
        self,
        context: Context,
        arguments: BaseModel,
    ) -> ToolResult:
        ...
