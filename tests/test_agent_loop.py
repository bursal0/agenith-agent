import asyncio

import pytest

from agent.orchestrator import Orchestrator
from agent.registry import Registry
from core.base_tool import BaseTool
from core.exceptions import AgentLoopLimitError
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

    assert result.response == "Tamamlandı."
    assert result.sources == []
    assert [step.tool for step in result.steps] == ["example"]
    assert result.steps[0].success is True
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
    assert result.steps[0].success is False
    assert result.steps[0].summary == "Tool başarısız oldu."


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


class RaisingTool(ExampleTool):
    async def execute(self, context: Context, arguments: ToolArguments) -> ToolResult:
        raise RuntimeError("disk on fire")


class SearchLikeTool(BaseTool):
    """Returns cited answers the way search_documents does."""

    name = "search"
    description = "Fake search."
    arguments_model = ToolArguments

    def __init__(self, outputs: list[dict]):
        self.outputs = outputs

    async def execute(self, context: Context, arguments: ToolArguments) -> ToolResult:
        return ToolResult(success=True, output=self.outputs.pop(0), summary="2 passages")


def source(index: int, page: int) -> dict:
    return {
        "index": index,
        "document_id": 1,
        "filename": "a.pdf",
        "page": page,
        "snippet": f"text of page {page}",
        "score": 0.5,
    }


def use(name: str, **arguments) -> BrainResponse:
    return BrainResponse(
        decision=DecisionType.USE_TOOL,
        tool_call=ToolCall(name=name, arguments=arguments),
    )


def answer(text: str) -> BrainResponse:
    return BrainResponse(decision=DecisionType.DIRECT_RESPONSE, response=text)


def test_unknown_tools_and_bad_arguments_become_failed_steps() -> None:
    tool = ExampleTool()
    brain = ScriptedBrain(
        [use("missing_tool"), use("example", unexpected=1), answer("Özür dilerim.")]
    )

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(Context(user_input="x"))
    )

    assert result.response == "Özür dilerim."
    assert [(step.tool, step.success) for step in result.steps] == [
        ("missing_tool", False),
        ("example", False),
    ]
    assert "Unknown tool" in brain.states[1].executions[0].tool_result.error
    assert "Available tools: example" in brain.states[1].executions[0].tool_result.error
    assert "Invalid arguments" in brain.states[2].executions[1].tool_result.error
    assert result.steps[1].arguments == {"unexpected": 1}
    assert tool.calls == 0


def test_tool_exceptions_are_fed_back_instead_of_crashing() -> None:
    brain = ScriptedBrain([use("example"), answer("Bir hata oldu.")])

    result = asyncio.run(
        build_orchestrator(brain, RaisingTool(), max_steps=4).run(Context(user_input="x"))
    )

    assert result.response == "Bir hata oldu."
    assert result.steps[0].success is False
    assert "disk on fire" in brain.states[1].executions[0].tool_result.error


def test_sources_from_one_search_keep_their_numbering() -> None:
    tool = SearchLikeTool([{"answer": "A [1] B [2]", "sources": [source(1, 3), source(2, 5)]}])
    brain = ScriptedBrain([use("search"), answer("A [1] B [2]")])

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(Context(user_input="x"))
    )

    assert [(s.index, s.page) for s in result.sources] == [(1, 3), (2, 5)]
    assert result.steps[0].summary == "2 passages"


def test_sources_from_several_searches_are_merged_and_renumbered() -> None:
    tool = SearchLikeTool(
        [
            {"answer": "First [1][2]", "sources": [source(1, 3), source(2, 5)]},
            {"answer": "Second [1], [2] and [1, 2]", "sources": [source(1, 7), source(2, 5)]},
        ]
    )
    brain = ScriptedBrain([use("search"), use("search"), answer("done [1][2][3]")])

    result = asyncio.run(
        build_orchestrator(brain, tool, max_steps=4).run(Context(user_input="x"))
    )

    assert [(s.index, s.page) for s in result.sources] == [(1, 3), (2, 5), (3, 7)]
    second_output = brain.states[2].executions[1].tool_result.output
    # Page 7 becomes [3]; the already-known page 5 passage keeps [2].
    assert second_output["answer"] == "Second [3], [2] and [3][2]"
    assert [s["index"] for s in second_output["sources"]] == [3, 2]


def test_source_collector_keeps_only_cited_sources():
    from agent.source_collector import SourceCollector
    from models.tool_result import ToolResult

    collector = SourceCollector()
    collector.absorb(
        ToolResult(
            success=True,
            output={
                "answer": "x",
                "sources": [
                    {"index": i, "document_id": 1, "filename": "a.pdf",
                     "page": i, "snippet": f"s{i}", "score": 0.5}
                    for i in (1, 2, 3)
                ],
            },
        )
    )

    assert [s.index for s in collector.cited_in("A [1] and B [3].")] == [1, 3]
    assert len(collector.cited_in("No citations here.")) == 3
