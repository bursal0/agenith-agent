from google import genai
from google.genai import types

from config.settings import Settings
from core.exceptions import LLMServiceError
from models.llm_response import LLMResponse
from models.tool_call import ToolCall
from models.tool_definition import ToolDefinition
from models.tool_execution import ToolExecution


class LLMService:
    def __init__(self, settings: Settings):
        self._client = genai.Client(api_key=settings.gemini_api_key)
        self._model_name = settings.model_name

    async def generate(self, prompt: str) -> str:
        try:
            response = await self._client.aio.models.generate_content(
                model=self._model_name,
                contents=prompt,
            )

            if response.text is None:
                raise LLMServiceError("Gemini returned an empty response.")

            return response.text
        except LLMServiceError:
            raise
        except Exception as error:
            raise LLMServiceError("Gemini request failed.") from error

    async def generate_with_tools(
        self,
        prompt: str,
        tool_definitions: list[ToolDefinition],
        executions: list[ToolExecution],
    ) -> LLMResponse:
        declarations = [
            types.FunctionDeclaration(
                name=definition.name,
                description=definition.description,
                parameters_json_schema=definition.parameters,
            )
            for definition in tool_definitions
        ]
        config = types.GenerateContentConfig(
            tools=[types.Tool(function_declarations=declarations)],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            ),
        )
        contents = [
            types.Content(role="user", parts=[types.Part(text=prompt)])
        ]
        for execution in executions:
            contents.append(
                types.Content(
                    role="model",
                    parts=[
                        types.Part(
                            function_call=types.FunctionCall(
                                id=execution.tool_call.call_id,
                                name=execution.tool_call.name,
                                args=execution.tool_call.arguments,
                            ),
                            thought_signature=execution.tool_call.thought_signature,
                        )
                    ],
                )
            )
            function_response = (
                {"output": execution.tool_result.output}
                if execution.tool_result.success
                else {"error": execution.tool_result.error}
            )
            contents.append(
                types.Content(
                    role="user",
                    parts=[
                        types.Part(
                            function_response=types.FunctionResponse(
                                id=execution.tool_call.call_id,
                                name=execution.tool_call.name,
                                response=function_response,
                            )
                        )
                    ],
                )
            )

        try:
            response = await self._client.aio.models.generate_content(
                model=self._model_name,
                contents=contents,
                config=config,
            )
            tool_calls, text = self._parse_parts(response)
            result = LLMResponse(text=text, tool_calls=tool_calls)

            if result.text is None and not result.tool_calls:
                raise LLMServiceError("Gemini returned an empty response.")

            return result
        except LLMServiceError:
            raise
        except Exception as error:
            raise LLMServiceError("Gemini function-calling request failed.") from error

    @staticmethod
    def _parse_parts(
        response: types.GenerateContentResponse,
    ) -> tuple[list[ToolCall], str | None]:
        """Read tool calls (with their thought signatures) and text parts."""
        tool_calls: list[ToolCall] = []
        texts: list[str] = []
        candidates = response.candidates or []
        content = candidates[0].content if candidates else None

        for part in (content.parts if content and content.parts else []):
            if part.function_call is not None:
                tool_calls.append(
                    ToolCall(
                        call_id=part.function_call.id,
                        name=part.function_call.name or "",
                        arguments=part.function_call.args or {},
                        thought_signature=part.thought_signature,
                    )
                )
            elif part.text and not part.thought:
                texts.append(part.text)

        text = "".join(texts) if texts else None
        return tool_calls, text
