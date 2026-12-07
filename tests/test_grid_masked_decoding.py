import numpy as np
import pytest

from auto_research.foundation_models.grid_masked_decoding import (
    diagnostic,
    grid_coupling,
    select_grid_positions,
)

CHAIN = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=float)
SETTINGS = dict(block_size=3, high=0.9, low=0.5, q0=0.3, delta=0.2)


def test_indirect_dependency_uses_the_series_path():
    expected = [[0, 0.75, 0.375], [0.75, 0, 0.75], [0.375, 0.75, 0]]
    np.testing.assert_allclose(grid_coupling(CHAIN), expected)


def test_grounded_computation_agrees_with_pseudoinverse_after_denoising():
    attention = np.array([[0, 4, 1, 2], [4, 0, 3, 1], [1, 3, 0, 5], [2, 1, 5, 0]], dtype=float)
    degrees = attention.sum(axis=1)
    denoised = np.maximum(attention - np.outer(degrees, degrees) / degrees.sum(), 0)
    inverse = np.linalg.pinv(np.diag(denoised.sum(axis=1)) - denoised, hermitian=True)
    diagonal = np.diag(inverse)
    resistance = diagonal[:, None] + diagonal[None, :] - 2 * inverse
    np.fill_diagonal(resistance, np.inf)
    np.testing.assert_allclose(grid_coupling(attention), 1 / (resistance * denoised.sum() / len(denoised)))


def test_disconnected_components_use_global_reference_degree_and_ignore_loops():
    attention = np.diag([70, 80, 90, 100])
    attention[0, 1] = attention[1, 0] = 2
    attention[2, 3] = attention[3, 2] = 1
    coupling = grid_coupling(attention)
    np.testing.assert_allclose([coupling[0, 1], coupling[2, 3]], [16 / 13, 10 / 13])
    assert (coupling[:2, 2:] == 0).all()
    assert (np.diag(coupling) == 0).all()


def test_directions_are_averaged_and_uniform_scale_cancels():
    asymmetric = np.triu(CHAIN)
    for scale in (1e-250, 1, 1e250):
        np.testing.assert_allclose(grid_coupling(asymmetric * scale), grid_coupling(CHAIN))
    np.testing.assert_array_equal(asymmetric, np.triu(CHAIN))


@pytest.mark.parametrize("size", [1, 3])
def test_edgeless_graph_uses_zero_coupling(size):
    np.testing.assert_array_equal(grid_coupling(np.eye(size)), np.zeros((size, size)))


def test_lower_confidence_stage_skips_indirect_conflict():
    assert select_grid_positions(CHAIN, [0.8, 0.55, 0.73], **SETTINGS) == (0,)


def test_high_confidence_positions_never_filter_lower_stage():
    assert select_grid_positions(CHAIN, [0.9, 0.6, 0.95], **SETTINGS) == (2, 0, 1)


def test_coupling_threshold_equal_pair_is_eligible():
    settings = SETTINGS | {"q0": grid_coupling(CHAIN)[0, 2]}
    assert select_grid_positions(CHAIN, [0.8, 0.5, 0.73], **settings) == (0, 2)


def test_threshold_relaxes_when_fewer_positions_remain_and_ties_are_stable():
    settings = SETTINGS | {"block_size": 6}
    assert select_grid_positions(CHAIN, [0.8, 0.55, 0.8], **settings) == (0, 2)
    assert select_grid_positions(CHAIN, [0.8, 0.55, 0.8], **SETTINGS) == (0,)


def test_fallback_selects_maximum_below_floor():
    assert select_grid_positions(CHAIN, [0.3, 0.4, 0.4], **SETTINGS) == (1,)


@pytest.mark.parametrize("attention", [[], [[1, 2]], [[-1]], [[np.nan]], [[np.inf]]])
def test_rejects_invalid_attention(attention):
    with pytest.raises(ValueError):
        grid_coupling(attention)


@pytest.mark.parametrize("confidence", [[], [0.7], [0.7, np.nan, 0.2], [0.7, -0.1, 0.2]])
def test_rejects_invalid_confidence(confidence):
    with pytest.raises(ValueError):
        select_grid_positions(CHAIN, confidence, **SETTINGS)


@pytest.mark.parametrize("overrides", [{"low": 1.1}, {"block_size": 2}, {"q0": np.inf}, {"delta": -1}])
def test_rejects_invalid_settings(overrides):
    with pytest.raises(ValueError):
        select_grid_positions(CHAIN, [0.7, 0.6, 0.5], **(SETTINGS | overrides))


def test_diagnostic_contract_has_no_formal_comparison_or_promotion():
    result = diagnostic()
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["device"] == "cpu"
    assert result["diagnostic_only"]
    assert not result["formal_comparison"]
    assert not result["promotion_eligible"]
    assert all(result["checks"].values())
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(device="cuda")
