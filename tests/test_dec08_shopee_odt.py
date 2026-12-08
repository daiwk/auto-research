import numpy as np
import pytest

from auto_research.reproductions.shopee_odt_components import (
    append_selected_context,
    diagnostic,
    odt_context_attention,
)


def test_eq8_context_renormalization_excludes_candidate():
    # Raw logits are log(2) and 0 for the context. Candidate self logit would
    # be log(6), but its mass is absent and the context is renormalized.
    query = [[[1.0]]]
    keys = [[[np.log(2.0)], [0.0]]]
    values = [[[3.0], [6.0]]]
    np.testing.assert_allclose(odt_context_attention(query, keys, values), [[[4.0]]])
    assert 4.0 != (2 * 3 + 6) / 9


def test_normalizes_every_head_and_candidate_independently():
    query = [[[0.0, 0.0], [2.0, 0.0]], [[0.0, 0.0], [0.0, 2.0]]]
    keys = [[[1.0, 0.0], [0.0, 0.0]], [[0.0, 1.0], [0.0, 0.0]]]
    values = [[[2.0, 0.0], [0.0, 0.0]], [[0.0, 8.0], [0.0, 0.0]]]
    mass = 1 / (1 + np.exp(-np.sqrt(2.0)))
    np.testing.assert_allclose(
        odt_context_attention(query, keys, values),
        [[[1.0, 0.0], [2 * mass, 0.0]], [[0.0, 4.0], [0.0, 8 * mass]]],
    )


def test_empty_context_zero_and_first_selected_token_visible_next_round():
    empty = np.zeros((1, 0, 2))
    queries = [[[1.0, -1.0], [2.0, -2.0]]]
    np.testing.assert_array_equal(odt_context_attention(queries, empty, empty), np.zeros((1, 2, 2)))
    keys, values = append_selected_context(empty, empty, [[3.0, 4.0]], [[2.0, -5.0]])
    np.testing.assert_array_equal(keys, [[[3.0, 4.0]]])
    np.testing.assert_array_equal(odt_context_attention(queries, keys, values), [[[2.0, -5.0], [2.0, -5.0]]])
    assert empty.shape == (1, 0, 2)


def test_empty_candidate_pool_and_large_logit_are_well_defined():
    keys = [[[1000.0], [-1000.0]]]
    values = [[[2.0], [3.0]]]
    assert odt_context_attention(np.empty((1, 0, 1)), keys, values).shape == (1, 0, 1)
    np.testing.assert_allclose(odt_context_attention([[[1.0]]], keys, values), [[[2.0]]])


@pytest.mark.parametrize("query", [[[1.0]], [[[0.0, 1.0]]], [[[np.nan]]], [[[1e308]]]])
def test_rejects_invalid_shapes_values_and_overflow(query):
    with pytest.raises(ValueError):
        odt_context_attention(query, [[[2.0]]], [[[3.0]]])


def test_rejects_multi_token_append_and_mismatched_kv():
    with pytest.raises(ValueError, match="selected"):
        append_selected_context([[[0.0]]], [[[0.0]]], [[[1.0], [2.0]]], [[3.0]])
    with pytest.raises(ValueError, match="context"):
        odt_context_attention([[[1.0]]], [[[0.0]]], [[[1.0], [2.0]]])


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_contract(seed):
    result = diagnostic(seed, device="cpu")
    assert result["seed"] == seed
    assert result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"]
    assert all(result["checks"].values())
    assert all(np.isfinite(value) for value in result["metrics"].values())


def test_non_cpu_device_rejected():
    with pytest.raises(ValueError, match="only cpu"):
        diagnostic(42, device="cuda")
