import faiss
import numpy as np


class VectorStore:
    def __init__(self):
        self._index: faiss.IndexFlatL2 | None = None
        self._chunks: list[str] = []

    def build(
        self,
        embeddings: list[list[float]],
        chunks: list[str],
    ) -> None:
        if not embeddings:
            raise ValueError("embeddings must not be empty.")

        if len(embeddings) != len(chunks):
            raise ValueError("embeddings and chunks must have the same length.")

        dimension = len(embeddings[0])
        if dimension == 0:
            raise ValueError("embedding vectors must not be empty.")

        if any(len(embedding) != dimension for embedding in embeddings):
            raise ValueError("all embedding vectors must have the same dimension.")

        vectors = np.asarray(embeddings, dtype="float32")
        self._index = faiss.IndexFlatL2(dimension)
        self._index.add(vectors)
        self._chunks = list(chunks)

    def search(
        self,
        query_embedding: list[float],
        k: int = 5,
    ) -> list[str]:
        if self._index is None:
            raise ValueError("build must be called before search.")

        if k <= 0:
            raise ValueError("k must be greater than zero.")

        if len(query_embedding) != self._index.d:
            raise ValueError("query embedding dimension does not match the index.")

        query_vector = np.asarray([query_embedding], dtype="float32")
        _, indexes = self._index.search(
            query_vector,
            min(k, self._index.ntotal),
        )

        return [self._chunks[index] for index in indexes[0] if index != -1]
