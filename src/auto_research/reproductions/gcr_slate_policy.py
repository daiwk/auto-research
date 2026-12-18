"""GCR's autoregressive policy-layer selection on a closed candidate pool."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def greedy_slate(
    candidates: Sequence[int],
    length: int,
    score_step: Callable[[tuple[int, ...], tuple[int, ...]], ArrayLike],
) -> tuple[int, ...]:
    """Section 3.3: recompute policy-layer scores conditional on selected prefix."""
    remaining = tuple(candidates)
    if (
        not remaining
        or len(set(remaining)) != len(remaining)
        or type(length) is not int
        or not 0 < length <= len(remaining)
    ):
        raise ValueError("distinct candidates and a feasible slate length required")
    prefix: tuple[int, ...] = ()
    for _ in range(length):
        scores = np.asarray(score_step(prefix, remaining), dtype=np.float64)
        if scores.shape != (len(remaining),) or np.isnan(scores).any() or np.isposinf(scores).any():
            raise ValueError(
                "one finite or negative-infinite score per remaining candidate required"
            )
        if np.isneginf(scores).all():
            break
        i = int(np.argmax(scores))
        prefix = (*prefix, remaining[i])
        remaining = remaining[:i] + remaining[i + 1 :]
    return prefix


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("GCR closed-pool diagnostic is CPU-only")
    base = {0: 4.0, 1: 3.0, 2: 2.0, 3: 1.0}

    def score(prefix, remaining):
        return [
            (-np.inf if item == 3 else base[item] - 5.0 * float(bool(prefix) and item == 1))
            for item in remaining
        ]

    slate = greedy_slate([0, 1, 2, 3], 4, score)
    static = greedy_slate([0, 1, 2], 3, lambda prefix, remaining: [base[i] for i in remaining])
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "prefix_reorders": slate == (0, 2, 1) and static == (0, 1, 2),
            "no_repeat": len(set(slate)) == len(slate),
            "hard_constraint": 3 not in slate,
            "infeasible_tail_stops": len(slate) == 3,
        },
        "metrics": {"selected_count": len(slate), "contextual_second": slate[1]},
    }
