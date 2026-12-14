from google import genai
from google.genai import types

from config.settings import Settings

# Gemini task types tune embeddings for the asymmetric retrieval use case.
RETRIEVAL_DOCUMENT = "RETRIEVAL_DOCUMENT"
RETRIEVAL_QUERY = "RETRIEVAL_QUERY"


class EmbeddingService:
    """Synchronous Gemini embedding client.

    Callers in async code should run these methods with ``asyncio.to_thread``
    so network calls do not block the event loop.
    """

    max_batch_size = 100

    def __init__(self, settings: Settings):
        self._client = genai.Client(api_key=settings.gemini_api_key)
        self._model_name = settings.embedding_model_name

    def embed(self, text: str, task_type: str | None = None) -> list[float]:
        response = self._client.models.embed_content(
            model=self._model_name,
            contents=text,
            config=self._config(task_type),
        )

        return self._extract_values(response.embeddings[0].values)

    def embed_many(
        self,
        texts: list[str],
        task_type: str | None = None,
    ) -> list[list[float]]:
        if not texts:
            return []

        if len(texts) > self.max_batch_size:
            raise ValueError(
                f"embed_many accepts at most {self.max_batch_size} texts."
            )

        response = self._client.models.embed_content(
            model=self._model_name,
            contents=texts,
            config=self._config(task_type),
        )

        return [
            self._extract_values(embedding.values)
            for embedding in response.embeddings
        ]

    @staticmethod
    def _config(task_type: str | None) -> types.EmbedContentConfig | None:
        if task_type is None:
            return None

        return types.EmbedContentConfig(task_type=task_type)

    @staticmethod
    def _extract_values(values: list[float] | None) -> list[float]:
        if values is None:
            raise ValueError("Embedding response does not contain values.")

        return list(values)
