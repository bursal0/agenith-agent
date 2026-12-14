from collections import defaultdict
from collections.abc import Hashable, Sequence
from typing import TypeVar

Item = TypeVar("Item", bound=Hashable)


def reciprocal_rank_fusion(
    rankings: Sequence[Sequence[Item]],
    k: int = 60,
) -> list[tuple[Item, float]]:
    """Fuse several ranked lists with Reciprocal Rank Fusion.

    Each item receives sum(1 / (k + rank)) over the lists it appears in
    (rank starts at 1). Ties keep the order of first appearance.
    """
    if k <= 0:
        raise ValueError("k must be greater than zero.")

    scores: dict[Item, float] = defaultdict(float)
    first_seen: dict[Item, int] = {}

    for ranking in rankings:
        for rank, item in enumerate(ranking, start=1):
            scores[item] += 1.0 / (k + rank)
            first_seen.setdefault(item, len(first_seen))

    return sorted(
        scores.items(),
        key=lambda pair: (-pair[1], first_seen[pair[0]]),
    )
