import asyncio
import logging
import threading
from collections import OrderedDict
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np

from models.retrieval import RetrievedChunk, StoredChunk
from services.bm25 import BM25Index
from services.embedding import RETRIEVAL_QUERY, EmbeddingService
from services.document_service import DocumentService
from services.rank_fusion import reciprocal_rank_fusion
from services.reranker import LLMReranker
from services.vector_store import VectorStore, decode_embedding

logger = logging.getLogger(__name__)

RRF_K = 60
CacheKey = tuple[int, tuple[int, ...] | None, int, int]


@dataclass
class _ScopeIndex:
    chunks: list[StoredChunk]
    bm25: BM25Index
    vectors: VectorStore | None


class HybridRetriever:
    """BM25 + dense retrieval, fused with RRF and optionally LLM-reranked.

    Pipeline for one question:
    1. load the user's chunks in scope (indexes are cached per scope);
    2. BM25 top-N and FAISS cosine top-N;
    3. Reciprocal Rank Fusion (k=60) of both rankings;
    4. LLM rerank of the best ``rerank_candidates`` (falls back to fused order);
    5. return the best ``top_k`` passages.
    """

    def __init__(
        self,
        document_service: DocumentService,
        embedding_service: EmbeddingService,
        reranker: LLMReranker,
        top_k: int,
        rerank_candidates: int,
        enable_rerank: bool,
        pool_size: int = 30,
        cache_size: int = 16,
    ):
        self._document_service = document_service
        self._embedding_service = embedding_service
        self._reranker = reranker
        self._top_k = top_k
        self._rerank_candidates = max(rerank_candidates, top_k)
        self._enable_rerank = enable_rerank
        self._pool_size = max(pool_size, self._rerank_candidates)
        self._cache_size = cache_size
        self._cache: OrderedDict[CacheKey, _ScopeIndex] = OrderedDict()
        # Index building runs in worker threads, so cache access is locked.
        self._cache_lock = threading.Lock()

    async def retrieve(
        self,
        user_id: int,
        question: str,
        document_ids: Sequence[int] | None = None,
    ) -> list[RetrievedChunk]:
        scope_ids = tuple(sorted(set(document_ids))) if document_ids else None
        index = await asyncio.to_thread(self._get_index, user_id, scope_ids)
        if index is None:
            return []

        lexical = [
            position for position, _ in index.bm25.top_n(question, self._pool_size)
        ]
        dense = await self._dense_ranking(index, question)
        fused = reciprocal_rank_fusion([lexical, dense], k=RRF_K)
        candidates = fused[: self._rerank_candidates]
        if not candidates:
            return []

        # Normalize RRF scores so a passage ranked first by both lists gets 1.0.
        max_fused = 2.0 / (RRF_K + 1)
        ordered: list[tuple[int, float]] = [
            (position, min(score / max_fused, 1.0)) for position, score in candidates
        ]

        if self._enable_rerank and len(candidates) > 1:
            reranked = await self._reranker.rerank(
                question,
                [index.chunks[position].text for position, _ in candidates],
            )
            if reranked is not None:
                ordered = [
                    (
                        candidates[candidate][0],
                        score / 10.0 if score is not None else 0.0,
                    )
                    for candidate, score in reranked
                ]

        return [
            RetrievedChunk(
                document_id=index.chunks[position].document_id,
                filename=index.chunks[position].filename,
                page=index.chunks[position].page,
                text=index.chunks[position].text,
                score=round(score, 4),
            )
            for position, score in ordered[: self._top_k]
        ]

    async def _dense_ranking(self, index: _ScopeIndex, question: str) -> list[int]:
        if index.vectors is None:
            return []

        try:
            query = await asyncio.to_thread(
                self._embedding_service.embed,
                question,
                RETRIEVAL_QUERY,
            )
            return [
                position
                for position, _ in index.vectors.search_with_scores(
                    query,
                    self._pool_size,
                )
            ]
        except Exception:
            # Lexical results are still useful when embeddings are unavailable.
            logger.warning("Dense retrieval failed; using BM25 only.", exc_info=True)
            return []

    def _get_index(
        self,
        user_id: int,
        scope_ids: tuple[int, ...] | None,
    ) -> _ScopeIndex | None:
        max_chunk_id, chunk_count = self._document_service.chunk_signature(
            user_id,
            scope_ids,
        )
        if chunk_count == 0:
            return None

        key: CacheKey = (user_id, scope_ids, max_chunk_id, chunk_count)
        with self._cache_lock:
            cached = self._cache.get(key)
            if cached is not None:
                self._cache.move_to_end(key)
                return cached

        chunks = self._document_service.load_chunks(user_id, scope_ids)
        if not chunks:
            return None

        index = _ScopeIndex(
            chunks=chunks,
            bm25=BM25Index([chunk.text for chunk in chunks]),
            vectors=self._build_vectors(chunks),
        )
        with self._cache_lock:
            self._cache[key] = index
            while len(self._cache) > self._cache_size:
                self._cache.popitem(last=False)

        return index

    @staticmethod
    def _build_vectors(chunks: list[StoredChunk]) -> VectorStore | None:
        vectors = [decode_embedding(chunk.embedding) for chunk in chunks]
        dimension = len(vectors[0])
        if dimension == 0 or any(len(vector) != dimension for vector in vectors):
            logger.warning("Inconsistent embedding dimensions; dense search off.")
            return None

        store = VectorStore()
        store.build(np.vstack(vectors), [chunk.text for chunk in chunks])
        return store
