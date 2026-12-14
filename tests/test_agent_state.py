import pytest
from pydantic import ValidationError

from models.agent_run_state import AgentRunState, RunStatus
from models.conversation_state import (
    ConversationMessage,
    ConversationState,
    MessageRole,
)
from models.tool_call import ToolCall
from models.tool_execution import ToolExecution
from models.tool_result import ToolResult


def test_agent_run_state_tracks_tool_executions() -> None:
    state = AgentRunState(session_id="session-1")
    execution = ToolExecution(
        tool_call=ToolCall(name="search_documents", arguments={"question": "Ana fikir?"}),
        tool_result=ToolResult(success=True, output="RAG"),
    )

    state.step_count += 1
    state.executions.append(execution)
    state.status = RunStatus.COMPLETED

    assert state.step_count == 1
    assert state.executions == [execution]
    assert state.status == RunStatus.COMPLETED


def test_conversation_state_keeps_messages_in_order() -> None:
    state = ConversationState(session_id="session-1")
    state.messages.append(
        ConversationMessage(role=MessageRole.USER, content="Merhaba")
    )
    state.messages.append(
        ConversationMessage(
            role=MessageRole.ASSISTANT,
            content="Merhaba, nasıl yardımcı olabilirim?",
        )
    )

    assert [message.role for message in state.messages] == [
        MessageRole.USER,
        MessageRole.ASSISTANT,
    ]


def test_state_rejects_blank_session_ids_and_messages() -> None:
    with pytest.raises(ValidationError):
        AgentRunState(session_id="  ")

    with pytest.raises(ValidationError):
        ConversationMessage(role=MessageRole.USER, content="  ")
