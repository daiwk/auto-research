"""OneModel retrieval reward and field-isolated GRPO on supplied traces."""

from __future__ import annotations

from collections.abc import Collection, Hashable, Mapping, Sequence
import math
from numbers import Integral

import numpy as np
from numpy.typing import ArrayLike, NDArray


REQUIRES_GPU_VALIDATION = False
RETRIEVAL_BUDGET = 5


def retrieval_reward(
    consumption_counts: Mapping[Hashable, int],
    baseline_tracks: Collection[Hashable],
    core_pairs: Collection[tuple[str, str]],
    path_pairs: Sequence[Collection[tuple[str, str]]],
    retrieved: Sequence[Collection[Hashable]],
    *,
    schema_valid: bool,
    core_matches_sft: bool,
) -> float | None:
    """Eqs. (5)–(7) and (10), using §4.1 fixed coefficients.

    Pairs and the core-match flag come from the caller's canonicalized fields.
    Retrieval results correspond to the first min(k, 5) paths, including empty
    sets. All paths are considered by the copy penalty. None denotes a rollout
    outside the paper's normalization subset.
    """
    if not all(isinstance(flag, (bool, np.bool_)) for flag in (schema_valid, core_matches_sft)):
        raise ValueError("schema validity and SFT-core agreement must be boolean")
    if not schema_valid:
        return None
    if len(retrieved) != min(len(path_pairs), RETRIEVAL_BUDGET):
        raise ValueError("provide one result set per executed path, in path order")
    union = set().union(*retrieved)
    if not union:
        return None
    if any(not isinstance(c, Integral) or isinstance(c, bool) or c <= 0 for c in consumption_counts.values()):
        raise ValueError("observed consumption counts must be positive integers")

    observed = union.intersection(consumption_counts)
    maximum = int(max(consumption_counts.values(), default=1))
    hits = math.fsum(int(consumption_counts[item]) / maximum for item in observed)
    overlap = len(union.intersection(baseline_tracks)) / len(union)
    noise = 1 - len(observed) / len(union)
    active_paths = sum(bool(result) for result in retrieved)
    excess_paths = max(0, len(path_pairs) - RETRIEVAL_BUDGET)
    core = set(core_pairs)
    copy_penalty = 0.0
    for path in path_pairs:
        expansion = set(path)
        if core and expansion:
            jaccard = len(core & expansion) / len(core | expansion)
            copy_penalty += max(0.0, (jaccard - .8) / (1 - .8))
    guard = 0.0 if core_matches_sft else 0.5
    return hits - 0.1 * overlap - noise - .03 * active_paths - .2 * excess_paths - copy_penalty - guard


def valid_group_advantages(
    rewards: Sequence[float | None], *, epsilon: float = 1e-8,
) -> NDArray[np.float64]:
    """Eq. (8) sample standard deviation over valid rewards, with singleton rule."""
    if not math.isfinite(epsilon) or epsilon <= 0:
        raise ValueError("epsilon must be finite and positive")
    indices = [i for i, value in enumerate(rewards) if value is not None]
    values = np.array([rewards[i] for i in indices], dtype=np.float64)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("non-missing rewards must be finite scalars")
    advantage = np.zeros(len(rewards))
    if len(values) == 1:
        advantage[indices] = values / (1 + epsilon)
    elif len(values) > 1:
        scale = float(np.max(np.abs(values)))
        if scale:
            normalized = values / scale
            centered = normalized - normalized.mean()
            spread = float(normalized.std(ddof=1))
            if spread:
                advantage[indices] = centered / (spread + epsilon / scale)
    return advantage


def expansion_objective(
    ratios: ArrayLike, advantages: ArrayLike, kl: ArrayLike, mask: ArrayLike,
    *, clip: float = 0.2, kl_weight: float = 0.015,
) -> float:
    """Eq. (9) for one rollout group, normalized by all active expansion tokens.

    The caller supplies policy ratios, token KL and the expansion mask. Only
    active entries are read. An all-inactive group is represented as a no-op.
    """
    policy = np.asarray(ratios, dtype=np.float64)
    divergences = np.asarray(kl, dtype=np.float64)
    active = np.asarray(mask)
    credit = np.asarray(advantages, dtype=np.float64)
    if (policy.ndim != 2 or divergences.shape != policy.shape or active.shape != policy.shape
        or active.dtype != np.bool_ or credit.shape != (len(policy),) or not np.isfinite(credit).all()):
        raise ValueError("provide aligned token matrices, a boolean mask and one finite advantage per row")
    if not math.isfinite(clip) or not 0 <= clip < 1 or not math.isfinite(kl_weight) or kl_weight < 0:
        raise ValueError("invalid clipping or KL coefficient")
    if not active.any():
        return 0.0
    rho, penalty = policy[active], divergences[active]
    if not all(np.isfinite(x).all() and (x >= 0).all() for x in (rho, penalty)):
        raise ValueError("active policy ratios and KL must be finite and nonnegative")

    advantage = credit[np.nonzero(active)[0]]
    effective = np.where(advantage >= 0, np.minimum(rho, 1 + clip), np.maximum(rho, 1 - clip))
    with np.errstate(over="ignore", invalid="ignore"):
        count = len(rho)
        objective = float(np.sum((advantage / count) * effective - (penalty / count) * kl_weight))
    if not math.isfinite(objective):
        raise ValueError("active token objective is outside the float64 range")
    return objective


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("OneModel reward and objective are CPU-only")
    rng = np.random.default_rng(seed)
    anchor = {("mood", "calm")}
    given = dict(consumption_counts={"a": 10, "b": 5}, baseline_tracks={"c"}, core_pairs=anchor,
                 path_pairs=[set(), set(), set(), set(), set(), anchor],
                 retrieved=[{"a", "c"}, {"a"}, set(), set(), set()], schema_valid=True)
    stable = retrieval_reward(**given, core_matches_sft=True)
    drifted = retrieval_reward(**given, core_matches_sft=False)
    adv = valid_group_advantages([stable, drifted, None])
    control = valid_group_advantages([drifted])
    mask = [[True, False], [True, True], [False, False]]
    x = rng.uniform(.4, 1.5)
    ratios = [[x, np.nan], [2, .4], [np.nan, np.nan]]
    kl = [[.2, np.nan], [.2, .2], [np.nan, np.nan]]
    obj = expansion_objective(ratios, adv, kl, mask)
    ref = (min(x, 1.2) * adv[0] + (2 + .8) * adv[1]) / 3 - .015 * .2
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "deduplication_and_beyond_budget_copy_penalty": math.isclose(stable, -.81, abs_tol=1e-12),
            "guard_and_valid_only_normalization": bool(math.isclose(stable - drifted, .5)
                                                         and adv[0] > 0 and adv[2] == 0),
            "singleton_preserves_scaled_reward": math.isclose(control[0], drifted / (1 + 1e-8)),
            "only_expansion_tokens_contribute_to_clip_and_kl": math.isclose(obj, ref, abs_tol=1e-12),
        },
        "metrics": {"stable_reward": stable, "core_drift_reward": drifted,
                    "expansion_objective": obj, "active_tokens": 3},
    }
