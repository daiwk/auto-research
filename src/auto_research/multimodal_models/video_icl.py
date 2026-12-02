"""arXiv2611.40122v1 CPU prompt/evaluation components, not video-model ICL.

Eq1/AppendixE.1: uint8 color transforms and no-op-normalized MSE.
AppendixB: explicit query regions, aggregation and clustered intervals.
AppendixF: evaluator-only exact oracle subset minima for at most10 attempts.
No model, backend, API, semantic judge or deployable oracle selector is supplied.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from numbers import Integral
import math
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _integer(value, name, low=0, high=None):
    if (isinstance(value, bool) or not isinstance(value, Integral) or value < low
            or (high is not None and value > high)):
        raise ValueError(name)
    return int(value)


def _rgb(value, name):
    if str(getattr(value, "device", "cpu")) != "cpu":
        raise ValueError("CPU RGB arrays only")
    raw = np.asarray(value)
    if raw.dtype != np.uint8 or raw.ndim not in (3, 4) or raw.shape[-1] != 3 or not raw.size:
        raise ValueError(name + " must be nonempty uint8 HWC or THWC RGB")
    return raw


def _scores(value, name, *, upper=None):
    if str(getattr(value, "device", "cpu")) != "cpu":
        raise ValueError("CPU metric arrays only")
    try:
        raw = np.asarray(value)
    except (TypeError, ValueError, RuntimeError) as error:
        raise ValueError(name) from error
    if raw.dtype.kind not in "fiu" or not raw.size:
        raise ValueError(name)
    values = raw.astype(np.float64)
    if (not np.isfinite(values).all() or np.any(values < 0)
            or (upper is not None and np.any(values > upper))):
        raise ValueError(name + " requires finite nonnegative values in the stated range")
    return values


def _mean(values, axis=None):
    """Divide before summing to avoid overflow for finite nonnegative scores."""
    count = values.size if axis is None else values.shape[axis]
    result = np.sum(values / count, axis=axis, dtype=np.float64)
    if not np.isfinite(result).all():
        raise ValueError("non-finite mean")
    return result


def chromatic_scramble(rgb, version=1):
    """Eq1 and AppendixE.1's three exact 8-bit transforms, without wrap mistakes."""
    source = _rgb(rgb, "RGB")
    version = _integer(version, "version", 1, 3)
    r, g, b = np.moveaxis(source.astype(np.uint16), -1, 0)
    channels = {1: (255 - b, g, (r + 128) % 256),
                2: (r, (b + 128) % 256, 255 - g),
                3: ((g + 128) % 256, 255 - r, b)}[version]
    return np.stack(channels, axis=-1).astype(np.uint8)


@dataclass(frozen=True)
class QueryRegion:
    """Caller-supplied zero-based, half-open time/row/column bounds.

    Local indexing convention only: no inference of layout, padding, prefix
    duration or the model's actual query location from shot count is attempted.
    """
    frame_start: int
    frame_stop: int
    top: int
    bottom: int
    left: int
    right: int

    def __post_init__(self):
        for name in ("frame_start", "frame_stop", "top", "bottom", "left", "right"):
            _integer(getattr(self, name), name)
        if (self.frame_stop <= self.frame_start or self.bottom <= self.top
                or self.right <= self.left):
            raise ValueError("query region must be nonempty on every axis")


def extract_query_region(video, region):
    frames = _rgb(video, "video")
    if frames.ndim != 4 or not isinstance(region, QueryRegion):
        raise ValueError("video and explicit QueryRegion required")
    if region.frame_stop > len(frames) or region.bottom > frames.shape[1] or region.right > frames.shape[2]:
        raise ValueError("query region outside supplied video; never silently clip")
    return frames[region.frame_start:region.frame_stop, region.top:region.bottom,
                  region.left:region.right].copy()


def lanczos_downscale(rgb, size):
    """AppendixB/E.1: caller specifies the common resolution; no layout guesses."""
    values = _rgb(rgb, "RGB")
    if not isinstance(size, (tuple, list)) or len(size) != 2:
        raise ValueError("explicit (width,height) required")
    width, height = (_integer(x, "evaluation resolution", 1) for x in size)
    if width > values.shape[-2] or height > values.shape[-3]:
        raise ValueError("only downscaling to an explicit common resolution is implemented")
    from PIL import Image
    def resize(frame):
        return np.asarray(Image.fromarray(frame).resize((width, height), Image.Resampling.LANCZOS)).copy()
    return resize(values) if values.ndim == 3 else np.stack([resize(frame) for frame in values])


