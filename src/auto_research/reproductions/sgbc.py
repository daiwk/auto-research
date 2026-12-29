"""Finite-policy objectives and optimistic best responses from arXiv:2612.44833v1.

Inputs are already realized, feasible policy-pair trajectories. This evaluates
the SGBC game, without simulating auctions or training BR-SGBC with PPO.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import fsum

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def trajectory_payoffs(
    allocated: ArrayLike,
    ctr: ArrayLike,
    value: ArrayLike,
    base_price: ArrayLike,
    action: ArrayLike,
    drift: ArrayLike,
    multiplier: ArrayLike,
    *,
    caps: ArrayLike,
    capacity: float,
    penalty: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return leader welfare and negative follower loss (Eqs. 1, 16–18).

    The last two axes are time and advertiser. All leading axes are independent
    trajectories. Here M_t is diagonal with one constraint per advertiser and
    the norm is Euclidean. Caps apply after summing over time. Feasibility
    beyond relative action limits and nonnegative payments is caller supplied.
    """
    arrays = tuple(
        np.asarray(a, dtype=float)
        for a in (allocated, ctr, value, base_price, action, drift, multiplier)
    )
    x, click, v, price, a, raw, scale = arrays
    limits = np.asarray(caps, dtype=float)
    if x.ndim < 2 or not x.size or any(t.shape != x.shape for t in arrays):
        raise ValueError("expected aligned trajectories ending in time and advertiser axes")
    if limits.shape != (x.shape[-1],) or (limits < 0).any():
        raise ValueError("expected a nonnegative welfare cap per advertiser")
    if not all(np.isfinite(t).all() for t in (*arrays, limits)):
        raise ValueError("expected finite trajectories and caps")
    if not np.isin(x, [0, 1]).all() or ((click < 0) | (click > 1)).any():
        raise ValueError("expected binary allocations and valid click probabilities")
    if (v < 0).any() or (price < 0).any() or not 0 <= penalty < np.inf:
        raise ValueError("values, prices and finite penalty must be nonnegative")
    if not 0 <= capacity <= 1 or (np.abs(a) > capacity).any():
        raise ValueError("correction action exceeds relative capacity")

    welfare = np.minimum(limits, (x * click * v).sum(axis=-2)).sum(axis=-1)
    correction = x * price * a
    residual = np.linalg.norm(raw - scale * correction, axis=-1)
    usage = np.linalg.norm(correction, axis=-1)
    return welfare, -(residual + penalty * usage).sum(axis=-1)


@dataclass(frozen=True)
class Equilibrium:
    leader: int
    follower: int
    welfare: float
    follower_payoff: float
    responses: tuple[int, ...]


def _expectation(paths: np.ndarray) -> np.ndarray:
    # Reordering the same paths must preserve a tie. A tolerance could instead
    # admit a genuinely suboptimal response.
    return np.array([[fsum(row) / len(row) for row in group] for group in paths])


def optimistic_equilibrium(welfare: ArrayLike, follower_payoff: ArrayLike) -> Equilibrium:
    """Eqs. 19–21 for finite policy sets, equally weighted paths and exact ties.

    The input axes are bidding policy, correction policy, and trajectory.
    Both expectations precede optimization. Ties remaining after optimistic
    selection retain the first index in the respective policy set.
    """
    w, c = np.asarray(welfare, dtype=float), np.asarray(follower_payoff, dtype=float)
    if w.ndim != 3 or not w.size or w.shape != c.shape:
        raise ValueError("expected paired leader-by-follower-by-trajectory payoff arrays")
    if not np.isfinite(w).all() or not np.isfinite(c).all():
        raise ValueError("expected finite payoffs")

    jb, jc = _expectation(w), _expectation(c)
    best = jc == jc.max(axis=1, keepdims=True)
    responses = np.where(best, jb, -np.inf).argmax(axis=1)
    leader = int(jb[np.arange(len(jb)), responses].argmax())
    follower = int(responses[leader])
    return Equilibrium(
        leader,
        follower,
        float(jb[leader, follower]),
        float(jc[leader, follower]),
        tuple(map(int, responses)),
    )


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Check the finite-game solution on paired synthetic trajectories."""
    if device != "cpu":
        raise ValueError("SGBC diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    shape = (3, 4, 16, 6, 2)
    # Independent campaign opportunities are shared by all policy pairs.
    # Settlement changes the budget for later ticks, never the current win.
    price = np.broadcast_to(rng.uniform(0.5, 2, shape[2:]), shape)
    ctr = np.broadcast_to(rng.uniform(0, 1, shape[2:]), shape)
    values = np.broadcast_to(rng.uniform(0.5, 2, shape[2:]), shape)
    bids = np.array([1, 1.5, 2])[:, None, None, None]
    action = np.broadcast_to(np.array([0.0, 0.05, 0.1, 0.15])[None, :, None, None, None], shape)
    allocated = np.zeros(shape, dtype=bool)
    remaining = np.broadcast_to([2.0, 3.0], shape[:3] + (2,)).copy()
    for t in range(shape[-2]):
        charge = price[..., t, :] * ctr[..., t, :]
        win = (bids >= price[..., t, :]) & (remaining >= charge)
        allocated[..., t, :] = win
        remaining -= win * charge * (1 - action[..., t, :])
    drift = allocated * price * np.array([0.05, 0.1, 0.15])[:, None, None, None, None]
    welfare, payoff = trajectory_payoffs(
        allocated,
        ctr,
        values,
        price,
        action,
        drift,
        np.ones(shape),
        caps=[2, 3],
        capacity=0.15,
        penalty=0.1,
    )
    result = optimistic_equilibrium(welfare, payoff)
    jb, jc = _expectation(welfare), _expectation(payoff)
    eligible = [(i, j) for i, row in enumerate(jc) for j, c in enumerate(row) if c == max(row)]
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "feasible_response": (result.leader, result.follower) in eligible,
            "optimistic_maximum": bool(result.welfare == max(jb[i, j] for i, j in eligible)),
            "bounded_welfare": bool(((welfare >= 0) & (welfare <= 5)).all()),
            "beats_zero_correction": bool(result.follower_payoff > jc[result.leader, 0]),
        },
        "metrics": {
            "leader": result.leader,
            "follower": result.follower,
            "mean_welfare": result.welfare,
            "mean_correction_loss": -result.follower_payoff,
            "zero_correction_loss_same_leader": float(-jc[result.leader, 0]),
        },
    }
