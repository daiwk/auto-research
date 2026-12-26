"""Scalpel Edit, independent head controls for the Vertical 1 fit."""

import numpy as np
import pytest

from auto_research.reproductions.scalpel_edit import diagnostic, fit_head_edit


def test_cholesky_matches_augmented_least_squares():
    head = np.array([1.0, -0.2])
    random = [([[2, 0], [0, 0], [0, 1]], [1, 0, 0])]
    hard = [([[0, 0], [1, 1]], [3, 0])]
    references = [[[4, 6], [2, 4]], [[-5, 8]]]
    delta = fit_head_edit(head, random, hard, references, inner_fit_features=[[2, 1]])
    # Both random pairs already satisfy the margin and must be retained.
    # Hard grade gap 3 is clipped to 2; the unscaled base gap is -0.8.
    f = np.array([[1, 0], [1, -1], [-0.5, -1]])
    weighted = np.sqrt([2, 2, 1])[:, None] * f
    ridge = 0.1 * np.sum(weighted**2) / 2
    p = np.array([[0.5, 1], [-0.5, -1], [0, 0]])
    design = np.vstack([weighted, np.sqrt(10 / 3) * p, np.sqrt(ridge) * np.eye(2)])
    target = [0, 0, 2.8, 0, 0, 0, 0, 0]
    theta = np.linalg.lstsq(design, target, rcond=None)[0]
    np.testing.assert_allclose(delta, theta / [2, 1])


def test_matches_single_pair_and_keeps_satisfied_margin():
    queries = [([[1], [0]], [1, 0])]
    refs = [[[10], [10]]]
    delta = fit_head_edit([-0.4], queries, queries, refs)
    assert delta[0] == pytest.approx(1.4 / 1.1)
    np.testing.assert_array_equal(fit_head_edit([2], queries, queries, refs), [0])


def test_source_normalization_and_zero_rms_dimension():
    random = [([[0, 0], [1, 0]], [0, 1])]
    hard = [([[0, 0], [1, 0]], [3, 0])]
    refs = [[[1, 0], [0, 0]]]
    delta = fit_head_edit([0, 0], random, hard, refs)
    repeated = fit_head_edit([0, 0], random * 3, hard, refs)
    np.testing.assert_allclose(repeated, delta)
    assert delta[0] > 0 and delta[1] == 0


def test_rejects_invalid_fit_pools():
    query = [([[1], [0]], [1, 0])]
    refs = [[[3], [4]]]
    for bad in (
        [],
        [([[1], [0]], [2, 2])],
        [([[1], [0]], [4, 1])],
        [([[1, 2], [0, 1]], [1, 0])],
        [([[np.nan], [0]], [1, 0])],
    ):
        with pytest.raises(ValueError):
            fit_head_edit([0], bad, query, refs)
    with pytest.raises(ValueError, match="reference"):
        fit_head_edit([0], query, query, [])
    with pytest.raises(ValueError, match="ridge"):
        fit_head_edit([0], query, query, refs, ridge_multiplier=0)
    with pytest.raises(ValueError, match="no direction"):
        flat = [([[1], [1]], [1, 0])]
        fit_head_edit([0], flat, flat, refs)
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_mechanism_controls(seed):
    row = diagnostic(seed)
    assert row["diagnostic_only"] and row["evaluation_tier"] == "l1_mechanism"
    assert all(value is True for value in row["checks"].values())
    assert np.isfinite(list(row["metrics"].values())).all()
