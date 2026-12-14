import faiss
import numpy as np


def encode_embedding(values: list[float]) -> bytes:
    """Serialize an embedding as compact float32 bytes for the database."""
    return np.asarray(values, dtype="float32").tobytes()


def decode_embedding(data: bytes) -> np.ndarray:
    return np.frombuffer(data, dtype="float32")


def _normalize_rows(vectors: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return (vectors / norms).astype("float32")


class VectorStore:
    """Dense cosine-similarity search backed by a FAISS inner-product index.

    Vectors are L2-normalized, so the inner product equals cosine similarity.
    """

    def __init__(self):
        self._index: faiss.IndexFlatIP | None = None
        self._chunks: list[str] = []

    def build(
        self,
        embeddings: list[list[float]] | np.ndarray,
        chunks: list[str],
    ) -> None:
        if len(embeddings) == 0:
            raise ValueError("embeddings must not be empty.")

        if len(embeddings) != len(chunks):
            raise ValueError("embeddings and chunks must have the same length.")

        dimension = len(embeddings[0])
        if dimension == 0:
            raise ValueError("embedding vectors must not be empty.")

        if any(len(embedding) != dimension for embedding in embeddings):
            raise ValueError("all embedding vectors must have the same dimension.")

        vectors = _normalize_rows(np.asarray(embeddings, dtype="float32"))
        self._index = faiss.IndexFlatIP(dimension)
        self._index.add(vectors)
        self._chunks = list(chunks)

    @property
    def dimension(self) -> int | None:
        return None if self._index is None else self._index.d

    def search_with_scores(
        self,
        query_embedding: list[float] | np.ndarray,
        k: int = 5,
    ) -> list[tuple[int, float]]:
        """Return up to k (chunk_position, cosine_similarity) pairs."""
        if self._index is None:
            raise ValueError("build must be called before search.")

        if k <= 0:
            raise ValueError("k must be greater than zero.")

        if len(query_embedding) != self._index.d:
            raise ValueError("query embedding dimension does not match the index.")

        query_vector = _normalize_rows(
            np.asarray([query_embedding], dtype="float32")
        )
        scores, indexes = self._index.search(
            query_vector,
            min(k, self._index.ntotal),
        )

        return [
            (int(index), float(score))
            for index, score in zip(indexes[0], scores[0])
            if index != -1
        ]

    def search(
        self,
        query_embedding: list[float],
        k: int = 5,
    ) -> list[str]:
        return [
            self._chunks[index]
            for index, _ in self.search_with_scores(query_embedding, k)
        ]
