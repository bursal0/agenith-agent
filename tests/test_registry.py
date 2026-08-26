import pytest

from agent.registry import Registry
from core.base_tool import BaseTool
from core.exceptions import DuplicateToolError, ToolNotFoundError
from models.context import Context
from models.tool_result import ToolResult


class ExampleTool(BaseTool):
    name = "example"
    description = "A test tool."

    async def execute(self, context: Context) -> ToolResult:
        return ToolResult(success=True, output=context.user_input)


def test_registry_registers_and_returns_a_tool() -> None:
    registry = Registry()
    tool = ExampleTool()

    registry.register(tool)

    assert registry.get("example") is tool
    assert registry.list_tools() == [tool]


def test_registry_rejects_duplicate_tool_names() -> None:
    registry = Registry()
    registry.register(ExampleTool())

    with pytest.raises(DuplicateToolError):
        registry.register(ExampleTool())


def test_registry_rejects_unknown_tool_names() -> None:
    with pytest.raises(ToolNotFoundError):
        Registry().get("missing")
