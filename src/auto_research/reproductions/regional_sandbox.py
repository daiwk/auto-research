"""Regional Sandbox sampling and offline fidelity statistics (2612.30146v1, §§3, 6).

The caller chooses the region before evaluation. No ranker or agent is simulated.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from random import Random

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False
Watch = tuple[str, str, str]  # region, user, video in chronological order


def sample_streams(watches: Sequence[Watch], region: str, seed: int) -> tuple[list, list]:
    """Preserve every regional interaction and draw an equal-size global row sample."""
    regional = [row for row in watches if row[0] == region]
    if not regional or len(regional) == len(watches):
        raise ValueError("region must be a nonempty proper subset")
    indices = sorted(Random(seed).sample(range(len(watches)), len(regional)))
    return regional, [watches[i] for i in indices]


def shared_view_fraction(watches: Sequence[Watch]) -> float:
    """Local graph control: fraction of watches whose video has another unique viewer."""
    if not watches:
        raise ValueError("empty stream")
    viewers = defaultdict(set)
    for _, user, video in watches:
        viewers[video].add(user)
    return sum(len(viewers[v]) > 1 for _, _, v in watches) / len(watches)


def agreement(production_delta: ArrayLike, sandbox_delta: ArrayLike) -> float:
    """Paired final-window AUC changes, with zero treated as a separate sign."""
    x, y = map(lambda a: np.asarray(a, dtype=float), (production_delta, sandbox_delta))
    if (
        x.ndim != 1
        or not x.size
        or x.shape != y.shape
        or not np.isfinite(x).all()
        or not np.isfinite(y).all()
    ):
        raise ValueError("expected paired, nonempty finite deltas")
    return float((np.sign(x) == np.sign(y)).mean())


def pooled_noise(auc: ArrayLike) -> float:
    """Within-window pooled sample standard deviation in absolute basis points."""
    a = np.asarray(auc, dtype=float)
    if (
        a.ndim != 2
        or not len(a)
        or a.shape[1] < 2
        or not np.isfinite(a).all()
        or np.any((a < 0) | (a > 1))
    ):
        raise ValueError("expected windows with at least two A/A runs each, AUC in [0,1]")
    return float(10000 * np.sqrt(a.var(axis=1, ddof=1).mean()))


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    # Each of 25 regions has its own catalog. The null control has no shared videos.
    rows = [(str(r), f"{r}/{u}", f"{r}/{v}") for v in range(6) for u in range(4) for r in range(25)]
    local, random = sample_streams(rows, "0", seed)
    unique = [(r, u, str(i)) for i, (r, u, _) in enumerate(local)]
    base = np.array([[0.6, 0.6002, 0.6001], [0.8, 0.8002, 0.8001]])
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "regional_share": len(local) / len(rows),
            "regional_shared_fraction": shared_view_fraction(local),
            "sampled_shared_fraction": shared_view_fraction(random),
            "aa_noise_bps": pooled_noise(base),
        },
        "checks": {
            "equal_size": len(random) == len(local) == 24,
            "regional_order": local == rows[::25],
            "locality_control": shared_view_fraction(local) == 1,
            "unique_video_control": shared_view_fraction(unique) == 0,
            "window_centering": abs(pooled_noise(base) - 1) < 1e-10,
            "opposite_sign": agreement([0.01, -0.02], [-0.01, 0.02]) == 0,
        },
    }
