"""Frozen Forecasting v2, Section3.3/Appendix0.A.1 CPU statistics.

Supplied task-output trajectories/metrics only: no encoder, diffusion forecaster,
readout training, checkpoint, video rendering or learned evaluation embedding.
"""
from __future__ import annotations

from numbers import Integral
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name, *, finite=True):
    if str(getattr(value, "device", "cpu")) != "cpu":
        raise ValueError("CPU inputs only")
    try:
        raw = np.asarray(value)
    except (TypeError, ValueError, RuntimeError) as error:
        raise ValueError(name) from error
    if raw.dtype.kind not in "fiu" or not raw.size:
        raise ValueError(name)
    out = raw.astype(np.float64)
    if finite and not np.isfinite(out).all():
        raise ValueError(name + " must be finite")
    return out


def _psd_sqrt(matrix):
    if not np.isfinite(matrix).all():
        raise ValueError("non-finite covariance operation")
    matrix = (matrix + matrix.T) / 2
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    tolerance = 256 * np.finfo(float).eps * max(1., float(np.abs(eigenvalues).max()))
    if eigenvalues.min() < -tolerance:
        raise ValueError("covariance is numerically non-PSD")
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0.))) @ eigenvectors.T


def gaussian_frechet_squared(predicted_vectors, target_vectors):
    """Paper FD², using sample means and UNBIASED covariance (n−1,m−1).

    The symmetric PSD sandwich has the same square-root trace as the paper's
    covariance product, including singular cases, without complex eigensystems.
    Return the squared W2 expression; do not take another scalar square root.
    """
    predicted = _array(predicted_vectors, "predicted vectors")
    target = _array(target_vectors, "target vectors")
    if (predicted.ndim != 2 or target.ndim != 2 or predicted.shape[0] < 2
            or target.shape[0] < 2 or predicted.shape[1] != target.shape[1]):
        raise ValueError("two distributions need at least2 equal-dimensional vectors each")
    means, covariances = [], []
    for values in (predicted, target):
        mean = values.mean(axis=0)
        centered = values - mean
        covariance = centered.T @ centered / (len(values) - 1)
        if not np.isfinite(mean).all() or not np.isfinite(covariance).all():
            raise ValueError("non-finite Gaussian moments")
        means.append(mean)
        covariances.append(covariance)
    left, right = covariances
    root = _psd_sqrt(left)
    cross_trace = float(np.trace(_psd_sqrt(root @ right @ root)))
    mean_term = float(np.dot(means[0] - means[1], means[0] - means[1]))
    trace_term = float(np.trace(left) + np.trace(right))
    result = mean_term + trace_term - 2 * cross_trace
    tolerance = 1e-10 * max(1., mean_term + trace_term)
    if not np.isfinite(result) or result < -tolerance:
        raise ValueError("unstable Fréchet statistic")
    return max(0., result)


def ten_sample_statistics(metric_values, *, lower_is_better):
    """Section3.3: per-example finite task metrics from exactly10 samples.

    Do not select examples by their best sample or pool all samples into a single
    best-of-N score. Returned variance uses population normalization across the
    supplied10 samples, a declared descriptive-statistic convention.
    """
    values = _array(metric_values, "sample metrics")
    if values.ndim != 2 or values.shape[1] != 10 or type(lower_is_better) is not bool:
        raise ValueError("one row per example, exactly10 samples and explicit metric direction")
    minimum, maximum = values.min(axis=1), values.max(axis=1)
    result = {"mean": values.mean(axis=1), "variance": values.var(axis=1),
              "minimum": minimum, "maximum": maximum,
              "best": minimum if lower_is_better else maximum}
    if any(not np.isfinite(x).all() for x in result.values()):
        raise ValueError("non-finite sample statistic")
    return result


def temporal_variance(trajectories, *, time_axis):
    """Variance over time (ddof0), then mean over ALL other axes, not vice versa."""
    values = _array(trajectories, "trajectories")
    if (isinstance(time_axis, bool) or not isinstance(time_axis, Integral)
            or not -values.ndim <= time_axis < values.ndim):
        raise ValueError("time axis")
    if values.shape[time_axis] < 2:
        raise ValueError("at least2 time points")
    result = float(values.var(axis=time_axis, ddof=0).mean())
    if not np.isfinite(result):
        raise ValueError("non-finite temporal variance")
    return result


def complete_trajectory_vectors(trajectories, frame_valid):
    """Appendix0.A.1: keep only fully valid12-frame task-output trajectories.

    Input (...,12,D) is already in the task's representation (D=2 for point
    tracks,4 for boxes,196 for pre-downsampled dense outputs). No Inception,
    resizing, RGB channel convention, visibility inference or imputation occurs.
    """
    values = _array(trajectories, "trajectories", finite=False)
    valid = np.asarray(frame_valid)
    if (values.ndim < 3 or values.shape[-2] != 12 or valid.dtype.kind != "b"
            or valid.shape != values.shape[:-1]):
        raise ValueError("12-frame trajectories with explicit boolean frame validity")
    flattened = values.reshape(-1, 12, values.shape[-1])
    keep = valid.reshape(-1, 12).all(axis=1)
    selected = flattened[keep].reshape(int(keep.sum()), 12 * values.shape[-1])
    if not np.isfinite(selected).all():
        raise ValueError("retained trajectories must be finite")
    return selected


def diagnostic(seed=42, device="cpu"):
    """Synthetic numerical controls, not model forecasts or capability results."""
    if device != "cpu":
        raise ValueError("CPU-only statistical component; no CUDA/MPS path")
    if isinstance(seed, bool) or not isinstance(seed, Integral) or not 0 <= seed < 2**32:
        raise ValueError("seed")
    rng = np.random.default_rng(seed)
    samples = rng.normal(size=(5, 10))
    summary = ten_sample_statistics(samples, lower_is_better=True)
    values = rng.normal(size=(20, 3))
    shift = np.array([1., 2., -1.])
    translated = gaussian_frechet_squared(values + shift, values)
    trajectory = np.broadcast_to(np.arange(12.)[None, :, None], (2, 12, 2)).copy()
    valid = np.ones((2, 12), dtype=bool)
    valid[0, 3] = False
    return {"seed": int(seed), "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "formal_comparison": False,
            "promotion_eligible": False, "evolve_integrated": False,
            "checks": {
                "unbiased_fd_translation_identity": abs(translated - 6.) < 1e-8,
                "identical_distributions_zero": gaussian_frechet_squared(values, values) < 1e-8,
                "ten_samples_per_example": summary["mean"].shape == (5,),
                "metric_direction_respected": bool(np.array_equal(summary["best"], samples.min(axis=1))),
                "partial_trajectories_excluded": complete_trajectory_vectors(trajectory, valid).shape == (1, 24),
                "time_axis_not_feature_axis": abs(temporal_variance(trajectory, time_axis=1) - 143 / 12) < 1e-10,
            },
            "metrics": {"fixture_translation_fd_squared": translated,
                        "fixture_temporal_variance": temporal_variance(trajectory, time_axis=1)}}
