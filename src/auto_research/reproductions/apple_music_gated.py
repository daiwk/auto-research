"""Apple Music's relevance gate and discovery/historical-match scoring, Eqs. 1–3."""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class GateParameters:
    relevance_floor: float
    strong_match: float
    popularity_threshold: float
    epsilon: float
    alpha_discovery: float
    beta_discovery: float
    beta_history: float

    def __post_init__(self):
        values = (self.relevance_floor, self.strong_match, self.popularity_threshold,
                  self.epsilon, self.alpha_discovery, self.beta_discovery, self.beta_history)
        if (not all(math.isfinite(value) for value in values)
            or self.relevance_floor >= self.strong_match or self.popularity_threshold < 0
            or min(self.epsilon, self.alpha_discovery, self.beta_discovery, self.beta_history) < 0):
            raise ValueError("ordered relevance thresholds and finite nonnegative weights required")


def history_embedding(history: ArrayLike, *, cohort_embedding: ArrayLike | None = None) -> np.ndarray:
    """Mean over the caller's capped recent history, else supplied storefront/cohort vector."""
    items = np.asarray(history, dtype=np.float64)
    if items.ndim == 2 and items.shape[0] > 0 and items.shape[1] > 0:
        embedding = items.mean(axis=0)
        if not np.isfinite(items).all():
            raise ValueError("history must be finite")
    elif (items.ndim == 1 and items.size == 0) or (items.ndim == 2 and items.shape[0] == 0):
        if cohort_embedding is None:
            raise ValueError("cold start requires a caller-provided cohort embedding")
        embedding = np.asarray(cohort_embedding, dtype=np.float64)
        if items.ndim == 2 and items.shape[1] != embedding.size:
            raise ValueError("cohort dimension differs from item embedding dimension")
    else:
        raise ValueError("history must be an item-by-feature matrix")
    if embedding.ndim != 1 or not embedding.size or not np.isfinite(embedding).all():
        raise ValueError("finite nonempty user embedding required")
    return embedding


def cosine_taste(user: ArrayLike, candidates: ArrayLike) -> np.ndarray:
    u = np.asarray(user, dtype=np.float64)
    x = np.asarray(candidates, dtype=np.float64)
    if (u.ndim != 1 or not u.size or x.ndim != 2 or not x.shape[0] or x.shape[1] != len(u)
        or not np.isfinite(u).all() or not np.isfinite(x).all()):
        raise ValueError("finite compatible user/item embeddings required")
    # Scale before normalizing to avoid overflow for large finite input vectors.
    u_scale = np.max(np.abs(u))
    x_scale = np.max(np.abs(x), axis=1)
    if u_scale == 0 or np.any(x_scale == 0):
        raise ValueError("cosine requires nonzero embeddings")
    u, x = u/u_scale, x/x_scale[:, None]
    return np.clip((x @ u) / (np.linalg.norm(x, axis=1) * np.linalg.norm(u)), -1., 1.)


def score(
    base: ArrayLike, text_match: ArrayLike, popularity: ArrayLike,
    taste: ArrayLike, play_count: ArrayLike, *, parameters: GateParameters,
) -> dict[str, np.ndarray]:
    """Keep all signals explicit; threshold and coefficient values come from the caller."""
    base, t, rho, c, n = (np.asarray(value, dtype=np.float64)
                          for value in (base, text_match, popularity, taste, play_count))
    if (base.ndim != 1 or not base.size
        or any(v.shape != base.shape or not np.isfinite(v).all() for v in (base, t, rho, c, n))
        or (rho < 0).any() or (n < 0).any() or (np.abs(c) > 1).any()):
        raise ValueError("compatible finite ranker signals, cosine taste and nonnegative counts required")
    p = parameters
    moderate = (t >= p.relevance_floor) & (t < p.strong_match)
    popular = moderate & (rho >= p.popularity_threshold)
    gate = np.zeros_like(base)
    gate[t >= p.strong_match] = 1.
    gate[moderate & ~popular] = p.epsilon
    discovery = np.zeros_like(base)
    with np.errstate(over="ignore", invalid="ignore"):
        gate[popular] = rho[popular]*t[popular]
        if p.alpha_discovery > 0:
            discovery[c > 0] = p.alpha_discovery * np.exp2(p.beta_discovery * c[c > 0])
        history = base * p.beta_history * np.exp(-np.logaddexp(0., p.beta_history - n))
        final = base + gate * (discovery + history)
    if any(not np.isfinite(v).all() for v in (gate, discovery, history, final)):
        raise ValueError("personalization score overflow")
    return {"gate": gate, "discovery": discovery, "history": history, "score": final}


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Apple Music scoring diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    base = rng.uniform(.2, .5, 4)
    p = GateParameters(.2, .8, .5, .1, .4, 2., .6)
    result = score(base, [.1, .4, .4, .8], [.9, .8, .1, .1], [1., .5, 0., -.5], [20, 0, 1, 100], parameters=p)
    cohort = history_embedding([], cohort_embedding=[1., 0.])
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "four_gate_regions": bool(np.allclose(result["gate"], [0., .32, .1, 1.])),
            "intent_floor": bool(result["score"][0] == base[0]),
            "discovery_sign_and_history_saturation": bool(
                np.allclose(result["discovery"], [1.6, .8, 0., 0.])
                and math.isclose(result["history"][-1], base[-1]*p.beta_history)),
            "cohort_provided": bool(np.allclose(cosine_taste(cohort, [[1, 0], [0, 1]]), [1, 0])),
        },
        "metrics": {"mean_gate": float(result["gate"].mean()),
                    "suppressed_score_delta": float(result["score"][0] - base[0])},
    }
