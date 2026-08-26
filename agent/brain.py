import json

from pydantic import ValidationError

from agent.registry import Registry
from core.exceptions import InvalidBrainResponseError
from models.brain_response import BrainResponse, DecisionType
from models.context import Context
from prompts.brain_prompt import build_response_prompt, build_routing_prompt
from services.llm import LLMService


class Brain:
    def __init__(self, registry: Registry, llm_service: LLMService):
        self._registry = registry
        self._llm_service = llm_service

    async def think(self, context: Context) -> BrainResponse:
        if context.tool_result is None:
            prompt = self._build_routing_prompt(context)
        else:
            prompt = self._build_response_prompt(context)

        raw_response = await self._llm_service.generate(prompt)
        response = self._parse_response(raw_response)
        self._validate_response(response, context)

        return response

    def _build_routing_prompt(self, context: Context) -> str:
        return build_routing_prompt(
            user_input=context.user_input,
            tools=self._registry.list_tools(),
        )

    def _build_response_prompt(self, context: Context) -> str:
        if context.tool_result is None:
            raise ValueError("Response prompt requires a tool result.")

        return build_response_prompt(
            user_input=context.user_input,
            tool_result=context.tool_result,
        )

    def _parse_response(self, raw_response: str) -> BrainResponse:
        try:
            data = json.loads(self._normalize_json_response(raw_response))
            return BrainResponse.model_validate(data)
        except (json.JSONDecodeError, ValidationError) as error:
            raise InvalidBrainResponseError(
                "LLM returned an invalid brain response."
            ) from error

    @staticmethod
    def _normalize_json_response(raw_response: str) -> str:
        response = raw_response.strip()
        lines = response.splitlines()

        if (
            len(lines) >= 2
            and lines[0].strip().startswith("```")
            and lines[-1].strip() == "```"
        ):
            return "\n".join(lines[1:-1]).strip()

        return response

    def _validate_response(
        self,
        response: BrainResponse,
        context: Context,
    ) -> None:
        if (
            context.tool_result is not None
            and response.decision != DecisionType.DIRECT_RESPONSE
        ):
            raise InvalidBrainResponseError(
                "Response mode requires a DIRECT_RESPONSE decision."
            )
