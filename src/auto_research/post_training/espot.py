"""ESPOT (arXiv:2612.44975v1), Eq. 3.4 and Appendix B.2.

One prompt per call. Inputs are already sampled, parsed responses and their
unit text embeddings. Invalid generations use a None rating. Rating counts
may include human records with missing text. No model is loaded here.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Mapping, Sequence

import numpy as np

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class EnergyGroup:
    rating: np.ndarray
    text: np.ndarray
    text_defined: np.ndarray
    reward: np.ndarray
    advantage: np.ndarray


def _standardize(x: np.ndarray, mask: np.ndarray) -> np.ndarray:
    out = np.zeros_like(x)
    if mask.any():
        values = x[mask]
        if np.ptp(values) > 8 * np.finfo(values.dtype).eps:
            out[mask] = (values - values.mean()) / values.std()
    return out


def _vectors(values: np.ndarray, width: int) -> np.ndarray:
    x = np.asarray(values, dtype=np.float64)
    if (
        x.ndim != 2
        or x.shape[1] != width
        or not width
        or not len(x)
        or not np.allclose(np.linalg.norm(x, axis=1), 1, rtol=1e-5)
    ):
        raise ValueError("expected a nonempty matrix of unit vectors")
    return x


def energy_advantages(
    ratings: Sequence[str | None],
    embeddings: np.ndarray,
    human_counts: Mapping[str, int],
    human_text: Mapping[str, np.ndarray],
) -> EnergyGroup:
    """Return raw components, combined rewards and group-normalized advantages.

    The denominator G-1 includes invalid samples, but only valid samples
    participate in rating counts and component standardization. Use population
    standard deviations, with zero contribution from a constant component.
    """
    g = len(ratings)
    if (
        g < 2
        or not human_counts
        or any(type(n) is not int or n <= 0 for n in human_counts.values())
    ):
        raise ValueError("need a group and positive human counts")
    x = np.asarray(embeddings, dtype=np.float64)
    valid = np.array([r is not None for r in ratings])
    if x.ndim != 2 or len(x) != g or not x.shape[1]:
        raise ValueError("one embedding row per generation required")
    if valid.any():
        _vectors(x[valid], x.shape[1])
    references = {r: _vectors(h, x.shape[1]) for r, h in human_text.items()}
    if any(len(h) > human_counts.get(r, 0) for r, h in references.items()):
        raise ValueError("more human texts than ratings")
    rating, text = np.zeros(g), np.zeros(g)
    defined = np.zeros(g, dtype=bool)
    total = sum(human_counts.values())
    for r, n in Counter(r for r in ratings if r is not None).items():
        ix = np.array([label == r for label in ratings])
        # Subtract counts before division. Rounding equal rational scores
        # separately could create a spurious advantage during normalization.
        numerator = human_counts.get(r, 0) * (g - 1) - (n - 1) * total
        rating[ix] = numerator / (total * (g - 1))
        if n < 2 or r not in references:
            continue
        v = x[ix]
        within = np.linalg.norm(v[:, None, :] - v[None, :, :], axis=-1)
        cross = np.linalg.norm(v[:, None, :] - references[r][None, :, :], axis=-1)
        text[ix] = within.sum(axis=1) / (n - 1) - cross.mean(axis=1)
        defined[ix] = True
    reward = 0.2 * _standardize(rating, valid) + 0.8 * _standardize(text, defined)
    reward[~valid] = -10.0
    return EnergyGroup(rating, text, defined, reward, _standardize(reward, np.ones(g, dtype=bool)))


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(6, 4))
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    row = energy_advantages(
        ["a", "a", "b", "c", "c", None], x, {"a": 3, "b": 1, "c": 2}, {"a": x[:1], "b": x[2:3]}
    )
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "first_text": float(row.text[0]),
            "rating_gap": float(row.rating[0] - row.rating[2]),
            "invalid_advantage": float(row.advantage[-1]),
        },
        "checks": {
            "leave_one_out": bool(np.allclose(row.text[:2], [np.linalg.norm(x[0] - x[1]), 0.0])),
            "skip_undefined": row.text_defined.tolist() == [True, True, False, False, False, False],
            "penalty_before_centering": bool(row.reward[-1] == -10 and row.advantage[-1] < 0),
            "group_standardized": bool(
                abs(row.advantage.mean()) < 1e-12 and np.isclose(row.advantage.std(), 1)
            ),
        },
    }
