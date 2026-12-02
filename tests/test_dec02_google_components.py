"""Unit oracles only; formal per-seed diagnostics await the root source freeze."""
from dataclasses import FrozenInstanceError

import numpy as np
import pytest

from auto_research.agent_research.citation_antigravity import (
    ClaimFlags, Paragraph, Section, build_evidence_index, eligible_for_fulltext,
    diagnostic as citation_diagnostic,
)
from auto_research.multimodal_models.frozen_forecasting import (
    complete_trajectory_vectors, gaussian_frechet_squared, temporal_variance,
    ten_sample_statistics, diagnostic as forecasting_diagnostic,
)


@pytest.mark.parametrize("status,expected", [
    ("CORRECT", True), ("MINOR_INCONSISTENCY", True),
    ("MAJOR_INCONSISTENCY", False), ("SKIPPED", False),
])
def test_gate_uses_supplied_verified_status(status, expected):
    assert eligible_for_fulltext(status, [ClaimFlags(True, True)]) is expected


@pytest.mark.parametrize("flags", [(False, False), (True, False), (False, True)])
def test_gate_requires_both_flags(flags):
    assert not eligible_for_fulltext("CORRECT", [ClaimFlags(*flags)])


def test_gate_is_existential_but_not_across_different_claims():
    assert not eligible_for_fulltext("CORRECT", [ClaimFlags(True, False), ClaimFlags(False, True)])
    assert eligible_for_fulltext("CORRECT", [ClaimFlags(False, False), ClaimFlags(True, True)])
    assert not eligible_for_fulltext("CORRECT", [])
    assert not eligible_for_fulltext("CORRECT", [ClaimFlags(True, True)], resource_type="software")


@pytest.mark.parametrize("bad", [1, None, "true"])
def test_flags_are_not_implicit_truth(bad):
    with pytest.raises(ValueError):
        ClaimFlags(bad, True)


@pytest.mark.parametrize("status,claims", [("supported", []), (None, []), ("CORRECT", [True]), ("CORRECT", None)])
def test_gate_invalid_inputs(status, claims):
    with pytest.raises(ValueError):
        eligible_for_fulltext(status, claims)


def sample_index():
    paragraph = Paragraph("First.\n  Second.", ("First.", "Second."))
    return build_evidence_index([
        Section("Abstract", (Paragraph("Summary.", ("Summary.",)),), "abstract"),
        Section("References", (Paragraph("Cited text.", ("Cited text.",)),), "bibliography"),
        Section("Methods", (paragraph,)),
    ])


def test_index_one_based_and_preserves_exact_paragraph():
    index = sample_index()
    assert index.resolve([1, 1, 1]) == "Summary."
    assert index.resolve((2, 1, 2)) == "Second."
    assert index.resolve((2, 1)) == "First.\n  Second."
    assert "Cited text." not in index._texts.values()
    assert index.validate_quote((2, 1), "First.\n  Second.") == "First.\n  Second."


@pytest.mark.parametrize("coordinate", [(0, 1), (1, 0, 1), (True, 1), (1.0, 1), (1,), (1, 1, 1, 1), (9, 1)])
def test_bad_coordinates_rejected(coordinate):
    with pytest.raises(ValueError):
        sample_index().resolve(coordinate)


@pytest.mark.parametrize("quote", ["First. Second.", "First.", "A fabricated quote.", None])
def test_model_quotes_cannot_replace_source_paragraph(quote):
    with pytest.raises(ValueError):
        sample_index().validate_quote((2, 1), quote)


def test_source_structures_immutable_and_spans_ordered():
    index = sample_index()
    with pytest.raises(TypeError):
        index._texts[(1, 1)] = "tampered"
    with pytest.raises(FrozenInstanceError):
        index._texts = {}
    with pytest.raises(ValueError):
        Paragraph("A. B.", ("B.", "A."))
    with pytest.raises(ValueError):
        Paragraph("A.", ("Invented.",))


def test_frechet_uses_unbiased_covariance_and_squared_distance():
    first = np.array([[-1.], [1.]])
    second = np.array([[-2.], [2.]])
    # Covariances2 and8, squared W2=(sqrt2-sqrt8)^2=2, not1 orsqrt2.
    assert gaussian_frechet_squared(first, second) == pytest.approx(2.)