def normalized_mse(prediction, target, unmodified_query, *, task):
    """E.1 percentage error:100*MSE(pred,target)/MSE(noop,target).

    Input is the already extracted/common-resolution query region. I2I uses its
    final frame; V2V requires an explicitly aligned24-frame segment and computes
    the mean of FRAMEWISE ratios, not a ratio of pooled errors. Zero no-op error
    is undefined in the source formula and is rejected, not epsilon-patched.
    """
    predicted = _rgb(prediction, "prediction")
    truth, noop = _rgb(target, "target"), _rgb(unmodified_query, "unmodified query")
    if not isinstance(task, str):
        raise ValueError("task must be i2i or v2v")
    if task == "i2i":
        if truth.ndim != 3 or noop.ndim != 3:
            raise ValueError("I2I target/query must be images")
        predicted = predicted[-1] if predicted.ndim == 4 else predicted
    elif task == "v2v":
        if any(x.ndim != 4 or x.shape[0] != 24 for x in (predicted, truth, noop)):
            raise ValueError("V2V requires three aligned24-frame segments")
    else:
        raise ValueError("task must be i2i or v2v")
    if predicted.shape != truth.shape or truth.shape != noop.shape:
        raise ValueError("common resolution and alignment are caller obligations")
    predicted, truth, noop = (x.astype(np.float64) / 255. for x in (predicted, truth, noop))
    axes = (-3, -2, -1)
    mse = np.mean((predicted - truth)**2, axis=axes)
    baseline = np.mean((noop - truth)**2, axis=axes)
    if np.any(baseline <= 0):
        raise ValueError("zero no-op MSE: normalization is undefined")
    result = float(100 * np.mean(mse / baseline))
    if not math.isfinite(result):
        raise ValueError("non-finite normalized MSE")
    return result


def aggregate_errors(values, *, kind="unbounded"):
    """AppendixB: IQM for unbounded errors; empirical mean for bounded/binary.

    The paper does not specify nonintegral trimming boundaries. Rather than
    invent fractional/floor rounding, this component requires IQM count%4==0.
    Missing values are not silently dropped or imputed.
    """
    if not isinstance(kind, str) or kind not in {"unbounded", "bounded", "binary"}:
        raise ValueError("metric kind")
    scores = _scores(values, "errors", upper=1. if kind != "unbounded" else None).ravel()
    if kind == "binary" and not np.isin(scores, [0., 1.]).all():
        raise ValueError("binary error rates need Boolean-valued0/1 observations")
    if kind != "unbounded":
        return float(_mean(scores))
    if len(scores) % 4:
        raise ValueError("IQM sample count must be divisible by4; rounding is unspecified")
    ordered = np.sort(scores)
    trim = len(scores) // 4
    return float(_mean(ordered[trim:-trim]))


def _clusters(values, kind):
    if not isinstance(kind, str) or kind not in {"unbounded", "bounded", "binary"}:
        raise ValueError("metric kind")
    if str(getattr(values, "device", "cpu")) != "cpu":
        raise ValueError("CPU clusters only")
    if (not isinstance(values, (list, tuple, np.ndarray))
            or (isinstance(values, np.ndarray) and values.ndim == 0) or len(values) < 2):
        raise ValueError("at least2 query clusters")
    clusters, conditions = [], None
    for query in values:
        if (not isinstance(query, (list, tuple, np.ndarray))
                or (isinstance(query, np.ndarray) and query.ndim == 0) or len(query) < 2):
            raise ValueError("at least2 shared shot conditions required by Morey correction")
        if conditions is None:
            conditions = len(query)
        if len(query) != conditions:
            raise ValueError("every query must contain the same shot conditions")
        group = []
        for attempts in query:
            array = _scores(attempts, "query attempts", upper=None if kind == "unbounded" else 1.)
            if array.ndim != 1:
                raise ValueError("one-dimensional attempts per query/condition")
            group.append(array.copy())
        clusters.append(tuple(group))
    return tuple(clusters), conditions


