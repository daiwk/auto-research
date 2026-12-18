"""KV² proxy query selection and head-wise cache retention from measured attention."""

from __future__ import annotations

from collections.abc import Sequence
import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def reconstruction_queries(
    keydiff: ArrayLike, *, chunk_size: int, sink_count: int, ratio: float
) -> tuple[tuple[int, ...], ...]:
    """Section 3 Eq. 2–3, input layer x KV head x position."""
    d = np.asarray(keydiff, dtype=np.float64)
    if (
        d.ndim != 3
        or not all(d.shape)
        or not np.isfinite(d).all()
        or type(chunk_size) is not int
        or chunk_size <= 0
        or type(sink_count) is not int
        or not 0 <= sink_count < d.shape[-1]
        or not 0 < ratio <= 1
    ):
        raise ValueError("valid KeyDiff tensor and chunk settings required")
    proxy = d.mean(axis=(0, 1))
    chunks = []
    for start in range(sink_count, len(proxy), chunk_size):
        stop = min(start + chunk_size, len(proxy))
        count = max(int(ratio * (stop - start)), 1)
        chosen = np.argsort(-proxy[start:stop], kind="stable")[:count] + start
        chunks.append(tuple(sorted(int(i) for i in chosen)))
    return tuple(chunks)


def local_scores(attention: ArrayLike) -> np.ndarray:
    """Equation 4 from chunk-local post-reconstruction attention.

    Input is layer x KV head x grouped-query-head x query x chunk position.
    """
    a = np.asarray(attention, dtype=np.float64)
    if a.ndim != 5 or not all(a.shape) or not np.isfinite(a).all() or np.any((a < 0) | (a > 1)):
        raise ValueError("valid post-reconstruction attention tensor required")
    return a.max(axis=(2, 3))


def head_keep_masks(chunks: Sequence[ArrayLike], *, sink_count: int, keep: int) -> np.ndarray:
    arrays = [np.asarray(x, dtype=np.float64) for x in chunks]
    if (
        not arrays
        or any(
            x.ndim != 3
            or not all(x.shape)
            or x.shape[:2] != arrays[0].shape[:2]
            or not np.isfinite(x).all()
            for x in arrays
        )
        or type(sink_count) is not int
        or sink_count < 0
        or type(keep) is not int
        or not sink_count <= keep <= sink_count + sum(x.shape[-1] for x in arrays)
    ):
        raise ValueError("consistent chunks and total per-head retention budget required")
    merged = np.concatenate(arrays, axis=-1)
    mask = np.zeros((*merged.shape[:2], sink_count + merged.shape[-1]), dtype=bool)
    mask[..., :sink_count] = True
    choices = np.argsort(-merged, axis=-1, kind="stable")[..., : keep - sink_count] + sink_count
    np.put_along_axis(mask, choices, True, axis=-1)
    return mask


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("KV² score diagnostic is CPU-only")
    proxy = np.array([[[99.0, 1.0, 5.0, 2.0, 7.0]], [[99.0, 3.0, 3.0, 4.0, 1.0]]])
    selected = reconstruction_queries(proxy, chunk_size=2, sink_count=1, ratio=0.5)
    a = np.array([[[[[0.2, 0.9], [0.8, 0.1]]]]])
    local = local_scores(a)
    mask = head_keep_masks([local, np.array([[[0.3, 0.7]]])], sink_count=1, keep=2)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "ordered_query_selection": selected == ((2,), (4,)),
            "max_not_average": bool(np.allclose(local, [[[0.8, 0.9]]])),
            "sink_and_global_best": bool(
                np.array_equal(mask, [[[True, False, True, False, False]]])
            ),
        },
        "metrics": {"selected_queries": sum(len(c) for c in selected), "kept": int(mask.sum())},
    }
