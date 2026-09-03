import asyncio

import pytest

from agent.orchestrator import Orchestrator
from agent.registry import Registry
from core.base_tool import BaseTool
from core.exceptions import AgentLoopLimitError
from models.agent_response import AgentResponse
from models.brain_response import BrainResponse, DecisionType
from models.context import Context
from agent.memory_manager import MemoryManager
from memory.in_memory_conversation_store import InMemoryConversationStore
from models.tool_arguments import ToolArguments
from models.tool_call import ToolCall
from models.tool_result import ToolResult


class ExampleTool(BaseTool):
    name = "example"
    description = "A deterministic test tool."
    arguments_model = ToolArguments

    def __init__(self):
        self.calls = 0

    async def execute(self, context: Context, arguments: ToolArguments) -> ToolResult:
        self.calls += 1
        return ToolResult(success=True, output=f"tool result {self.calls}")


class FailingTool(ExampleTool):
    async def execute(self, context: Context, arguments: ToolArguments) -> ToolResult:
        self.calls += 1
        return ToolResult(success=False, error="Tool başarısız oldu.")


class ScriptedBrain:
    def __init__(self, responses: list[BrainResponse]):
        self._responses = responses
        self.states = []
        self.conversations = []

    async def think(self, context: Context, run_state, conversation) -> BrainResponse:
        self.states.append(run_state.model_copy(deep=True))
        self.conversations.append(conversation.model_copy(deep=True))
        return self._responses.pop(0)


def build_orchestrator(brain: ScriptedBrain, tool: ExampleTool, max_steps: int):
    registry = Registry()
    registry.register(tool)
    memory_manager = MemoryManager(InMemoryConversationStore(), max_messages=10)
    return Orchestrator(brain, registry, max_steps, memory_manager)


def test_agent_loop_runs_a_tool_then_returns_a_final_response() -> None:
    tool = ExampleTool()
    brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
            BrainResponse(
                decision=DecisionType.DIRECT_RESPONSE,
                response="Tamamlandı.",
            ),
        ]
    )

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(
            Context(user_input="Bir işlem yap")
        )
    )

    assert result == AgentResponse(response="Tamamlandı.")
    assert tool.calls == 1
    assert brain.states[1].step_count == 1
    assert len(brain.states[1].executions) == 1


def test_agent_loop_allows_multiple_tool_steps() -> None:
    tool = ExampleTool()
    brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
            BrainResponse(
                decision=DecisionType.DIRECT_RESPONSE,
                response="İki adım tamamlandı.",
            ),
        ]
    )

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(
            Context(user_input="İki işlem yap")
        )
    )

    assert result.response == "İki adım tamamlandı."
    assert tool.calls == 2
    assert brain.states[2].step_count == 2


def test_agent_loop_stops_before_a_tool_call_over_the_limit() -> None:
    tool = ExampleTool()
    brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
        ]
    )

    with pytest.raises(AgentLoopLimitError):
        asyncio.run(
            build_orchestrator(brain, tool, max_steps=1).run(
                Context(user_input="Sınırı aş")
            )
        )

    assert tool.calls == 1


def test_agent_loop_keeps_failed_tool_results_for_the_next_turn() -> None:
    tool = FailingTool()
    brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=ToolCall(name="example"),
            ),
            BrainResponse(
                decision=DecisionType.DIRECT_RESPONSE,
                response="Tool çalışmadı; lütfen yeniden deneyin.",
            ),
        ]
    )

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(
            Context(user_input="İşlem yap")
        )
    )

    assert result.response == "Tool çalışmadı; lütfen yeniden deneyin."
    assert brain.states[1].executions[0].tool_result.success is False


def test_orchestrator_reuses_conversation_for_the_same_session() -> None:
    store = InMemoryConversationStore()
    memory_manager = MemoryManager(store, max_messages=10)
    tool = ExampleTool()
    registry = Registry()
    registry.register(tool)
    first_brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.DIRECT_RESPONSE,
                response="İlk cevap.",
            )
        ]
    )
    first_orchestrator = Orchestrator(
        first_brain,
        registry,
        4,
        memory_manager,
    )
    asyncio.run(
        first_orchestrator.run(
            Context(user_input="İlk mesaj.", session_id="shared-session")
        )
    )

    second_brain = ScriptedBrain(
        [
            BrainResponse(
                decision=DecisionType.DIRECT_RESPONSE,
                response="İkinci cevap.",
            )
        ]
    )
    second_orchestrator = Orchestrator(
        second_brain,
        registry,
        4,
        memory_manager,
    )
    asyncio.run(
        second_orchestrator.run(
            Context(user_input="İkinci mesaj.", session_id="shared-session")
        )
    )

    assert [
        message.content for message in second_brain.conversations[0].messages
    ] == ["İlk mesaj.", "İlk cevap."]
