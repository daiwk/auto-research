"""GRAM-RR §3.4: exact retrieval alignment for supplied intent/item embeddings."""

from __future__ import annotations

from collections.abc import Hashable, Mapping, Sequence
from dataclasses import dataclass
from itertools import chain

import numpy as np

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class RetrievalLoss:
    alignment: float
    rpa: float
    negative_count: int

    @property
    def total(self) -> float:
        return self.alignment + self.rpa


def context_negatives(
    exposed: Sequence[Hashable],
    clicked: Sequence[Hashable],
    other_retained: Sequence[Sequence[Hashable]],
) -> tuple[Hashable, ...]:
    """Union exposed items and other contexts' retained targets, minus all current clicks."""
    positive_items = set(clicked)
    pooled = dict.fromkeys(chain(exposed, chain.from_iterable(other_retained)))
    return tuple(item_id for item_id in pooled if item_id not in positive_items)


def _unit_embeddings(embeddings, label):
    matrix = np.asarray(embeddings, dtype=np.float64)
    if matrix.ndim != 2 or matrix.shape[1] == 0 or not np.isfinite(matrix).all():
        raise ValueError(f"{label} require a matrix of finite nonempty vectors")
    magnitude = np.max(np.abs(matrix), axis=1, keepdims=True)
    if (magnitude == 0).any():
        raise ValueError(f"{label} must have nonzero norms")
    scaled = matrix / magnitude
    return scaled / np.linalg.norm(scaled, axis=1, keepdims=True)


def context_retrieval_loss(
    *,
    exposed: Sequence[Hashable],
    clicked: Sequence[Hashable],
    retained_branch: Mapping[Hashable, Hashable],
    other_retained: Sequence[Sequence[Hashable]],
    branch_embeddings: Mapping,
    item_embeddings: Mapping,
    temperature: float,
) -> RetrievalLoss:
    """Compute Eq. (5) before ranking, with independent retained targets.

    The caller supplies retained targets and their supervised category branch
    per §3.3, plus other contexts' retained targets. For a clicked context the
    paper's RPA mean requires at least one negative pair.
    """
    if not np.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and positive")
    positives = tuple(retained_branch)
    clicked_items = set(clicked)
    if not clicked_items.issubset(exposed) or not clicked_items.issuperset(positives):
        raise ValueError("retained targets must be current clicks and all current clicks exposed")
    negatives = context_negatives(exposed, clicked, other_retained)
    if not clicked_items:
        return RetrievalLoss(0.0, 0.0, len(negatives))
    if not positives or not negatives:
        raise ValueError("a clicked context requires retained targets and negative pairs")
    try:
        branches = _unit_embeddings([branch_embeddings[retained_branch[item]] for item in positives], "branches")
        targets = _unit_embeddings([item_embeddings[item] for item in positives], "targets")
        negative_items = _unit_embeddings([item_embeddings[item] for item in negatives], "negative items")
    except KeyError as error:
        raise ValueError(f"missing embedding for {error.args[0]!r}") from error
    if not branches.shape[1] == targets.shape[1] == negative_items.shape[1]:
        raise ValueError("branch and item embedding widths must agree")

    target_scores = np.sum(branches * targets, axis=1)
    gaps = branches @ negative_items.T - target_scores[:, None]
    with np.errstate(over="ignore"):
        # Each target competes only with the same negatives, never another target.
        # The leading zero is the positive's own term after subtracting its logit.
        logits = np.column_stack((np.zeros(len(positives)), gaps / temperature))
        alignment_rows = np.logaddexp.reduce(logits, axis=1)
        alignment = float(np.sum(alignment_rows / len(positives)))
        rpa = float(np.mean(np.logaddexp(0.0, gaps)))
    result = RetrievalLoss(alignment, rpa, len(negatives))
    if not np.isfinite(result.total):
        raise ValueError("loss is outside the float64 range at this temperature")
    return result


def diagnostic(seed=42, device="cpu"):
    """Check the exact branch alignment and RPA terms with small synthetic vectors."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only required")
    scale = np.random.default_rng(seed).uniform(0.2, 2.0)
    items = {
        "shoe": [scale, 0.0], "jacket": [0.0, scale], "excluded-click": [1.0, 1.0],
        "exposed": [-1.0, 0.0], "in-batch": [0.0, -1.0],
    }
    parameters = dict(
        exposed=("shoe", "jacket", "excluded-click", "exposed"),
        clicked=("shoe", "jacket", "excluded-click"),
        retained_branch={"shoe": "footwear", "jacket": "clothes"},
        other_retained=(("excluded-click", "in-batch"), ("in-batch", "exposed")),
        branch_embeddings={"footwear": [1.0, 0.0], "clothes": [0.0, 1.0]},
        item_embeddings=items,
    )
    loss = context_retrieval_loss(**parameters, temperature=0.5)
    warmer = context_retrieval_loss(**parameters, temperature=1.0)
    expected_alignment = np.log1p(np.exp(-4.0) + np.exp(-2.0))
    expected_rpa = (np.log1p(np.exp(-2.0)) + np.log1p(np.exp(-1.0))) / 2
    without_clicks = context_retrieval_loss(**(parameters | {"clicked": (), "retained_branch": {}}), temperature=0.5)
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "checks": {
            "all_current_clicks_excluded_and_negative_union_distinct": loss.negative_count == 2,
            "per_target_contrastive_alignment_matches_analytic": bool(np.isclose(loss.alignment, expected_alignment)),
            "untempered_rpa_matches_analytic": bool(np.isclose(loss.rpa, expected_rpa) and loss.rpa == warmer.rpa),
            "impression_only_has_zero_retrieval_loss": without_clicks.total == 0.0,
        },
        "metrics": {
            "alignment_loss": loss.alignment, "rpa_loss": loss.rpa, "retrieval_loss": loss.total,
            "distinct_negative_items": loss.negative_count, "impression_only_retrieval_loss": without_clicks.total,
        },
    }
