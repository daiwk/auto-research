"""Analytical and negative-control tests; no commercial video-model execution."""
from itertools import combinations
import math

import numpy as np
import pytest

from auto_research.multimodal_models.video_icl import (
    QueryRegion, aggregate_errors, chromatic_scramble, diagnostic,
    extract_query_region, lanczos_downscale, normalized_mse,
    oracle_best_of_n_bound, query_cluster_ci,
)


@pytest.mark.parametrize("version,expected", [
    (1, [[[0, 128, 255], [255, 255, 0], [127, 0, 127]]]),
    (2, [[[127, 127, 127], [128, 128, 0], [255, 0, 255]]]),
    (3, [[[0, 128, 255], [127, 127, 0], [128, 0, 128]]]),
])
def test_chromatic_scramble_boundaries(version, expected):
    original = np.array([[[127, 128, 255], [128, 255, 0], [255, 0, 128]]], dtype=np.uint8)
    saved = original.copy()
    actual = chromatic_scramble(original, version)
    assert np.array_equal(actual, np.array(expected, np.uint8))
    assert actual.dtype == np.uint8 and np.array_equal(original, saved)
    assert not np.shares_memory(original, actual)


def test_scramble_video_equals_framewise_transform():
    video = np.arange(2 * 3 * 4 * 3, dtype=np.uint8).reshape(2, 3, 4, 3)
    assert np.array_equal(chromatic_scramble(video), np.stack([chromatic_scramble(x) for x in video]))


@pytest.mark.parametrize("value,version", [
    (np.zeros((2, 2, 3)), 1), (np.zeros((2, 2, 4), np.uint8), 1),
    (np.zeros((0, 2, 3), np.uint8), 1), (np.zeros((2, 2, 3), np.uint8), 0),
    (np.zeros((2, 2, 3), np.uint8), 4), (np.zeros((2, 2, 3), np.uint8), True),
])
def test_scramble_rejects_nonprotocol_inputs(value, version):
    with pytest.raises(ValueError):
        chromatic_scramble(value, version)


def test_explicit_region_and_copy_not_a_layout_inference():
    video = np.arange(4 * 5 * 7 * 3, dtype=np.uint8).reshape(4, 5, 7, 3)
    crop = extract_query_region(video, QueryRegion(1, 3, 2, 5, 1, 4))
    assert np.array_equal(crop, video[1:3, 2:5, 1:4])
    crop[:] = 0
    assert np.any(video[1:3, 2:5, 1:4] != 0)


@pytest.mark.parametrize("args", [
    (0, 0, 0, 1, 0, 1), (0, 1, 1, 1, 0, 1), (0, 1, 0, 1, -1, 1),
    (False, 1, 0, 1, 0, 1), (0., 1, 0, 1, 0, 1),
])
def test_region_bounds_are_explicit_integers(args):
    with pytest.raises(ValueError):
        QueryRegion(*args)


def test_outside_query_region_not_silently_clipped():
    with pytest.raises(ValueError):
        extract_query_region(np.zeros((2, 3, 4, 3), np.uint8), QueryRegion(0, 3, 0, 3, 0, 4))


