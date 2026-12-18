"""Offline Shibboleth separation/evaluation of supplied observations only."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from itertools import combinations

REQUIRES_GPU_VALIDATION = False


def gate_separation(groups: Sequence[Sequence[str]]) -> float:
    """Section IV expected total-variation distance over distinct configurations."""
    if len(groups) < 2 or any(not group for group in groups):
        raise ValueError("at least two nonempty observed configurations required")
    distributions = [{t: n / len(group) for t, n in Counter(group).items()} for group in groups]
    distances = [
        0.5 * sum(abs(a.get(k, 0.0) - b.get(k, 0.0)) for k in a.keys() | b.keys())
        for a, b in combinations(distributions, 2)
    ]
    return sum(distances) / len(distances)


def top_k_accuracy(expected: Sequence[str], predicted: Sequence[Sequence[str]], *, k: int) -> float:
    """Section VII-B: missing observations are classification failures."""
    if not expected or len(expected) != len(predicted) or type(k) is not int or k <= 0:
        raise ValueError("one external reference label per observed ranking required")
    return sum(
        target in ranking[:k] for target, ranking in zip(expected, predicted, strict=True)
    ) / len(expected)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Shibboleth passive metric diagnostic is CPU-only")
    overlap = gate_separation([["a", "a"], ["a", "b"]])
    labels = ["a", "b", "a"]
    predictions = [["a"], [], ["b", "a"]]
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "identical_zero": gate_separation([["a"], ["a"]]) == 0.0,
            "disjoint_one": gate_separation([["a"], ["b"]]) == 1.0,
            "empirical_tv": overlap == 0.5,
            "missing_is_error": top_k_accuracy(labels, predictions, k=2) == 2 / 3,
            "top_one": top_k_accuracy(labels, predictions, k=1) == 1 / 3,
        },
        "metrics": {"separation": overlap, "top2_accuracy": 2 / 3},
    }
