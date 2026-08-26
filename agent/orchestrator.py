from agent.brain import Brain
from agent.registry import Registry
from models.agent_response import AgentResponse
from models.brain_response import DecisionType
from models.context import Context


class Orchestrator:
    def __init__(self, brain: Brain, registry: Registry):
        self._brain = brain
        self._registry = registry

    async def run(self, context: Context) -> AgentResponse:
        brain_response = await self._brain.think(context)

        if brain_response.decision in (
            DecisionType.DIRECT_RESPONSE,
            DecisionType.ASK_USER,
        ):
            return AgentResponse(response=brain_response.response)

        tool = self._registry.get(brain_response.tool_name)
        tool_result = await tool.execute(context)
        context.tool_result = tool_result

        final_response = await self._brain.think(context)

        return AgentResponse(response=final_response.response)
