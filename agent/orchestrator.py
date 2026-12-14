import logging

from pydantic import ValidationError

from agent.brain import Brain
from agent.memory_manager import MemoryManager
from agent.registry import Registry
from agent.source_collector import SourceCollector
from core.exceptions import AgentLoopLimitError, ToolNotFoundError
from models.agent_response import AgentResponse
from models.agent_run_state import AgentRunState, RunStatus
from models.agent_trace import AgentStep
from models.brain_response import DecisionType
from models.context import Context
from models.conversation_state import ConversationMessage, MessageRole
from models.tool_call import ToolCall
from models.tool_execution import ToolExecution
from models.tool_result import ToolResult

logger = logging.getLogger(__name__)

SUMMARY_MAX_CHARS = 160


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
        collector = SourceCollector()
        steps: list[AgentStep] = []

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
                response = AgentResponse(
                    response=brain_response.response,
                    sources=collector.cited_in(brain_response.response),
                    steps=steps,
                )
                await self._memory_manager.append(
                    context.user_id,
                    context.session_id,
                    [
                        ConversationMessage(
                            role=MessageRole.USER,
                            content=context.user_input,
                        ),
                        ConversationMessage(
                            role=MessageRole.ASSISTANT,
                            content=response.response,
                            sources=response.sources,
                            steps=response.steps,
                        ),
                    ],
                )
                return response

            if brain_response.tool_call is None:
                run_state.status = RunStatus.FAILED
                raise ValueError("USE_TOOL decisions must include a tool call.")

            if run_state.step_count >= self._max_agent_steps:
                run_state.status = RunStatus.MAX_STEPS_REACHED
                raise AgentLoopLimitError(
                    "Agent reached the maximum number of tool steps."
                )

            tool_call = brain_response.tool_call
            tool_result = collector.absorb(
                await self._execute_tool(context, tool_call)
            )
            run_state.executions.append(
                ToolExecution(tool_call=tool_call, tool_result=tool_result)
            )
            steps.append(self._to_step(tool_call, tool_result))
            run_state.step_count += 1

    async def _execute_tool(self, context: Context, tool_call: ToolCall) -> ToolResult:
        """Run one tool; every failure becomes a failed ToolResult.

        Failed results are fed back to the LLM so it can correct itself or
        explain the problem, instead of failing the whole HTTP request.
        """
        try:
            tool = self._registry.get(tool_call.name)
        except ToolNotFoundError:
            available = ", ".join(t.name for t in self._registry.list_tools())
            return ToolResult(
                success=False,
                error=f"Unknown tool '{tool_call.name}'. Available tools: {available}.",
            )

        try:
            arguments = tool.parse_arguments(tool_call.arguments)
        except ValidationError as error:
            return ToolResult(
                success=False,
                error=(
                    f"Invalid arguments for {tool_call.name}: "
                    f"{error.errors(include_url=False)}"
                ),
            )

        try:
            return await tool.execute(context, arguments)
        except Exception as error:
            logger.exception("Tool %s raised an exception.", tool_call.name)
            return ToolResult(
                success=False,
                error=f"Tool {tool_call.name} failed: {error}",
            )

    @staticmethod
    def _to_step(tool_call: ToolCall, tool_result: ToolResult) -> AgentStep:
        summary = tool_result.summary or (
            "Completed" if tool_result.success else tool_result.error or "Failed"
        )
        if len(summary) > SUMMARY_MAX_CHARS:
            summary = summary[: SUMMARY_MAX_CHARS - 1].rstrip() + "…"

        return AgentStep(
            tool=tool_call.name,
            arguments=dict(tool_call.arguments),
            success=tool_result.success,
            summary=summary,
        )
