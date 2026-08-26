from google import genai

from config.settings import Settings


class EmbeddingService:
    def __init__(self, settings: Settings):
        self._client = genai.Client(api_key=settings.gemini_api_key)
        self._model_name = settings.embedding_model_name

    def embed(self, text: str) -> list[float]:
        response = self._client.models.embed_content(
            model=self._model_name,
            contents=text,
        )

        return self._extract_values(response.embeddings[0].values)

    def embed_many(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []

        response = self._client.models.embed_content(
            model=self._model_name,
            contents=texts,
        )

        return [
            self._extract_values(embedding.values)
            for embedding in response.embeddings
        ]

    @staticmethod
    def _extract_values(values: list[float] | None) -> list[float]:
        if values is None:
            raise ValueError("Embedding response does not contain values.")

        return list(values)
