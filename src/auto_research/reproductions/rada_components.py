"""RADA's CPU shadow-price arithmetic and post-batch dual recursion, Eq7–20.

Supplied pCTCVR/cost streams only; no response model, production traffic,
future-arrival forecast, causal replay, LP solver or CUDA implementation.
"""
from __future__ import annotations

from dataclasses import dataclass
from numbers import Integral
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name, *, allow_empty=False):
    if str(getattr(value, "device", "cpu")) != "cpu":
        raise ValueError("CPU arrays only")
    raw = np.asarray(value)
    if raw.dtype.kind not in "fiu" or (not raw.size and not allow_empty):
        raise ValueError(name)
    out = raw.astype(np.float64)
    if not np.isfinite(out).all():
        raise ValueError(name)
    return out


def discount_guardrails(contributions, buckets, references, chi):
    """Eq7–9; omit a pair if either frozen per-batch reference is zero."""
    r, a = _array(contributions, "pCTCVR"), _array(references, "references")
    z = np.asarray(buckets)
    if (r.ndim != 1 or a.ndim != 1 or a.size < 2 or z.shape != r.shape or z.dtype.kind not in "iu"
            or np.any(r < 0) or np.any(a < 0) or np.any(z < 1) or np.any(z > a.size)):
        raise ValueError("contribution/bucket/reference protocol")
    slopes = _array(chi, "chi")
    if slopes.ndim == 0:
        slopes = np.full(a.size - 1, float(slopes))
    if slopes.shape != (a.size - 1,) or np.any(slopes <= 0) or np.any(slopes > 1):
        raise ValueError("adjacent slopes in(0,1]")
    pairs = np.flatnonzero((a[:-1] > 0) & (a[1:] > 0))
    beta = slopes[pairs] * a[pairs] / a[pairs + 1]
    c = (1 - slopes[pairs]) * a[pairs]
    h = r[:, None] * ((z[:, None] == pairs[None, :] + 1)
                     - beta[None, :] * (z[:, None] == pairs[None, :] + 2))
    if not np.isfinite(h).all() or not np.isfinite(beta).all():
        raise ValueError("guardrail arithmetic overflow")
    return {"pairs": pairs + 1, "beta": beta, "per_batch_bounds": c, "coefficients": h}


def shadow_scores(contributions, costs, coefficients, multipliers):
    """Eq14; returns scores, not a guessed tie-breaking TopK service."""
    r, c, mu = [_array(v, n) for v, n in zip(
        (contributions, costs, multipliers), ("pCTCVR", "cost", "dual"), strict=True)]
    h = _array(coefficients, "guardrails", allow_empty=True)
    if (r.ndim != 1 or c.shape != r.shape or h.ndim != 2 or h.shape[0] != r.size
            or mu.shape != (1 + h.shape[1],) or np.any(r < 0) or np.any(c < 0) or np.any(mu < 0)):
        raise ValueError("score protocol")
    scores = mu[0] * r - c - h @ mu[1:]
    if not np.isfinite(scores).all():
        raise ValueError("score overflow")
    return scores


@dataclass(frozen=True)
class DualState:
    multipliers: np.ndarray
    first_moment: np.ndarray
    second_moment: np.ndarray
    max_second_moment: np.ndarray
    raw_fulfillment_debt: float = 0.
    completed_batches: int = 0


def initial_state(coordinates):
    if isinstance(coordinates, bool) or not isinstance(coordinates, Integral) or coordinates < 1:
        raise ValueError("positive coordinate count")
    return DualState(*(np.zeros(coordinates) for _ in range(4)))


