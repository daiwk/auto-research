"""Independent graph/matrix/ranking controls; no production-effect claim."""
import math

import pytest
import torch

from auto_research.reproductions import duoformer_components as duo
from auto_research.reproductions import rem_components as rem


@pytest.mark.parametrize("features,tasks,facets", [(1, 1, 1), (2, 3, 2), (3, 2, 3)])
@pytest.mark.parametrize("causal", [False, True])
def test_role_mask_exact_block_matrix(features, tasks, facets, causal):
    mask = duo.role_mask(features, tasks, facets, causal_hubs=causal)
    # Independent block-level enumeration of Eq11.
    size = features + tasks + tasks * facets
    for q in range(size):
        for k in range(size):
            if q < features:
                expected = k < features
            elif q < features + tasks:
                t = q - features
                expected = (features <= k < features + tasks and (not causal or k - features <= t))
                expected |= k >= features + tasks and (k - features - tasks) // facets == t
            else:
                t = (q - features - tasks) // facets
                expected = k < features or k == features + t
                expected |= k >= features + tasks and (k - features - tasks) // facets == t
            assert mask[q][k] is bool(expected)


@pytest.mark.parametrize("args", [(0, 1, 1), (1, 0, 1), (1, 1, 0), (True, 1, 1), (1, 2.0, 1)])
def test_bad_mask_counts(args):
    with pytest.raises(ValueError):
        duo.role_mask(*args)


def test_low_rank_formula_matches_torch_and_task_gates():
    x = torch.tensor([2., -1.], dtype=torch.float64)
    a = torch.tensor([[1., 2.], [3., -1.]], dtype=torch.float64)
    b = torch.tensor([[2., 0., 1.], [-1., 3., 2.]], dtype=torch.float64)
    gate = torch.tensor([.25, -.5], dtype=torch.float64)
    result = duo.low_rank_increment(x.tolist(), a.tolist(), b.tolist(), gate.tolist(), alpha=8.)
    assert result == pytest.approx((((x @ a) * gate) @ b * 4).tolist())
    negative = duo.low_rank_increment(x.tolist(), a.tolist(), b.tolist(), (-gate).tolist(), alpha=8.)
    assert negative == pytest.approx([-v for v in result])


@pytest.mark.parametrize("gate", [[1.01], [float("nan")], [True], []])
def test_low_rank_bad_gates(gate):
    with pytest.raises(ValueError):
        duo.low_rank_increment([1.], [[1.]], [[1.]], gate, alpha=1)


def test_cdgr_routes_use_previous_step_and_normalize_before_ema():
    prior = (((.8, 0.),), ((-.6, 0.),))
    gradients = (((3., 4.),), ((0., 2.),))
    coefficients, updated = duo.cdgr_step(prior, gradients, beta=.5, epsilon=1e-8)
    assert coefficients == duo.routing_coefficients(prior)
    assert updated[0][0] == pytest.approx((.4 + .5 * 3 / (5 + 1e-8), .5 * 4 / (5 + 1e-8)))
    assert prior == (((.8, 0.),), ((-.6, 0.),))
    opposite = tuple(tuple(tuple(-v for v in x) for x in t) for t in gradients)
    assert duo.cdgr_step(prior, opposite, beta=.5, epsilon=1e-8)[0] == coefficients


def test_leave_one_out_not_self_inclusive_and_zero_cosine_undefined():
    prior = (((1., 0.),), ((-.8, .2),), ((0., .5),))
    a = duo.routing_coefficients(prior)
    assert a[0][0][0] == pytest.approx(math.exp(-.8 / math.hypot(.8, .7) / .25))
    assert a[2][0][0] == 1.


def test_cancelling_or_zero_consensus_rejected():
    for state in ((((0., 0.),), ((1., 0.),)),
                  (((1., 0.),), ((-1., 0.),), ((0., 1.),))):
        with pytest.raises(ValueError, match="zero-norm"):
            duo.routing_coefficients(state)


@pytest.mark.parametrize("tau,rho", [(0, 1), (-1, 1), (.25, -1), (True, 1), (.25, float("inf"))])
def test_invalid_route_hyperparameters(tau, rho):
    with pytest.raises(ValueError):
        duo.routing_coefficients((((1.,),), ((-1.,),)), tau=tau, rho=rho)


