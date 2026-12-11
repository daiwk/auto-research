"""Offline passive-adaptation statistics from 2612.16519v1, §3.1 and Appendices B/D."""

from __future__ import annotations

from itertools import product

import numpy as np
from numpy.typing import ArrayLike, NDArray

REQUIRES_GPU_VALIDATION = False

_RPS_PAYOFF = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])


def exogenous_rps_profiles() -> NDArray[np.float64]:
    """Enumerate the uniformly weighted grid profiles in paper Appendix B."""
    grid = np.array([p for p in product(range(1, 9), repeat=3) if sum(p) == 10])
    # Filter in integer tenths so exact 0.2 margins stay in the prior.
    payoffs = np.sort(grid @ _RPS_PAYOFF.T, axis=1)
    return grid[payoffs[:, -1] - payoffs[:, -2] >= 2] / 10


def exogenous_rps_bayes_scores(counts: ArrayLike) -> NDArray[np.float64]:
    """Return expected payoffs from current-segment opponent counts in R/P/S order.

    With full feedback, maximizing these scores is the oracle's one-step
    Bayes decision. The caller supplies observations available at decision
    time and handles the paper's delayed change cue outside this component.
    """
    counts = np.asarray(counts)
    if counts.shape != (3,) or counts.dtype.kind not in "iu" or np.any(counts < 0):
        raise ValueError("expected three nonnegative integer R/P/S counts")
    profiles = exogenous_rps_profiles()
    log_likelihoods = np.log(profiles) @ counts.astype(np.float64)
    weights = np.exp(log_likelihoods - log_likelihoods.max())
    posterior = weights / weights.sum()
    return _RPS_PAYOFF @ (posterior @ profiles)


def counterfactual_regret(
    expected_payoffs: ArrayLike,
    self_actions: ArrayLike,
    oracle_actions: ArrayLike,
    fresh_actions: ArrayLike,
    bayes_actions: ArrayLike,
) -> dict[str, float]:
    """Compute Eq. (3) of the paper on matched offline passive traces.

    Each row contains expected payoffs for one common game round. The four
    input histories are S/O/F/B* action indices, with B* a comparison policy
    distinct from the per-round clairvoyant maximum used in pseudo-regret.
    """
    means = np.asarray(expected_payoffs, dtype=np.float64)
    if (means.ndim != 2 or not means.shape[0] or means.shape[1] < 2
            or not np.isfinite(means).all() or np.any(np.abs(means) > 1)):
        raise ValueError("expected bounded finite round-by-action payoffs in [-1, 1]")
    rounds = np.arange(len(means))
    best = means.max(axis=1)
    regrets = []
    for actions in (self_actions, oracle_actions, fresh_actions, bayes_actions):
        indices = np.asarray(actions)
        if (indices.shape != rounds.shape or indices.dtype.kind not in "iu"
                or np.any(indices < 0) or np.any(indices >= means.shape[1])):
            raise ValueError("each trace needs one valid integer action per matched round")
        regrets.append(float((best - means[rounds, indices]).sum()))
    self_regret, oracle_regret, fresh_regret, bayes_regret = regrets
    return {
        "self_regret": self_regret,
        "oracle_regret": oracle_regret,
        "fresh_regret": fresh_regret,
        "bayes_regret": bayes_regret,
        "detection_and_reaction": self_regret - oracle_regret,
        "negative_transfer": oracle_regret - fresh_regret,
        "within_segment": fresh_regret - bayes_regret,
        "total_gap": self_regret - bayes_regret,
    }


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    """Run exact-profile and signed telescoping controls on tiny synthetic inputs."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    order = np.random.default_rng(seed).permutation(3)
    trace = counterfactual_regret(
        np.array([[.5, 0, -.5], [0, .5, -.5], [-.5, 0, .5]])[order],
        np.array([1, 0, 1])[order], np.array([0, 0, 1])[order],
        np.array([0, 2, 1])[order], np.array([0, 0, 2])[order],
    )
    components = trace["detection_and_reaction"] + trace["negative_transfer"] + trace["within_segment"]
    exogenous_scores = exogenous_rps_bayes_scores([20, 0, 0])
    checks = {
        "fixed_prior_has_27_profiles": len(exogenous_rps_profiles()) == 27,
        "unobserved_prior_is_symmetric": bool(np.allclose(exogenous_rps_bayes_scores([0, 0, 0]), 0)),
        "rock_observations_favor_paper": int(np.argmax(exogenous_scores)) == 1,
        "signed_components_sum_to_total": components == trace["total_gap"] and trace["negative_transfer"] < 0,
    }
    return {
        "seed": seed, "device": device, "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
        "status": "passed" if all(checks.values()) else "failed", "checks": checks,
        "metrics": {"telescoping_error": abs(components - trace["total_gap"]),
                    "synthetic_stale_context_component": trace["negative_transfer"],
                    "expected_paper_payoff_after_20_rock_observations": float(exogenous_scores[1])},
    }