def update_duals(state, residuals, *, horizon, target, residual_weight, correction_clip,
                 learning_rates, beta1, beta2, caps, epsilon=1e-8):
    """Eq16–20 AFTER the current batch, deploying only in the NEXT batch.

    w_t, rates, betas and caps are explicit caller inputs, not fitted on test.
    Debt sums RAW primary residuals, excluding the current residual until after
    rho_t is computed. Max-moment memory precedes source bias correction.
    This implements production recursion, not a theorem for nonstationary data.
    """
    if not isinstance(state, DualState):
        raise ValueError("DualState required")
    if isinstance(horizon, bool) or not isinstance(horizon, Integral) or horizon < 1:
        raise ValueError("finite positive horizon")
    completed = state.completed_batches
    if isinstance(completed, bool) or not isinstance(completed, Integral) or not 0 <= completed < horizon:
        raise ValueError("completed cycle or invalid step")
    g = _array(residuals, "residuals")
    if g.ndim != 1:
        raise ValueError("one residual per dual coordinate")
    mu, m, v, vmax = [_array(x, "state") for x in (state.multipliers, state.first_moment, state.second_moment, state.max_second_moment)]
    rates, b1, b2, limits = [_array(x, "coordinate hyperparameters") for x in (learning_rates, beta1, beta2, caps)]
    if any(x.shape != g.shape for x in (mu, m, v, vmax, rates, b1, b2, limits)):
        raise ValueError("independent state/hyperparameter for every coordinate")
    if (np.any(mu < 0) or np.any(limits < mu) or np.any(rates < 0) or np.any(limits <= 0)
            or np.any(v < 0) or np.any(vmax < v) or np.any(b1 < 0) or np.any(b1 >= 1)
            or np.any(b2 < 0) or np.any(b2 >= 1)):
        raise ValueError("invalid bounded AMSGrad state")
    scalars = _array([target, residual_weight, correction_clip, epsilon, state.raw_fulfillment_debt], "scalars")
    q, weight, gamma, eps, debt = scalars
    if q < 0 or gamma < 0 or eps <= 0:
        raise ValueError("nonnegative target/clip and positive epsilon")
    t = int(completed) + 1
    bound = float(gamma * q)
    if not np.isfinite(bound):
        raise ValueError("correction bound overflow")
    rho = float(weight * np.clip(debt / max(1, horizon - t), -bound, bound))
    corrected = g.copy()
    corrected[0] += rho
    with np.errstate(over="ignore", invalid="ignore"):
        next_m = b1 * m + (1 - b1) * corrected
        next_v = b2 * v + (1 - b2) * corrected**2
        next_vmax = np.maximum(vmax, next_v)
        estimate_m = next_m / (1 - b1**t)
        estimate_v = next_vmax / (1 - b2**t)
        next_mu = np.clip(mu + rates * estimate_m / (np.sqrt(estimate_v) + eps), 0, limits)
        next_debt = float(debt + g[0])
    if not all(np.isfinite(x).all() for x in (next_m, next_v, next_vmax, next_mu, next_debt, rho)):
        raise ValueError("dual update overflow")
    return DualState(next_mu, next_m, next_v, next_vmax, next_debt, t), {"rho": rho, "corrected_residuals": corrected}


def diagnostic(seed=42, device="cpu"):
    if device != "cpu":
        raise ValueError("CPU dual arithmetic only, no CUDA/service")
    if isinstance(seed, bool) or not isinstance(seed, Integral) or seed < 0:
        raise ValueError("seed")
    rng = np.random.default_rng(seed)
    g = np.array([rng.uniform(.5, 1.), -.3])
    kw = dict(horizon=3, target=1., residual_weight=.5, correction_clip=.5,
              learning_rates=[.1, .02], beta1=[.9, .8], beta2=[.99, .9], caps=[2., 2.])
    initial = initial_state(2)
    first, a = update_duals(initial, g, **kw)
    second, b = update_duals(first, [0., -.3], **kw)
    guard = discount_guardrails([.2, .4, .3], [1, 2, 3], [1., 0., 2.], .95)
    active = discount_guardrails([.2, .4], [1, 2], [2., 4.], .95)
    s = shadow_scores([.2, .4], [.01, .02], active["coefficients"], [.3, .1])
    return {"seed": int(seed), "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "formal_comparison": False, "promotion_eligible": False, "evolve_integrated": False,
            "checks": {"no_current_batch_debt_in_first_correction": a["rho"] == 0.,
                       "raw_debt_not_corrected_debt": second.raw_fulfillment_debt == first.raw_fulfillment_debt,
                       "only_primary_coordinate_corrected": bool(b["corrected_residuals"][1] == -.3),
                       "zero_reference_pairs_omitted": len(guard["pairs"]) == 0,
                       "score_identity": bool(np.allclose(s, np.array([.05, .10]) - .1 * active["coefficients"].ravel())),
                       "input_state_unchanged": bool(np.all(initial.multipliers == 0))},
            "metrics": {"fixture_second_correction": b["rho"], "fixture_primary_dual": float(second.multipliers[0]),
                        "fixture_raw_debt": second.raw_fulfillment_debt}}
