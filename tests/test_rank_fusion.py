import pytest

from services.rank_fusion import reciprocal_rank_fusion


def test_rrf_prefers_items_ranked_high_in_both_lists() -> None:
    fused = reciprocal_rank_fusion([["a", "b", "c"], ["b", "c", "d"]], k=60)

    assert [item for item, _ in fused] == ["b", "c", "a", "d"]
    assert fused[0][1] == pytest.approx(1 / 62 + 1 / 61)


def test_rrf_handles_one_empty_ranking() -> None:
    fused = reciprocal_rank_fusion([[3, 1, 2], []])

    assert [item for item, _ in fused] == [3, 1, 2]


def test_rrf_ties_keep_first_seen_order() -> None:
    fused = reciprocal_rank_fusion([["x"], ["y"]])

    assert [item for item, _ in fused] == ["x", "y"]


def test_rrf_rejects_invalid_k() -> None:
    with pytest.raises(ValueError):
        reciprocal_rank_fusion([["a"]], k=0)
