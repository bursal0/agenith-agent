from core.base_tool import BaseTool
from core.exceptions import DuplicateToolError, ToolNotFoundError
from models.tool_definition import ToolDefinition


class Registry:

    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        if not isinstance(tool, BaseTool):
            raise TypeError("Only BaseTool instances can be registered.")

        if tool.name in self._tools:
            raise DuplicateToolError(
                f"Tool '{tool.name}' is already registered."
            )

        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool:

        if name not in self._tools:
            raise ToolNotFoundError(f"Tool '{name}' not found.")

        return self._tools[name]

    def list_tools(self) -> list[BaseTool]:
        return list(self._tools.values())

    def list_definitions(self) -> list[ToolDefinition]:
        return [tool.get_definition() for tool in self._tools.values()]
