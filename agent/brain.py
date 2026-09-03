from agent.registry import Registry
from core.exceptions import InvalidBrainResponseError
from models.brain_response import BrainResponse, DecisionType
from models.context import Context
from models.agent_run_state import AgentRunState
from models.conversation_state import ConversationState
from prompts.brain_prompt import build_routing_prompt
from services.llm import LLMService


class Brain:
    def __init__(self, registry: Registry, llm_service: LLMService):
        self._registry = registry
        self._llm_service = llm_service

    async def think(
        self,
        context: Context,
        run_state: AgentRunState,
        conversation: ConversationState,
    ) -> BrainResponse:
        response = await self._llm_service.generate_with_tools(
            prompt=self._build_routing_prompt(context, conversation),
            tool_definitions=self._registry.list_definitions(),
            executions=run_state.executions,
        )

        if len(response.tool_calls) > 1:
            raise InvalidBrainResponseError(
                "The current agent runtime supports one tool call per step."
            )

        if response.tool_calls:
            return BrainResponse(
                decision=DecisionType.USE_TOOL,
                tool_call=response.tool_calls[0],
            )

        if response.text is None or not response.text.strip():
            raise InvalidBrainResponseError("LLM returned an empty direct response.")

        return BrainResponse(
            decision=DecisionType.DIRECT_RESPONSE,
            response=response.text,
        )

    def _build_routing_prompt(
        self,
        context: Context,
        conversation: ConversationState,
    ) -> str:
        return build_routing_prompt(
            user_input=context.user_input,
            conversation_messages=conversation.messages,
        )
