"""OSCP ordered training labels and auxiliary token loss (2612.13675v1)."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Hashable, Sequence
from dataclasses import dataclass
import json

import numpy as np

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class StateChange:
    """One already-extracted ALFWorld/WebShop-style state transition."""

    add: tuple[tuple[str, ...], ...] = ()
    remove: tuple[tuple[str, ...], ...] = ()


def serialize_ordered_target(
    transitions: Sequence[StateChange], *, start_step: int, successful: bool
) -> str | None:
    """Serialize Eq. (7) from precomputed deltas; exclude unsuccessful trajectories.

    Position start_step is a pre-action position in a complete transition log.
    The output is a training label, never an observation or policy input. The
    environment adapter remains responsible for projecting and checking facts.
    """
    if type(successful) is not bool:
        raise ValueError("successful must be a boolean environment judgment")
    if not successful:
        return None
    if type(start_step) is not int or not 0 <= start_step < len(transitions):
        raise ValueError("start_step must be a nonterminal transition index")
    return json.dumps(
        [
            {"add": change.add, "remove": change.remove}
            for change in transitions[start_step:]
            if change.add or change.remove
        ],
        ensure_ascii=False,
        separators=(",", ":"),
        allow_nan=False,
    )


def candidate_weights(
    group_ids: Sequence[Hashable], trajectory_ids: Sequence[Hashable]
) -> np.ndarray:
    """Compute Eq. (9) over the full, token-budget-eligible candidate pool.

    Each pair identifies the parent trajectory of one candidate; multiple
    starting points from the same trajectory still count as one trajectory.
    """
    if len(group_ids) != len(trajectory_ids):
        raise ValueError("group and trajectory IDs must align for every candidate sample")
    if not len(group_ids):
        return np.empty(0)
    trajectories: dict[Hashable, set[Hashable]] = defaultdict(set)
    for group, trajectory in zip(group_ids, trajectory_ids):
        trajectories[group].add(trajectory)
    inverse = np.array([1.0 / len(trajectories[group]) for group in group_ids])
    return inverse / inverse.mean()


def auxiliary_batch_loss(target_log_probs, target_mask, sample_weights) -> float:
    """Compute the per-auxiliary-batch term of Eq. (10).

    Weights are indexed from the eligible pool without renormalizing on the
    sampled batch. The boolean mask covers only state-change target tokens and
    EOS. The denominator is the unweighted count of these tokens.
    """
    log_probs = np.asarray(target_log_probs, dtype=np.float64)
    mask = np.asarray(target_mask)
    weights = np.asarray(sample_weights, dtype=np.float64)
    if log_probs.ndim != 2 or mask.shape != log_probs.shape or mask.dtype != np.bool_:
        raise ValueError("log probabilities and boolean target mask must be aligned matrices")
    if weights.shape != (len(log_probs),) or not np.isfinite(weights).all() or (weights <= 0).any():
        raise ValueError("finite positive weights required for each batch row")
    if len(log_probs) == 0:
        return 0.0
    if not mask.any(axis=1).all():
        raise ValueError("each nonempty auxiliary sample must supervise at least EOS")
    rows, columns = np.nonzero(mask)
    log_probs_valid = log_probs[rows, columns]
    if not np.isfinite(log_probs_valid).all() or (log_probs_valid > 0).any():
        raise ValueError("supervised log probabilities must be finite and nonpositive")
    with np.errstate(over="ignore"):
        loss = float(np.sum((-log_probs_valid / len(rows)) * weights[rows]))
    if not np.isfinite(loss):
        raise ValueError("weighted auxiliary loss is not representable as float64")
    return loss


def diagnostic(seed=42, device="cpu"):
    """Contrast time-order preservation and loss weighting with small controls."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only required")
    score = float(np.random.default_rng(seed).uniform(0.25, 1.0))
    fact = ("opened", "cabinet")
    transitions = (StateChange(add=(fact,)), StateChange(), StateChange(remove=(fact,)))
    target = serialize_ordered_target(transitions, start_step=0, successful=True)
    suffix = serialize_ordered_target(transitions, start_step=1, successful=True)
    failed = serialize_ordered_target(transitions, start_step=0, successful=False)
    weights = candidate_weights(("easy", "easy", "easy", "hard"), ("x", "x", "y", "z"))
    log_probs = [[np.nan, -score, -score], [np.nan, -2 * score, np.nan]]
    mask = [[False, True, True], [False, True, False]]
    loss = auxiliary_batch_loss(log_probs, mask, weights[[0, 3]])
    return {
        "seed": seed,
        "device": "cpu",
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "checks": {
            "ordered_target_retains_reversed_change": json.loads(target) == [
                {"add": [list(fact)], "remove": []}, {"add": [], "remove": [list(fact)]},
            ],
            "suffix_and_success_gates_match_label_boundary": len(json.loads(suffix)) == 1 and failed is None,
            "group_weight_counts_unique_trajectories": bool(np.allclose(weights, [0.8, 0.8, 0.8, 1.6])),
            "masked_nll_uses_an_unweighted_token_denominator": bool(np.isclose(loss, 1.6 * score)),
        },
        "metrics": {
            "ordered_transition_count": len(json.loads(target)),
            "candidate_rows": len(weights),
            "low_success_group_weight": float(weights[-1]),
            "auxiliary_batch_nll": loss,
            "supervised_tokens": 3,
        },
    }
