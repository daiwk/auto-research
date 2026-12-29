"""Independent ranking, projection and local-competition checks."""

from itertools import combinations
import json

import numpy as np
import pytest

from auto_research.foundation_models.rank1_first import (
    compare_rankings,
    cosine_scores,
    diagnostic,
    target_first_probability,
)


def test_cohort_ties_multiple_positives_and_excluded_queries():
    # Row zero changes the winning document but still retrieves a positive.
    # Row two ties at full width, row three fails initially, row four is unjudged.
    full = [[9, 8, 1], [5, 3, 1], [4, 4, 1], [2, 3, 1], [9, 8, 7]]
    grades = [[2, 1, 0], [1, 0, 0], [1, 0, 0], [1, 0, 0], [0, 0, 0]]
    reduced = [[8, 9, 1], [2, 5, 1], [3, 4, 1], [5, 5, 1], [9, 8, 7]]
    report = compare_rankings(full, reduced, grades, cutoffs=(1, 2))
    assert report.full_success == {1: 0.75, 2: 1.0}
    assert report.reduced_success == {1: 0.5, 2: 1.0}
    np.testing.assert_array_equal(report.strict_indices, [0, 1])
    np.testing.assert_array_equal(report.full_margins, [8, 2])
    np.testing.assert_array_equal(report.full_gaps, [1, 2])
    np.testing.assert_array_equal(report.flipped, [False, True])
    assert report.quintile_flip_rates == (1, 0, None, None, None)
    assert report.margin_auc == 1 and report.gap_auc == 0
    assert compare_rankings(full, full, grades).margin_auc is None


def test_tied_predictors_get_half_credit_and_strata_are_frozen():
    full = np.column_stack(([3, 1, 3, 2, 4], np.zeros(5)))
    reduced = np.column_stack(([0, 0, 2, 2, 2], np.ones(5)))
    report = compare_rankings(full, reduced, np.tile([1, 0], (5, 1)))
    assert report.quintile_flip_rates == (1, 0, 1, 0, 0)
    assert report.margin_auc == pytest.approx(4.5 / 6)
    ties = compare_rankings([[1, 1]], [[0, 1]], [[1, 0]])
    assert not ties.strict_indices.size and ties.margin_auc is None


def test_operator_geometry_and_document_only_pca_fit():
    q = np.array([[2, 3, 10], [3, -2, 1]], float)
    d = np.array([[3, 4, 0], [0, 2, 1], [1, 3, -4], [-3, 1, 2]], float)

    def cos(x, y):
        return [[np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b) for b in y] for a in x]

    np.testing.assert_allclose(cosine_scores(q, d, width=2), cos(q[:, :2], d[:, :2]))
    proj = np.random.default_rng(7).normal(size=(3, 2)) / np.sqrt(2)
    np.testing.assert_allclose(
        cosine_scores(q, d, width=2, operator="gaussian", seed=7), cos(q @ proj, d @ proj)
    )
    _, axes = np.linalg.eigh(np.cov(d.T))
    mean = d.mean(axis=0)
    expected = cos((q - mean) @ axes[:, -2:], (d - mean) @ axes[:, -2:])
    result = cosine_scores(q, d, width=2, operator="pca")
    np.testing.assert_allclose(result, expected)
    np.testing.assert_allclose(cosine_scores(q[:1], d, width=2, operator="pca"), result[:1])


def test_exact_reservoir_probability_matches_sampling_without_replacement():
    negatives = [[1, 2, 3, 4, 5], [0, 3, 1, 6, 4], [9, 8, 7, 6, 5]]
    targets = [5, 7, 0]
    probs = target_first_probability(targets, negatives, reservoir=4, draws=2)
    for t, row, p in zip(targets, negatives, probs, strict=True):
        pairs = combinations(sorted(row)[-4:], 2)
        assert p == np.mean([max(pair) < t for pair in pairs])


def test_rejects_invalid_inputs_and_non_cpu_run():
    with pytest.raises(ValueError, match="nonzero"):
        cosine_scores([[0, 1]], np.eye(2), width=1)
    with pytest.raises(ValueError, match="positive"):
        compare_rankings([[1, 2]], [[2, 1]], [[0, 0]])
    with pytest.raises(ValueError, match="finite"):
        compare_rankings([[1, 2]], [[np.nan, 1]], [[1, 0]])
    with pytest.raises(ValueError, match="draws"):
        target_first_probability([1], [[2, 3]], reservoir=1, draws=2)
    with pytest.raises(ValueError, match="CPU"):
        diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_synthetic_diagnostic(seed):
    result = diagnostic(seed)
    json.dumps(result, allow_nan=False)
    assert all(val is True for val in result["checks"].values())
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"


@pytest.mark.parametrize("scale", [1e-200, 1e200])
def test_cosine_invariant_to_extreme_finite_scale(scale):
    queries = np.array([[1.0, 0.0], [3.0, 4.0]]) * scale
    with np.errstate(over="raise", under="raise"):
        np.testing.assert_allclose(
            cosine_scores(queries, np.eye(2) * scale), [[1.0, 0.0], [0.6, 0.8]]
        )
