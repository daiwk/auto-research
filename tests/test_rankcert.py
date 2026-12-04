import math

import numpy as np
import pytest

from auto_research.agent_research import rankcert as rc


def test_cp_boundaries_and_exact_interior():
    lo, hi = rc.clopper_pearson(0, 10)
    assert lo == 0
    assert hi == pytest.approx(1 - .025 ** .1)
    lo, hi = rc.clopper_pearson(10, 10)
    assert hi == 1
    assert lo == pytest.approx(.025 ** .1)
    lo, hi = rc.clopper_pearson(5, 10)
    assert lo == pytest.approx(.18708602844739852)
    assert hi == pytest.approx(.8129139715526015)


@pytest.mark.parametrize("k,n,delta", [(-1, 10, .05), (11, 10, .05), (0, 0, .05),
                                             (1., 10, .05), (True, 10, .05), (1, 10, 0)])
def test_cp_rejects_invalid_audit(k, n, delta):
    with pytest.raises(ValueError):
        rc.clopper_pearson(k, n, delta=delta)


def test_exact_envelopes_and_negative_floor():
    y = [[1, 0], [1, 0]]
    f, g = rc.clean_envelopes(y, [.1, .2], [.3, .4], contamination=.05, failure_credit=.25)
    np.testing.assert_allclose(f, [[.65, -.05], [.55, -.05]])
    np.testing.assert_allclose(g, [[.9, .25], [.8, .25]])


@pytest.mark.parametrize("kwargs", [{"fp_lower": .4, "fp_upper": .3},
                                     {"fp_lower": 0, "fp_upper": 1.1},
                                     {"fp_lower": 0, "fp_upper": 0, "contamination": -.1},
                                     {"fp_lower": 0, "fp_upper": 0, "failure_credit": float("nan")}])
def test_envelope_invalid_budgets(kwargs):
    with pytest.raises(ValueError):
        rc.clean_envelopes([[1, 0]], **kwargs)


def test_nonbinary_outcomes_not_semantic_labels():
    with pytest.raises(ValueError):
        rc.clean_envelopes([[1, 2]], 0, 0)


def test_hoeffding_bonferroni_uses_full_declared_range():
    f = np.array([[.6] * 100, [.2] * 100])
    g = f + .1
    actual = rc.simultaneous_intervals(f, g, alpha=.05, floor_lower=-.2)
    radius = math.sqrt(math.log(4 / .05) / 200)
    np.testing.assert_allclose(actual[:, 0], np.maximum(0, f.mean(1) - 1.2 * radius))
    np.testing.assert_allclose(actual[:, 1], g.mean(1) + radius)
    with pytest.raises(ValueError):
        rc.simultaneous_intervals(f, g, floor_lower=.7)


def test_audit_and_contamination_widen_only_appropriate_endpoint():
    y = np.array([[1] * 900 + [0] * 100])
    f, g = rc.clean_envelopes(y, .1, .2, contamination=.02)
    f2, g2 = rc.clean_envelopes(y, .2, .3, contamination=.04)
    assert np.all(f2 <= f)
    assert np.all(g2 <= g)
    _, credited = rc.clean_envelopes(y, .1, .2, failure_credit=.5)
    assert np.all(credited >= g)


def test_strict_partial_order_ranks_and_topk():
    result = rc.certified_order([[.8, .9], [.4, .6], [.1, .2]], top_k=1)
    np.testing.assert_array_equal(result["rank_min"], [1, 2, 3])
    np.testing.assert_array_equal(result["rank_max"], [1, 2, 3])
    np.testing.assert_array_equal(result["top_k_in"], [True, False, False])
    np.testing.assert_array_equal(result["top_k_out"], [False, True, True])
    tied = rc.certified_order([[.4, .6], [.6, .8]])
    assert not tied["dominance"].any()
    np.testing.assert_array_equal(tied["rank_min"], [1, 1])
    np.testing.assert_array_equal(tied["rank_max"], [2, 2])


def test_fixed_predictable_betting_matches_product():
    x = np.array([1., .8, 0.])
    expected = np.log(1 + .5 / (.5 - (-.2)) * (x - .5)).sum()
    assert rc.betting_log_evalue(x, threshold=.5, lower=-.2, upper=1) == pytest.approx(expected)
    reflected = np.log(1 + (.5 - x)).sum()
    assert rc.betting_log_evalue(x, threshold=.5, lower=0, upper=1, direction="below") == pytest.approx(reflected)


def test_reflected_null_capital_has_mean_at_most_one():
    # Enumerate independent Bernoulli units at the null boundary, not a model run.
    from itertools import product

    wealths = [math.exp(rc.betting_log_evalue(row, threshold=.5, lower=0, upper=1,
                                             direction="below")) for row in product((0, 1), repeat=6)]
    assert np.mean(wealths) == pytest.approx(1)


def test_ebh_largest_passing_k_and_overflow_safe_logs():
    assert rc.e_bh(np.log([30., 25., 1.])) == (0, 1)
    assert rc.e_bh(np.log([1., 1., 1.])) == ()
    assert rc.e_bh([10000., -np.inf]) == (0,)
    with pytest.raises(ValueError):
        rc.e_bh([np.inf])


def test_assumptions_fail_closed_and_no_go_is_a1_free():
    y = np.array([[1] * 950 + [0] * 50, [1] * 50 + [0] * 950])
    kwargs = dict(ceiling_valid=True, sequential_mean_valid=True)
    positive = rc.certify(y, 0, .05, a1_upper_valid=True, **kwargs)
    no_a1 = rc.certify(y, 0, .05, **kwargs)
    assert positive["admit"] == (0,)
    assert no_a1["admit"] == () and not no_a1["admit_enabled"]
    assert no_a1["no_go"] == positive["no_go"] == (1,)
    assert not no_a1["dominance"].any()
    assert rc.certify(y, 0, .05)["no_go"] == ()
    default = rc.certify(y, 0, .05)
    np.testing.assert_array_equal(default["intervals"], [[0, 1], [0, 1]])


def test_cluster_means_are_equal_unit_weighted_and_require_prespecification():
    x = [[0, 0, 0, 1, 1]]
    grouped = rc.cluster_means(x, [0, 0, 0, 1, 1], prespecified=True)
    np.testing.assert_allclose(grouped, [[0, 1]])
    assert grouped.mean() != np.mean(x)  # Unequal cluster sizes change weighting.
    with pytest.raises(ValueError):
        rc.cluster_means(x, [0, 0, 0, 1, 1])


def test_cluster_gate_counts_clusters_not_instances():
    y = np.zeros((2, 100))
    result = rc.certify(y, 0, 0, ceiling_valid=True, sequential_mean_valid=True,
                        cluster_ids=np.repeat(np.arange(5), 20), clusters_prespecified=True)
    assert result["betting_units"] == 5
    # Five zero-valued clusters have wealth1.5**5 < 2/(.1*2), so no certificate.
    assert not result["no_go"]


@pytest.mark.parametrize("device", ["cuda", "mps", "gpu"])
def test_cpu_only_device_contract(device):
    with pytest.raises(ValueError):
        rc.diagnostic(42, device=device)


def test_l1_diagnostic_schema_and_checks():
    result = rc.diagnostic(42)
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"] is True
    assert result["seed"] == 42 and result["device"] == "cpu"
    assert result["formal_comparison"] is False
    assert result["promotion_eligible"] is False
    assert result["requires_gpu_validation"] is False
    assert all(result["checks"].values())
    assert all(math.isfinite(v) for v in result["metrics"].values())
