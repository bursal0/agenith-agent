import asyncio

from agent.brain import Brain
from agent.registry import Registry
from models.agent_run_state import AgentRunState
from models.conversation_state import ConversationState
from models.context import Context
from models.llm_response import LLMResponse
from models.tool_call import ToolCall


class FakeLLMService:
    def __init__(self, response: LLMResponse | str):
        self.response = response

    async def generate_with_tools(
        self,
        prompt: str,
        tool_definitions,
        executions,
    ) -> LLMResponse:
        assert isinstance(self.response, LLMResponse)
        return self.response


def test_brain_returns_a_native_tool_call() -> None:
    raw_response = LLMResponse(
        tool_calls=[ToolCall(name="search_documents", arguments={"question": "Ana fikir?"})]
    )
    brain = Brain(Registry(), FakeLLMService(raw_response))

    response = asyncio.run(
        brain.think(
            Context(user_input="Selam"),
            AgentRunState(session_id="test-session"),
            ConversationState(session_id="test-session"),
        )
    )

    assert response.decision.value == "USE_TOOL"
    assert response.tool_call is not None
    assert response.tool_call.name == "search_documents"


def test_brain_returns_a_direct_native_response() -> None:
    brain = Brain(Registry(), FakeLLMService(LLMResponse(text="Merhaba")))

    response = asyncio.run(
        brain.think(
            Context(user_input="Selam"),
            AgentRunState(session_id="test-session"),
            ConversationState(session_id="test-session"),
        )
    )

    assert response.decision.value == "DIRECT_RESPONSE"
    assert response.response == "Merhaba"


class RecordingLLMService:
    def __init__(self):
        self.prompt = ""

    async def generate_with_tools(self, prompt, tool_definitions, executions):
        self.prompt = prompt
        return LLMResponse(text="ok")


class FakeCatalog:
    def list_for_user(self, user_id: int):
        from types import SimpleNamespace

        return [
            SimpleNamespace(id=3, filename="rapor.pdf", page_count=12),
            SimpleNamespace(id=5, filename="notes.pdf", page_count=2),
        ]


def test_brain_prompt_includes_library_scope_and_citation_rules() -> None:
    llm = RecordingLLMService()
    brain = Brain(Registry(), llm, document_catalog=FakeCatalog())

    asyncio.run(
        brain.think(
            Context(user_input="Özetle", user_id=1, document_ids=[3]),
            AgentRunState(session_id="s"),
            ConversationState(session_id="s"),
        )
    )

    assert "id=3: rapor.pdf (12 pages)" in llm.prompt
    assert "id=5: notes.pdf (2 pages)" in llm.prompt
    assert "selected these documents for this request: id=3 (rapor.pdf)" in llm.prompt
    assert "same language" in llm.prompt
    assert "[n] citation" in llm.prompt
    assert "search_documents" in llm.prompt and "document_analysis" in llm.prompt


def test_brain_runs_the_first_of_several_parallel_tool_calls() -> None:
    raw_response = LLMResponse(
        tool_calls=[ToolCall(name="first"), ToolCall(name="second")]
    )
    brain = Brain(Registry(), FakeLLMService(raw_response))

    response = asyncio.run(
        brain.think(
            Context(user_input="Selam"),
            AgentRunState(session_id="s"),
            ConversationState(session_id="s"),
        )
    )

    assert response.tool_call.name == "first"
