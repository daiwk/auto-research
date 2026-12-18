"""First-order directed in-context influence scores from supplied likelihoods."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def influence_scores(
    neighbors: ArrayLike, base_log_likelihood: ArrayLike, probe_log_likelihood: ArrayLike
) -> dict[str, np.ndarray]:
    """Section 3.2, where row i contains the incoming demonstrators for i."""
    idx = np.asarray(neighbors)
    base, probe = (
        np.asarray(x, dtype=np.float64) for x in (base_log_likelihood, probe_log_likelihood)
    )
    if (
        idx.ndim != 2
        or not all(idx.shape)
        or not np.issubdtype(idx.dtype, np.integer)
        or base.shape != (len(idx),)
        or probe.shape != idx.shape
        or np.any(idx < 0)
        or np.any(idx >= len(idx))
        or not np.isfinite(base).all()
        or not np.isfinite(probe).all()
        or any(len(set(row)) != len(row) or i in row for i, row in enumerate(idx))
    ):
        raise ValueError("valid directed neighbors and fixed likelihood measurements required")
    shifts = probe - base[:, None]
    incoming = shifts.mean(axis=1)
    out_count = np.bincount(idx.ravel(), minlength=len(idx))
    out_sum = np.bincount(idx.ravel(), weights=shifts.ravel(), minlength=len(idx))
    outgoing = np.full(len(idx), np.nan)
    np.divide(out_sum, out_count, out=outgoing, where=out_count != 0)

    def local_advantage(raw):
        result = np.full(len(idx), np.nan)
        for i, nearby in enumerate(idx):
            sample = raw[np.r_[i, nearby]]
            valid = sample[np.isfinite(sample)]
            if len(valid) and np.isfinite(raw[i]):
                deviation = valid.std()
                if deviation > 0:
                    result[i] = (raw[i] - valid.mean()) / deviation
        return result

    return {
        "exemplified": incoming,
        "exemplifying": outgoing,
        "adv_exemplified": local_advantage(incoming),
        "adv_exemplifying": local_advantage(outgoing),
        "ook": 1 - out_count / idx.shape[1],
        "out_degree": out_count,
    }


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("first-order influence diagnostic is CPU-only")
    idx = np.array([[1, 2], [0, 2], [0, 1], [0, 1]])
    base = np.full(4, -2.0 - seed * 0.001)
    delta = np.array([[1.0, 2.0], [-1.0, 1.0], [-2.0, 1.0], [-3.0, 1.0]])
    m = influence_scores(idx, base, base[:, None] + delta)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "directed_influence": bool(np.isclose(m["exemplifying"][0], -2.0)),
            "isolated_undefined": bool(np.isnan(m["exemplifying"][3]) and m["ook"][3] == 1.0),
            "passive_active_not_equal": bool(
                not np.isclose(m["exemplified"][0], m["exemplifying"][0])
            ),
            "local_z": bool(np.isfinite(m["adv_exemplified"]).all()),
        },
        "metrics": {
            "anchor_outgoing": float(m["exemplifying"][0]),
            "isolated_ook": float(m["ook"][3]),
        },
    }
