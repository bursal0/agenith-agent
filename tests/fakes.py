"""Deterministic stand-ins for Gemini services; tests never touch the network."""

import zlib

from config.settings import Settings
from services.bm25 import tokenize

TEST_SECRET_KEY = "test-secret-key-that-is-at-least-32-bytes-long"


def build_settings(**overrides) -> Settings:
    values = {
        "gemini_api_key": "test-key",
        "embedding_model_name": "test-embedding",
        "jwt_secret_key": TEST_SECRET_KEY,
    }
    values.update(overrides)
    return Settings(_env_file=None, **values)


class FakeEmbeddingService:
    """Hashed bag-of-words vectors: texts sharing words are similar."""

    dimension = 32

    def __init__(self, fail: bool = False):
        self.fail = fail
        self.batch_sizes: list[int] = []
        self.queries: list[str] = []

    def _vector(self, text: str) -> list[float]:
        vector = [0.0] * self.dimension
        for token in tokenize(text):
            vector[zlib.crc32(token.encode()) % self.dimension] += 1.0
        return vector

    def embed(self, text: str, task_type: str | None = None) -> list[float]:
        if self.fail:
            raise RuntimeError("embedding unavailable")
        self.queries.append(text)
        return self._vector(text)

    def embed_many(
        self,
        texts: list[str],
        task_type: str | None = None,
    ) -> list[list[float]]:
        if self.fail:
            raise RuntimeError("embedding unavailable")
        self.batch_sizes.append(len(texts))
        return [self._vector(text) for text in texts]


class FakeLLMService:
    """Returns scripted replies for generate(); records every prompt."""

    def __init__(
        self,
        replies: list[str] | None = None,
        default: str = "fake answer [1]",
    ):
        self.replies = list(replies or [])
        self.default = default
        self.prompts: list[str] = []

    async def generate(self, prompt: str) -> str:
        self.prompts.append(prompt)
        if self.replies:
            return self.replies.pop(0)
        return self.default


def build_document_service(
    tmp_path,
    embedding_service: FakeEmbeddingService | None = None,
    chunk_size: int = 200,
    chunk_overlap: int = 20,
    max_upload_bytes: int = 1024 * 1024,
):
    """Return (session_factory, DocumentService, alice_id, bob_id) on a temp DB."""
    from database.session import (
        create_all_tables,
        create_database_engine,
        create_session_factory,
    )
    from repositories.user_repository import UserRepository
    from services.chunker import TextChunker
    from services.document_service import DocumentService
    from services.pdf_loader import PDFLoader

    engine = create_database_engine(f"sqlite:///{tmp_path / 'agenith-test.db'}")
    create_all_tables(engine)
    session_factory = create_session_factory(engine)
    with session_factory() as session:
        users = UserRepository(session)
        alice = users.create("alice@example.com", "alice-hash")
        bob = users.create("bob@example.com", "bob-hash")
        session.commit()

    service = DocumentService(
        session_factory=session_factory,
        pdf_loader=PDFLoader(),
        chunker=TextChunker(chunk_size, chunk_overlap),
        embedding_service=embedding_service or FakeEmbeddingService(),
        upload_dir=tmp_path / "uploads",
        max_upload_bytes=max_upload_bytes,
    )
    return session_factory, service, alice.id, bob.id
