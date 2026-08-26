import pytest

from services.vector_store import VectorStore


def test_vector_store_returns_nearest_chunks() -> None:
    store = VectorStore()
    store.build(
        embeddings=[[0.0, 0.0], [4.0, 4.0], [1.0, 1.0]],
        chunks=["origin", "far", "near"],
    )

    assert store.search([0.9, 1.1], k=2) == ["near", "origin"]


def test_vector_store_requires_build_before_search() -> None:
    with pytest.raises(ValueError, match="build"):
        VectorStore().search([0.0, 0.0])


def test_vector_store_rejects_mismatched_embeddings_and_chunks() -> None:
    with pytest.raises(ValueError, match="same length"):
        VectorStore().build([[0.0, 0.0]], ["first", "second"])
