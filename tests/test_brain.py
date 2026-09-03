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
        tool_calls=[ToolCall(name="pdf_qa", arguments={"question": "Ana fikir?"})]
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
    assert response.tool_call.name == "pdf_qa"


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