def test_lanczos_explicit_resolution_only():
    frame = np.full((8, 12, 3), [12, 42, 240], np.uint8)
    assert np.array_equal(lanczos_downscale(frame, (3, 2)), np.full((2, 3, 3), [12, 42, 240], np.uint8))
    video = np.stack([frame, frame // 2])
    result = lanczos_downscale(video, (6, 4))
    assert result.shape == (2, 4, 6, 3) and result.dtype == np.uint8
    assert np.all(result[1] == [6, 21, 120])
    with pytest.raises(ValueError):
        lanczos_downscale(frame, (13, 8))


def test_i2i_uses_last_frame_and_noop_is100():
    target = np.full((2, 3, 3), 255, np.uint8)
    noop = np.zeros_like(target)
    video = np.stack([noop, target])
    assert normalized_mse(video, target, noop, task="i2i") == 0.
    assert normalized_mse(noop, target, noop, task="i2i") == pytest.approx(100.)


def test_v2v_mean_of_framewise_ratios_not_ratio_of_means():
    target = np.zeros((24, 1, 1, 3), np.uint8)
    noop = np.concatenate([np.full((12, 1, 1, 3), 10, np.uint8), np.full((12, 1, 1, 3), 20, np.uint8)])
    prediction = np.full_like(target, 10)
    assert normalized_mse(prediction, target, noop, task="v2v") == pytest.approx(62.5)
    assert normalized_mse(prediction, target, noop, task="v2v") != pytest.approx(40.)


def test_normalized_error_can_exceed100():
    target = np.zeros((1, 1, 3), np.uint8)
    assert normalized_mse(np.full_like(target, 255), target, np.ones_like(target), task="i2i") == pytest.approx(6502500.)


def test_zero_noop_no_epsilon_and_missing_alignment_rejected():
    zeros = np.zeros((2, 3, 3), np.uint8)
    with pytest.raises(ValueError):
        normalized_mse(zeros, zeros, zeros, task="i2i")
    with pytest.raises(ValueError):
        normalized_mse(np.zeros((2, 2, 3), np.uint8), zeros, np.ones_like(zeros), task="i2i")
    with pytest.raises(ValueError):
        normalized_mse(np.zeros((23, 2, 3, 3), np.uint8), np.zeros((23, 2, 3, 3), np.uint8), np.ones((23, 2, 3, 3), np.uint8), task="v2v")


def test_only_explicit_query_region_is_scored():
    full = np.full((2, 4, 4, 3), 255, np.uint8)
    full[1, 1:3, 1:3] = 0
    query_region = extract_query_region(full, QueryRegion(1, 2, 1, 3, 1, 3))
    assert normalized_mse(query_region, np.zeros((2, 2, 3), np.uint8), np.ones((2, 2, 3), np.uint8), task="i2i") == 0.


def test_iqm_and_bounded_mean_are_not_interchangeable():
    assert aggregate_errors([0., 10., 20., 10000.]) == 15.
    assert aggregate_errors([0., 0., 0., 1.]) == 0.
    assert aggregate_errors([0., 0., 0., 1.], kind="binary") == .25
    assert aggregate_errors([0., .25, 1.], kind="bounded") == pytest.approx(1.25 / 3)


@pytest.mark.parametrize("size", [1, 2, 3, 5, 6, 7])
def test_iqm_refuses_unspecified_trimming_rounding(size):
    with pytest.raises(ValueError):
        aggregate_errors(np.arange(size, dtype=float))


@pytest.mark.parametrize("value,kind", [
    ([0., np.nan, 1., 2.], "unbounded"), ([0., np.inf, 1., 2.], "unbounded"),
    ([-1., 0., 1., 2.], "unbounded"), ([0., 1.1], "bounded"),
    ([0., .5, 1.], "binary"), ([0., 1.], "unknown"),
])
def test_invalid_error_inputs_rejected(value, kind):
    with pytest.raises(ValueError):
        aggregate_errors(value, kind=kind)


def test_finite_large_scores_do_not_overflow_the_mean():
    assert aggregate_errors([1e308] * 4) == pytest.approx(1e308)


def test_joint_query_resampling_removes_shared_baseline_variance():
    data = np.array([[[0., 0.], [1., 1.]], [[10., 10.], [11., 11.]]])
    result = query_cluster_ci(data, seed=7, resamples=31)
    assert np.allclose(result["estimate"], [5., 6.])
    assert np.allclose(result["centered_resamples"], np.broadcast_to([5., 6.], (31, 2)))
    assert np.allclose(result["lower"], result["upper"])


def test_cluster_morey_centering_against_independent_explicit_oracle():
    data = np.array([[[0., 0.], [1., 3.], [2., 2.]], [[10., 10.], [8., 8.], [4., 6.]]])
    def manual_summary(indices):
        out = []
        for c in range(3):
            ordered = sorted(float(x) for i in indices for x in data[i, c])
            out.append((ordered[1] + ordered[2]) / 2)
        return np.array(out)
    estimate = manual_summary([0, 1])
    rng = np.random.default_rng(9)
    adjusted = []
    for _ in range(19):
        values = manual_summary(rng.integers(2, size=2))
        deviations = values - estimate
        adjusted.append(estimate + math.sqrt(3 / 2) * (deviations - sum(deviations) / 3))
    adjusted = np.array(adjusted)
    result = query_cluster_ci(data, seed=9, resamples=19)
    assert np.allclose(result["centered_resamples"], adjusted)
    assert np.allclose([result["lower"], result["upper"]], np.percentile(adjusted, [2.5, 97.5], axis=0))


def test_ragged_clusters_preserve_all_attempts_for_mean():
    data = [[[0.], [1.]], [[1., 1., 1.], [0., 0., 0.]]]
    result = query_cluster_ci(data, kind="binary", seed=3, resamples=11)
    assert np.allclose(result["estimate"], [.75, .25])
    assert np.all(result["lower"] >= 0) and np.all(result["upper"] <= 1)


def test_iqm_checks_divisibility_again_in_each_ragged_bootstrap():
    data = [[[0.], [1.]], [[2., 3., 4.], [5., 6., 7.]]]
    # Original4 scores qualifies; seed0 first draws query1 twice, giving6.
    with pytest.raises(ValueError, match="divisible"):
        query_cluster_ci(data, seed=0, resamples=3)


@pytest.mark.parametrize("data", [np.array(1.), [[[0., 0.]], [[1., 1.]]], [[[0., 0.], [1., 1.]]]])
def test_cluster_requires_queries_and_multiple_shared_conditions(data):
    with pytest.raises(ValueError):
        query_cluster_ci(data, resamples=3)


def test_oracle_exact_subsets_normalize_per_query_and_use_mean():
    raw = np.array([[.1, .2, .3], [.2, .3, .4]])
    baseline = np.array([.1, .5])
    expected = []
    for q in range(2):
        minima = [min(raw[q, list(ids)]) / baseline[q] * 100 for ids in combinations(range(3), 2)]
        expected.append(sum(minima) / 3)
    bound = oracle_best_of_n_bound(raw, baseline, 2)
    assert np.allclose(bound["per_query_error_percent"], expected)
    assert bound["mean_error_percent"] == pytest.approx(sum(expected) / 2)
    assert bound["subsets_per_query"] == 3 and bound["oracle"] and not bound["deployable_selector"]
    assert not any(k in bound for k in ["selected_index", "selected_video", "action"])


def test_oracle_maximum_subset_count252_and_monotonicity():
    mse = np.linspace(.01, .9, 10)[None]
    bounds = [oracle_best_of_n_bound(mse, [.5], n) for n in range(1, 11)]
    assert bounds[4]["subsets_per_query"] == 252
    assert all(a["mean_error_percent"] >= b["mean_error_percent"] for a, b in zip(bounds, bounds[1:]))
    assert bounds[-1]["mean_error_percent"] == pytest.approx(2.)


@pytest.mark.parametrize("mse,baseline,n", [
    ([[.1] * 11], [.5], 2), ([[.1, .2]], [0.], 1),
    ([[.1, .2]], [.5], 0), ([[.1, .2]], [.5], 3),
    ([[.1, .2]], [.5], True), ([[1.1, .2]], [.5], 1),
])
def test_oracle_rejects_unimplemented_or_undefined_protocol(mse, baseline, n):
    with pytest.raises(ValueError):
        oracle_best_of_n_bound(mse, baseline, n)


@pytest.mark.parametrize("device", ["cuda", "mps"])
def test_no_accelerator_diagnostic_path(device):
    with pytest.raises(ValueError):
        diagnostic(42, device=device)
