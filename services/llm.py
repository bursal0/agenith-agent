from google import genai

from config.settings import Settings
from core.exceptions import LLMServiceError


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
