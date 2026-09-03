import pytest

from agent.registry import Registry
from core.base_tool import BaseTool
from core.exceptions import DuplicateToolError, ToolNotFoundError
from models.context import Context
from models.tool_arguments import ToolArguments
from models.tool_result import ToolResult


class ExampleTool(BaseTool):
    name = "example"
    description = "A test tool."
    arguments_model = ToolArguments

    async def execute(self, context: Context, arguments: ToolArguments) -> ToolResult:
        return ToolResult(success=True, output=context.user_input)


def test_registry_registers_and_returns_a_tool() -> None:
    registry = Registry()
    tool = ExampleTool()

    registry.register(tool)

    assert registry.get("example") is tool
    assert registry.list_tools() == [tool]
    assert registry.list_definitions()[0].name == "example"


def test_registry_rejects_duplicate_tool_names() -> None:
    registry = Registry()
    registry.register(ExampleTool())

    with pytest.raises(DuplicateToolError):
        registry.register(ExampleTool())


def test_registry_rejects_unknown_tool_names() -> None:
    with pytest.raises(ToolNotFoundError):
        Registry().get("missing")
