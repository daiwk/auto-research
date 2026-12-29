"""Independent checks of SourceKV calibration, optimal routing and incremental retrieval."""

from itertools import combinations

import numpy as np
import pytest
from scipy.special import softmax

from auto_research.foundation_models import sourcekv as sk


def test_calibration_matches_independent_causal_window_reference():
    rng = np.random.default_rng(16)
    q = rng.normal(size=(2, 2, 2, 3, 2, 4))
    k, v = rng.normal(size=(2, 2, 2, 2, 7, 4))
    actual = sk.calibration_mse(q, k, v, budget=3)
    expected = np.zeros((4, 4))
    for sample in range(2):
        scores = np.zeros((4, 7))
        queries = q[sample].reshape(4, 3, 2, 4)
        keys = k[sample].reshape(4, 7, 4)
        values = v[sample].reshape(4, 7, 4)
        for t, groups in enumerate(queries):
            for end, group in enumerate(groups, 5):
                for query in group:
                    scores[t, :end] += softmax(keys[t, :end] @ query / 2) / 2
        # Only one observation can see the last position, two can see the penultimate.
        scores /= [3, 3, 3, 3, 3, 2, 1]
        selected = np.argsort(-scores, axis=1)[:, :3]
        for t in range(4):
            for w, group in enumerate(queries[t]):
                for query in group:
                    outputs = []
                    for pos in selected:
                        idx = pos[pos <= 4 + w]
                        outputs.append(softmax(keys[t, idx] @ query / 2) @ values[t, idx])
                    expected[t] += np.mean((outputs - outputs[t]) ** 2, axis=-1) / 12
    expected[:2, 2:] = np.inf
    np.testing.assert_allclose(actual, expected, atol=1e-14)
    assert np.isfinite(actual[1, 0]) and actual[1, 0] > 0


@pytest.mark.parametrize("count,cap", [(1, 1), (3, 1), (3, 2), (5, 2), (9, 3)])
def test_segmented_minimax_matches_all_legal_source_sets(count, cap):
    rng = np.random.default_rng(13)
    q = rng.normal(size=(1, 3, 3, 2, 2, 3))
    k, v = rng.normal(size=(2, 1, 3, 3, 8, 3))
    errors = sk.calibration_mse(q, k, v, budget=3)
    plan = sk.calibrate(q, k, v, budget=3, source_count=count, layer_cap=cap)
    legal = {}
    for sources in combinations(range(9), count):
        counts = np.bincount(np.array(sources) // 3)
        if not counts[0] or max(counts) > cap:
            continue
        routes = []
        for t in range(9):
            start = max(s // 3 for s in sources if s // 3 <= t // 3)
            candidates = [s for s in sources if s // 3 == start]
            routes.append(min(candidates, key=lambda s: errors[t, s]))
        legal[sources] = tuple(routes)
    assert plan.routes == legal[plan.sources]
    assert plan.worst_mse == min(errors[np.arange(9), r].max() for r in legal.values())
    assert plan.worst_mse == errors[np.arange(9), plan.routes].max()


def test_only_source_scores_history_and_targets_keep_their_own_kv(monkeypatch):
    # One source, two layers, radically different target keys and values.
    plan = sk.Routing(1, 2, (0,), (0, 0), 0.0)
    q = np.ones((2, 1, 1, 1))
    k = np.array([[1, 3, 2, 4], [9, 1, 4, 2]], dtype=float).reshape(2, 1, 4, 1)
    v = np.array([[5, 6, 7, 8], [20, 21, 22, 23]], dtype=float).reshape(2, 1, 4, 1)
    scored = []
    original = sk._top_positions

    def spy(query, keys, budget):
        scored.append(keys[:, 0].tolist())
        return original(query, keys, budget)

    monkeypatch.setattr(sk, "_top_positions", spy)
    _, first = sk.decode(plan, q, k[:, :, :3], v[:, :, :3])
    # Retained values must come from the compact cache, even if backing reads fail.
    v[:, :, 1] = np.nan
    out, second = sk.decode(plan, q, k, v, previous=first)
    assert scored == [[1, 3, 2], [1, 3, 2, 4]]
    assert (first.fetched, second.fetched) == (4, 2)
    np.testing.assert_array_equal(second.positions[:, 0], [[3, 1], [3, 1]])
    np.testing.assert_array_equal(second.values[:, 0, :, 0], [[8, 6], [23, 21]])
    np.testing.assert_allclose(out.ravel(), [softmax([4, 3]) @ [8, 6], softmax([2, 1]) @ [23, 21]])
    with pytest.raises(ValueError, match="preceding"):
        sk.decode(plan, q, k, v, previous=second)


def test_bad_budgets_and_empty_causal_support_rejected():
    q = np.ones((1, 1, 1, 2, 1, 1))
    k = np.array([0.0, 0.0, 8.0]).reshape(1, 1, 1, 3, 1)
    with pytest.raises(ValueError, match="fully masked"):
        sk.calibration_mse(q, k, k, budget=1)
    with pytest.raises(ValueError, match="budget"):
        sk.calibration_mse(q, k, k, budget=4)
    with pytest.raises(ValueError, match="source_count"):
        sk.calibrate(q, k, k, budget=2, source_count=2, layer_cap=1)
    with pytest.raises(ValueError, match="layer_cap"):
        sk.calibrate(q, k, k, budget=2, source_count=1, layer_cap=0)
    with pytest.raises(ValueError, match="CPU"):
        sk.diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    result = sk.diagnostic(seed)
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"
    assert result["seed"] == seed and result["device"] == "cpu"
    assert all(check is True for check in result["checks"].values())
    assert all(type(v) in (float, int) and np.isfinite(v) for v in result["metrics"].values())


def test_half_precision_is_promoted_before_both_attention_products():
    x = np.full((1, 1, 1, 1), 300, dtype=np.float16)
    plan = sk.calibrate(
        x[None, :, :, :, None], x[None], x[None], budget=1, source_count=1, layer_cap=1
    )
    out, cache = sk.decode(plan, x, x, x)
    assert plan.worst_mse == 0
    assert out.item() == 300 and cache.values.dtype == np.float16


def test_bad_source_key_rejected_even_when_ranked_last_and_bad_mse_never_reaches_dp():
    plan = sk.Routing(1, 1, (0,), (0,), 0.0)
    q = np.ones((1, 1, 1, 1))
    k = np.array([0.0, np.nan]).reshape(1, 1, 2, 1)
    v = np.array([3.0, 4.0]).reshape(1, 1, 2, 1)
    with pytest.raises(ValueError, match="source keys"):
        sk.decode(plan, q, k, v)
    with pytest.raises(ValueError, match="finite"):
        sk.calibrate(
            q[None, :, :, :, None], k[None], v[None], budget=1, source_count=1, layer_cap=1
        )
    # Two heads choose opposite positions. All inputs are finite but the MSE overflows.
    queries = np.ones((1, 1, 2, 1, 1, 1))
    keys = np.array([1.0, 0.0, 0.0, 1.0]).reshape(1, 1, 2, 2, 1)
    with pytest.raises(ValueError, match="MSE"):
        sk.calibrate(queries, keys, keys * 1e250, budget=1, source_count=1, layer_cap=1)