@pytest.mark.parametrize("beta,epsilon", [(1, 1e-8), (-.1, 1e-8), (.5, 0), (.5, -1), (True, 1e-8)])
def test_invalid_ema_hyperparameters(beta, epsilon):
    with pytest.raises(ValueError):
        duo.ema_signatures((((1.,),), ((-1.,),)), (((1.,),), ((1.,),)), beta=beta, epsilon=epsilon)


def test_ema_stable_for_large_raw_gradients():
    x = (((1., 0.),), ((-1., 0.),))
    result = duo.ema_signatures(x, (((1e308, 1e308),), ((-1e308, 1e308),)), beta=0., epsilon=1e-8)
    assert result[0][0] == pytest.approx((2**-.5, 2**-.5))


@pytest.mark.parametrize("coefficient", [0., .1, 1., 2.])
def test_real_stop_gradient_forward_and_backward(coefficient):
    x = torch.tensor([2., -3.], dtype=torch.float64, requires_grad=True)
    y = duo.gradient_route(x, coefficient)
    assert torch.equal(y, x)
    (y * torch.tensor([4., 5.])).sum().backward()
    assert x.grad.tolist() == pytest.approx([4 * coefficient, 5 * coefficient])


@pytest.mark.parametrize("bad", [-1, True, float("nan"), float("inf")])
def test_bad_route_coefficient(bad):
    with pytest.raises(ValueError):
        duo.gradient_route(torch.tensor([1.]), bad)


def test_rem_occurrence_formula_and_no_duplicate_counting():
    assert rem.avf_ipf(99, 9, 9, 1) == pytest.approx(math.log(10) * math.log(5))
    products = {"a": [("k", "v"), ("k", "v")], "b": [("k", "other")]}
    assert rem.factor_scores([("k", "v")], products, ["a", "b"], policy=rem.Policy())["a"] == pytest.approx(math.log(1.5)**2)


@pytest.mark.parametrize("counts", [(0, 0, 1, 0), (2, 3, 1, 0), (2, 1, 0, 0), (2, 1, 2, 3), (True, 0, 1, 0)])
def test_rem_invalid_counts(counts):
    with pytest.raises(ValueError):
        rem.avf_ipf(*counts)


@pytest.mark.parametrize("pairs", ["kv", ["kv"], [{"k": "v", "a": "b"}], [("k",)], [("", "v")], [("k", True)]])
def test_rem_typed_pairs_only(pairs):
    with pytest.raises(ValueError):
        rem.attribute_pairs(pairs)


@pytest.mark.parametrize("kwargs", [{"multipliers": (("k", 6),)}, {"multipliers": (("k", -1),)},
    {"multipliers": (("k", 1), ("k", 2))}, {"order": ("vis", "vis")}, {"order": None},
    {"visual_granularity": 6}, {"attribute_granularity": True}])
def test_rem_policy_constraints(kwargs):
    with pytest.raises(ValueError):
        rem.Policy(**kwargs)


def test_lexicographic_keys_are_not_weighted_sums():
    p = {"a": -1e10, "b": 1e10, "c": 0.}
    v, a = {"a": 0, "b": 1, "c": 1}, {"a": 3, "b": 0, "c": 0}
    assert rem.hierarchical_rank(p, v, a, policy=rem.Policy()) == ("a", "b", "c")
    assert rem.hierarchical_rank(p, v, a, policy=rem.Policy(order=("attr", "vis"))) == ("b", "c", "a")
    assert rem.hierarchical_rank({"a": 1., "b": 1.}, {"a": 0, "b": 0}, {"a": 0, "b": 0}, policy=rem.Policy()) == ("a", "b")


@pytest.mark.parametrize("tiers", [{"a": True}, {"a": 4}, {"a": -1}, {"a": 1.0}, {"b": 0}])
def test_invalid_external_quantizer_output(tiers):
    with pytest.raises(ValueError):
        rem.hierarchical_rank({"a": .1}, tiers, {"a": 0}, policy=rem.Policy())


@pytest.mark.parametrize("module", [duo, rem])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostics_and_device_scope(module, seed):
    out = module.diagnostic(seed, device="cpu")
    assert all(value is True for value in out["checks"].values())
    assert all(math.isfinite(value) for value in out["metrics"].values())
    assert module.REQUIRES_GPU_VALIDATION is False
    with pytest.raises(ValueError, match="CPU-only"):
        module.diagnostic(seed, device="cuda")
