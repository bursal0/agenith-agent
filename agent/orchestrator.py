from agent.brain import Brain
from agent.memory_manager import MemoryManager
from agent.registry import Registry
from core.exceptions import AgentLoopLimitError
from models.agent_response import AgentResponse
from models.agent_run_state import AgentRunState, RunStatus
from models.brain_response import DecisionType
from models.context import Context
from models.conversation_state import ConversationMessage, MessageRole
from models.tool_execution import ToolExecution


class Orchestrator:
    def __init__(
        self,
        brain: Brain,
        registry: Registry,
        max_agent_steps: int,
        memory_manager: MemoryManager,
    ):
        self._brain = brain
        self._registry = registry
        self._max_agent_steps = max_agent_steps
        self._memory_manager = memory_manager

    async def run(self, context: Context) -> AgentResponse:
        run_state = AgentRunState(session_id=context.session_id)
        conversation = await self._memory_manager.load(
            context.user_id,
            context.session_id,
        )

        while True:
            brain_response = await self._brain.think(
                context,
                run_state,
                conversation,
            )

            if brain_response.decision in (
                DecisionType.DIRECT_RESPONSE,
                DecisionType.ASK_USER,
            ):
                run_state.status = RunStatus.COMPLETED
                new_messages = [
                    ConversationMessage(
                        role=MessageRole.USER,
                        content=context.user_input,
                    ),
                    ConversationMessage(
                        role=MessageRole.ASSISTANT,
                        content=brain_response.response,
                    ),
                ]
                await self._memory_manager.append(
                    context.user_id,
                    context.session_id,
                    new_messages,
                )
                return AgentResponse(response=brain_response.response)

            if brain_response.tool_call is None:
                run_state.status = RunStatus.FAILED
                raise ValueError("USE_TOOL decisions must include a tool call.")

            if run_state.step_count >= self._max_agent_steps:
                run_state.status = RunStatus.MAX_STEPS_REACHED
                raise AgentLoopLimitError(
                    "Agent reached the maximum number of tool steps."
                )

            tool = self._registry.get(brain_response.tool_call.name)
            arguments = tool.parse_arguments(brain_response.tool_call.arguments)
            tool_result = await tool.execute(context, arguments)
            run_state.executions.append(
                ToolExecution(
                    tool_call=brain_response.tool_call,
                    tool_result=tool_result,
                )
            )
            run_state.step_count += 1