def test_frechet_noncommuting_2d_covariance_closed_form():
    rng = np.random.default_rng(12)
    a, b = rng.normal(size=(7, 2)), rng.normal(size=(9, 2)) @ np.array([[2., .7], [.1, .5]])
    ca, cb = np.cov(a, rowvar=False), np.cov(b, rowvar=False)
    cross = np.sqrt(np.trace(ca @ cb) + 2 * np.sqrt(np.linalg.det(ca) * np.linalg.det(cb)))
    expected = np.sum((a.mean(0) - b.mean(0))**2) + np.trace(ca) + np.trace(cb) - 2 * cross
    assert gaussian_frechet_squared(a, b) == pytest.approx(expected)
    assert gaussian_frechet_squared(b, a) == pytest.approx(expected)


def test_frechet_singular_and_translation_cases():
    a = np.array([[0., 0.], [1., 1.], [2., 2.]])
    assert gaussian_frechet_squared(a, a) == pytest.approx(0., abs=1e-7)
    assert gaussian_frechet_squared(a + [1., 2.], a) == pytest.approx(5., abs=1e-7)
    assert gaussian_frechet_squared(np.ones((3, 2)), np.zeros((5, 2))) == pytest.approx(2.)


@pytest.mark.parametrize("a,b", [
    ([[1.]], [[1.], [2.]]), ([[1.], [2.]], [[1., 2.], [2., 3.]]),
    ([[1.], [np.nan]], [[1.], [2.]]), ([[True], [False]], [[0.], [1.]]),
])
def test_frechet_invalid_inputs(a, b):
    with pytest.raises(ValueError):
        gaussian_frechet_squared(a, b)


def test_ten_samples_are_per_example_and_directional():
    values = np.array([np.arange(10.), 100 + np.arange(10.)])
    low = ten_sample_statistics(values, lower_is_better=True)
    high = ten_sample_statistics(values, lower_is_better=False)
    assert np.array_equal(low["mean"], [4.5, 104.5])
    assert np.array_equal(low["best"], [0., 100.])
    assert np.array_equal(high["best"], [9., 109.])
    assert np.array_equal(low["variance"], [8.25, 8.25])


@pytest.mark.parametrize("values", [np.ones((2, 9)), np.ones((2, 11)), np.arange(10.), np.full((1, 10), np.nan)])
def test_ten_sample_protocol_rejects_wrong_shape(values):
    with pytest.raises(ValueError):
        ten_sample_statistics(values, lower_is_better=True)


def test_temporal_variance_is_not_variance_over_samples_or_features():
    time = np.broadcast_to(np.arange(12.)[None, None, :, None], (2, 10, 12, 3))
    assert temporal_variance(time, time_axis=2) == pytest.approx(143 / 12)
    assert temporal_variance(time, time_axis=1) == 0.
    static = np.broadcast_to(np.array([1., 100.])[None, None, None, :], (2, 10, 12, 2))
    assert temporal_variance(static, time_axis=2) == 0.


def test_trajectory_filter_no_imputation_and_paper_dimensions():
    values = np.ones((2, 10, 12, 2))
    valid = np.ones((2, 10, 12), dtype=bool)
    valid[0, 0, 4] = False
    values[0, 0, 4] = np.nan
    assert complete_trajectory_vectors(values, valid).shape == (19, 24)
    boxes = np.ones((3, 12, 4))
    assert complete_trajectory_vectors(boxes, np.ones((3, 12), bool)).shape == (3, 48)
    dense = np.ones((2, 12, 196))
    assert complete_trajectory_vectors(dense, np.ones((2, 12), bool)).shape == (2, 2352)
    with pytest.raises(ValueError):
        complete_trajectory_vectors(values, np.ones((2, 10, 12), bool))


def test_trajectory_filter_empty_and_invalid_masks():
    values = np.ones((2, 12, 2))
    assert complete_trajectory_vectors(values, np.zeros((2, 12), bool)).shape == (0, 24)
    with pytest.raises(ValueError):
        complete_trajectory_vectors(values, np.ones((2, 12)))
    with pytest.raises(ValueError):
        complete_trajectory_vectors(values[:, :11], np.ones((2, 11), bool))


@pytest.mark.parametrize("function", [citation_diagnostic, forecasting_diagnostic])
@pytest.mark.parametrize("device", ["cuda", "mps"])
def test_diagnostics_reject_accelerators_before_execution(function, device):
    with pytest.raises(ValueError):
        function(42, device=device)