def query_cluster_ci(values, *, kind="unbounded", seed=42, resamples=9999):
    """AppendixB's within-query95% bootstrap with Cousineau--Morey centering.

    Queries are sampled JOINTLY across conditions; every sampled query retains
    ALL its attempts, including repeated clusters. Ragged attempt counts are
    allowed, but IQM divisibility is checked again in EVERY replicate.
    """
    seed = _integer(seed, "seed", 0, 2**32 - 1)
    resamples = _integer(resamples, "resamples", 2)
    clusters, conditions = _clusters(values, kind)
    count = len(clusters)
    def summarize(indices):
        return np.array([aggregate_errors(np.concatenate([clusters[int(i)][c] for i in indices]), kind=kind)
                         for c in range(conditions)])
    estimate = summarize(range(count))
    rng = np.random.default_rng(seed)
    summaries = np.array([summarize(rng.integers(count, size=count)) for _ in range(resamples)])
    with np.errstate(over="ignore", invalid="ignore"):
        deviations = summaries - estimate
        centered = deviations - np.sum(deviations / conditions, axis=1, keepdims=True)
        adjusted = estimate + math.sqrt(conditions / (conditions - 1)) * centered
    if not np.isfinite(adjusted).all():
        raise ValueError("centered bootstrap interval overflowed; no silent NaN/inf")
    interval = np.percentile(adjusted, [2.5, 97.5], axis=0)
    if kind == "binary":
        interval = np.clip(interval, 0., 1.)
    return {"estimate": estimate, "lower": interval[0], "upper": interval[1],
            "centered_resamples": adjusted, "resamples": resamples, "query_clusters": count}


def oracle_best_of_n_bound(mse_by_query_attempt, noop_mse_by_query, n):
    """AppendixF EVALUATOR-ONLY oracle bound, not a deployable selector.

    Normalize per query before subset minima and average across queries using
    the MEAN, not IQM. Restrict m<=10: every subset count is<=252, hence the
    paper's300-random-unique-subsets branch is never needed or approximated.
    No selected video, action, candidate index or model-facing GT is returned.
    """
    mse = _scores(mse_by_query_attempt, "RGB-normalized MSE", upper=1.)
    baseline = _scores(noop_mse_by_query, "no-op MSE", upper=1.)
    if mse.ndim != 2 or not 1 <= mse.shape[1] <= 10 or baseline.shape != (mse.shape[0],):
        raise ValueError("queries×at-most10 attempts and one baseline per query")
    if np.any(baseline <= 0):
        raise ValueError("no-op MSE must be positive")
    n = _integer(n, "oracle subset size", 1, mse.shape[1])
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        errors = 100 * (mse / baseline[:, None])
    if not np.isfinite(errors).all():
        raise ValueError("oracle normalization overflowed")
    subsets = list(combinations(range(mse.shape[1]), n))
    minima = np.stack([errors[:, subset].min(axis=1) for subset in subsets], axis=1)
    per_query = _mean(minima, axis=1)
    return {"oracle": True, "deployable_selector": False, "n": n,
            "attempts": mse.shape[1], "subsets_per_query": len(subsets),
            "per_query_error_percent": per_query, "mean_error_percent": float(_mean(per_query))}


def diagnostic(seed=42, device="cpu"):
    """Teaching-array controls only. No generated video or video ICL capability."""
    if device != "cpu":
        raise ValueError("CPU only; no CUDA/MPS model or evaluation path")
    seed = _integer(seed, "seed", 0, 2**32 - 1)
    rng = np.random.default_rng(seed)
    query = rng.integers(0, 256, size=(4, 6, 3), dtype=np.uint8)
    target = chromatic_scramble(query)
    noop = normalized_mse(query, target, query, task="i2i")
    exact = normalized_mse(target, target, query, task="i2i")
    clusters = rng.uniform(.1, 4., size=(4, 3, 4))
    interval = query_cluster_ci(clusters, seed=seed, resamples=199)
    oracle1 = oracle_best_of_n_bound([[.1, .2, .3, .4], [.2, .3, .4, .5]], [.5, .5], 1)
    oracle4 = oracle_best_of_n_bound([[.1, .2, .3, .4], [.2, .3, .4, .5]], [.5, .5], 4)
    video = np.broadcast_to(query, (3, *query.shape)).copy()
    region = QueryRegion(1, 3, 1, 4, 2, 5)
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "formal_comparison": False,
            "promotion_eligible": False, "evolve_integrated": False,
            "checks": {
                "noop_is100_not_model_score": abs(noop - 100.) < 1e-10,
                "exact_target_is_zero": exact == 0.,
                "explicit_region_only": extract_query_region(video, region).shape == (2, 3, 3, 3),
                "clustered_three_conditions": interval["estimate"].shape == (3,),
                "bounded_mean_not_iqm": aggregate_errors([0., 0., 0., 1.], kind="binary") == .25,
                "oracle_upper_bound_only": oracle4["mean_error_percent"] <= oracle1["mean_error_percent"] and not oracle4["deployable_selector"],
            },
            "metrics": {"fixture_noop_error_percent": noop, "fixture_exact_error_percent": exact,
                        "fixture_oracle_n4_error_percent": oracle4["mean_error_percent"],
                        "fixture_bootstrap_resamples": 199.}}
