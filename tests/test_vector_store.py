import pytest

from services.vector_store import VectorStore, decode_embedding, encode_embedding


def test_vector_store_ranks_by_cosine_similarity() -> None:
    store = VectorStore()
    store.build(
        embeddings=[[1.0, 0.0], [10.0, 9.0], [0.0, 1.0]],
        chunks=["x-axis", "diagonal", "y-axis"],
    )

    # Cosine ignores vector length: the long diagonal vector is closest.
    assert store.search([1.0, 1.0], k=2)[0] == "diagonal"
    results = store.search_with_scores([0.0, 3.0], k=3)
    assert results[0][0] == 2
    assert results[0][1] == pytest.approx(1.0)


def test_vector_store_requires_build_before_search() -> None:
    with pytest.raises(ValueError, match="build"):
        VectorStore().search([0.0, 0.0])


def test_vector_store_rejects_mismatched_embeddings_and_chunks() -> None:
    with pytest.raises(ValueError, match="same length"):
        VectorStore().build([[0.0, 0.0]], ["first", "second"])


def test_embeddings_round_trip_through_bytes() -> None:
    assert decode_embedding(encode_embedding([0.5, -1.0, 2.0])).tolist() == [
        0.5,
        -1.0,
        2.0,
    ]
