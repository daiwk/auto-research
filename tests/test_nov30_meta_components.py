"""Independent numerical references; no model capability measurements."""
import inspect
import math

import numpy as np
import pytest

from auto_research.foundation_models import universal_scaling as u
from auto_research.multimodal import sears as s


def curve(c, horizon, *, t0=0., l0=1.):
    steps = np.linspace(0, horizon, 101)
    phi = 2 - (steps - t0) / (horizon - t0)
    return u.CurveRun(c, tuple(steps), tuple(l0 + phi * (2 + c**(-.5) - l0)))


def fitted():
    return u.fit_curves([curve(1, 100), curve(4, 200), curve(16, 400)],
                        x_grid=np.linspace(0, 1, 21), time_offsets=[0], value_offsets=[1], beta_grid=[-.7, -.5, -.3])


def test_usl_closed_form_projection_matches_independent_stacked_lstsq():
    runs = [curve(c, 100 * math.sqrt(c)) for c in [1, 4, 16]]
    x = np.linspace(0, 1, 21)
    model = fitted()
    _, y, f = u.normalize_curves(runs, x, time_offset=0, value_offset=1)
    phi = f.mean(axis=0)
    # Independent weighted stacked regression of y-(1-phi)*offset.
    weights = np.full(21, .05)
    weights[[0, -1]] /= 2
    design, response = [], []
    for run, row in zip(runs, y):
        z = (run.compute / model.compute_reference)**(-.5)
        for p, obs, w in zip(phi, row, weights):
            design.append([p * math.sqrt(w), p * z * math.sqrt(w)])
            response.append((obs - (1 - p)) * math.sqrt(w))
    floor, amplitude = np.linalg.lstsq(design, response, rcond=None)[0]
    assert model.floor == pytest.approx(floor)
    assert model.amplitude == pytest.approx(amplitude)
    assert model.beta == -.5
    assert np.allclose(model.predict(64, 800, [0, 400, 800]), [3.25, 2.6875, 2.125])


def test_usl_pairwise_and_profiled_collapse_objectives_differ_by_n_squared():
    runs = [curve(1, 100), curve(4, 200, l0=.8), curve(16, 400, l0=1.2)]
    x = np.linspace(.1, 1, 19)
    _, _, f = u.normalize_curves(runs, x, time_offset=10, value_offset=.5)
    dx = np.diff(x)
    integrate = lambda y: np.sum((y[1:] + y[:-1]) * dx / 2)
    pairwise = sum(integrate((f[i] - f[j])**2) for i in range(3) for j in range(i))
    profiled = sum(integrate((row - f.mean(axis=0))**2) for row in f) / 3
    assert pairwise == pytest.approx(9 * profiled)


def test_usl_prediction_cannot_accept_test_values_and_selection_uses_validation():
    model = fitted()
    bad = u.Forecast(model.time_offset, model.value_offset, model.floor + 1, model.amplitude,
                     model.beta, model.compute_reference, model.x_grid, model.trajectory,
                     model.collapse_objective, model.fit_objective)
    validation = [curve(64, 800)]
    selected, errors = u.select_forecast([bad, model], validation)
    assert selected is model and errors[1] < errors[0]
    assert set(inspect.signature(model.predict).parameters) == {"compute", "horizon", "steps"}
    assert "test" not in inspect.signature(u.select_forecast).parameters


def test_usl_hyperparameter_scaling_preserves_timescale():
    lr, wd = u.scaled_hyperparameters(400, reference_horizon=100, learning_rate=.2, weight_decay=.4)
    assert (lr, wd) == pytest.approx((.1, .2))
    assert lr * wd * 400 == pytest.approx(.2 * .4 * 100)


@pytest.mark.parametrize("kwargs", [dict(time_offset=-1, value_offset=1), dict(time_offset=100, value_offset=1),
    dict(time_offset=0, value_offset=3), dict(time_offset=True, value_offset=1),
    dict(time_offset=float("nan"), value_offset=1)])
def test_usl_bad_offsets_rejected(kwargs):
    with pytest.raises(ValueError):
        u.normalize_curves([curve(1, 100)], [0, .5, 1], **kwargs)


@pytest.mark.parametrize("run", [u.CurveRun(0, (0, 1), (1, 2)), u.CurveRun(True, (0, 1), (1, 2)),
    u.CurveRun(1, (0, 0), (1, 2)), u.CurveRun(1, (0, 1), (float("nan"), 2)),
    u.CurveRun(1, (0, 1), (1,)), u.CurveRun(1, (False, True), (1, 2))])
def test_usl_invalid_curves_rejected(run):
    with pytest.raises(ValueError):
        run.arrays()


@pytest.mark.parametrize("grid", [[1, .5, 0], [0, .5, .9], [0, float("inf"), 1], [True]])
def test_usl_invalid_normalized_grids_rejected(grid):
    with pytest.raises(ValueError):
        u.normalize_curves([curve(1, 100)], grid, time_offset=0, value_offset=1)


@pytest.mark.parametrize("steps", [[-1], [101], [float("nan")]])
def test_usl_no_prediction_extrapolation_outside_time_support(steps):
    with pytest.raises(ValueError):
        fitted().predict(2, 100, steps)


def test_usl_degenerate_compute_and_beta_rejected():
    kwargs = dict(x_grid=[0, 1], time_offsets=[0], value_offsets=[1], beta_grid=[-.5])
    with pytest.raises(ValueError):
        u.fit_curves([curve(1, 100)] * 3, **kwargs)
    with pytest.raises(ValueError):
        u.fit_curves([curve(c, 100) for c in [1, 2, 3]], **{**kwargs, "beta_grid": [0]})


def test_sears_prototype_is_normalize_mean_not_mean_normalized_features():
    x = [[10, 0], [0, 1]]
    p = s.prototype(x)
    assert np.allclose(p, np.array([10, 1]) / np.sqrt(101))
    assert not np.allclose(p, s.prototype([[1, 0], [0, 1]]))


def test_sears_allocates_via_nearest_identity_and_keeps_distinct_prototypes():
    assert s.allocate([1., 0], [], []) == 1
    # Identity 3 has root 1; root 1 must be reused, not identity 3 or argmax index.
    assert s.allocate([1., 0], [[0., 1], [0., -1], [1., 0]], [1, 2, 1], threshold=1.) == 1
    assert s.allocate([1., 0], [[0., 1]], [1], threshold=.95) == 2
    assert s.allocate([1., 0], [[1., 0], [1., 0]], [1, 2], threshold=1.) == 1


def test_sears_identity_softmax_then_root_sum_not_softmax_root_max():
    roots, root, identity = s.root_probabilities([1, 0], [[1, 0], [1, 0], [0, 1]], [1, 1, 3], temperature=1)
    assert roots == (1, 3)
    assert root == pytest.approx([2 * math.e / (2 * math.e + 1), 1 / (2 * math.e + 1)])
    assert root[0] == pytest.approx(identity[:2].sum())
    assert root[0] != pytest.approx(math.e / (math.e + 1))
    # Mix nonlinear projector outputs, not parameters.
    output_mix = s.mix_outputs([.5, .5], [np.array([[0.]]), np.array([[4.]])])
    assert output_mix.item() == 2. and output_mix.item() != ((0 + 2) / 2)**2


def test_sears_lower_median_and_equal_module_center_match_independent_reference():
    old = [np.zeros((2, 2)), np.zeros((2, 3))]
    new = [np.array([[1., 2.], [3., 4.]]), np.array([[1., 1., 2.], [2., 3., 5.]])]
    results, kappa = s.synthesize(old, new, ranks=[2, 2], epsilon=1e-12)
    # lower medians of [1,4,9,16] and [1,1,4,4,9,25] are 4 and 4.
    ratios = [4 / 7.5, 4 / (44 / 6)]
    assert kappa == pytest.approx(sum(ratios) / 2)
    assert kappa != pytest.approx(np.median(np.concatenate([n.ravel()**2 for n in new])) /
                                 np.mean(np.concatenate([n.ravel()**2 for n in new])))
    for o, n, result in zip(old, new, results):
        z = (n - o)**2
        amp = (np.abs(n) + 1e-12)**2 / ((np.abs(o) + 1e-12)**2 + (np.abs(n) + 1e-12)**2 + 1e-12)
        confidence = z / (z + 4 / kappa + 1e-12)
        assert np.allclose(result.coefficient, confidence * amp)
        assert np.allclose(result.target, o + amp * confidence * (n - o))


def test_sears_scale_invariance_of_calibration_and_zero_median_module_when_others_active():
    old = [np.zeros((2, 2)), np.zeros((2, 2))]
    new = [np.array([[1., 2], [3, 4]]), np.array([[0., 0], [0, 1]])]
    results, kappa = s.synthesize(old, new, ranks=[2, 2])
    _, rescaled = s.synthesize(old, [new[0] * 100, new[1]], ranks=[2, 2])
    assert kappa == pytest.approx(rescaled)
    assert results[1].confidence[1, 1] > .999
    assert results[1].confidence[0, 0] == 0
    assert results[1].target[1, 1] > .99  # not skipped just because its median is zero


def test_sears_empty_positive_set_preserves_exact_stored_factors():
    a = np.array([[1., 0.]])
    b = np.array([[2.], [0.]])
    # Only one entry changes => lower median of squared changes is zero.
    new_b = np.array([[3.], [0.]])
    (result,), kappa = s.synthesize_lora([(a, b)], [(a, new_b)], scales=[.3])
    assert kappa is None
    assert np.array_equal(result.a, a) and np.array_equal(result.b, b)
    assert np.array_equal(result.restored, .3 * b @ a)


def test_sears_gauge_invariance_execution_scale_and_optimal_rank_residual():
    rng = np.random.default_rng(9)
    a, b, na, nb = rng.normal(size=(2, 5)), rng.normal(size=(4, 2)), rng.normal(size=(2, 5)), rng.normal(size=(4, 2))
    change_basis = np.array([[2., 1], [0, .5]])
    (r,), _ = s.synthesize_lora([(a, b)], [(na, nb)], scales=[.7])
    (g,), _ = s.synthesize_lora([(np.linalg.solve(change_basis, a), b @ change_basis)],
                              [(np.linalg.solve(change_basis, na), nb @ change_basis)], scales=[.7])
    assert np.allclose(r.target, g.target)
    assert np.allclose(r.coefficient, g.coefficient)
    assert np.allclose(s.effective_lora(r.a, r.b, scale=.7), r.restored)
    singular = np.linalg.svd(r.target, compute_uv=False)
    assert np.linalg.norm(r.restored - r.target)**2 == pytest.approx(sum(singular[2:]**2))
    old, new = s.effective_lora(a, b, scale=.7), s.effective_lora(na, nb, scale=.7)
    objective = lambda m: .5 * np.sum((1-r.coefficient)*(m-old)**2 + r.coefficient*(m-new)**2)
    assert objective(r.restored) <= objective(old) + 1e-12
    assert np.linalg.norm(r.coefficient*(new-old)) <= np.linalg.norm(r.amplitude_share*(new-old)) + 1e-12


@pytest.mark.parametrize("features", [[], [[0, 0]], [[True, False]], [[float("nan"), 1]], [[1+1j, 2]]])
def test_sears_bad_features_rejected(features):
    with pytest.raises(ValueError):
        s.prototype(features)


@pytest.mark.parametrize("kwargs", [dict(temperature=0), dict(temperature=True), dict(temperature=float("inf")),
    dict(temperature=1e-320)])
def test_sears_bad_routing_temperature_rejected(kwargs):
    with pytest.raises(ValueError):
        s.root_probabilities([1, 0], [[1, 0]], [1], **kwargs)


@pytest.mark.parametrize("kwargs", [dict(ranks=[0]), dict(ranks=[True]), dict(ranks=[1.]),
    dict(ranks=[]), dict(ranks=[1], scales=[0]), dict(ranks=[1], epsilon=0)])
def test_sears_bad_synthesis_settings_rejected(kwargs):
    with pytest.raises(ValueError):
        s.synthesize([np.ones((2, 2))], [2*np.ones((2, 2))], **kwargs)


def test_sears_nonfinite_and_input_shape_failures():
    with pytest.raises(ValueError):
        s.synthesize([np.zeros((2, 2))], [np.full((2, 2), 1e300)], ranks=[1])
    with pytest.raises(ValueError):
        s.synthesize([np.zeros((2, 2))], [np.zeros((3, 2))], ranks=[1])
    with pytest.raises(ValueError):
        s.effective_lora([[1, 2]], [[1, 2]])
    with pytest.raises(ValueError):
        s.mix_outputs([.4, .4], [np.eye(2), np.eye(2)])


@pytest.mark.parametrize("module", [u, s])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_contract(module, seed):
    result = module.diagnostic(seed, device="cpu")
    assert result["seed"] == seed and result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism" and result["diagnostic_only"] is True
    assert result["checks"] and all(type(v) is bool and v for v in result["checks"].values())
    assert all(isinstance(v, (int, float)) and math.isfinite(v) for v in result["metrics"].values())
    assert module.REQUIRES_GPU_VALIDATION is False


@pytest.mark.parametrize("module", [u, s])
@pytest.mark.parametrize("seed,device", [(-1, "cpu"), (True, "cpu"), (42., "cpu"), (2**32, "cpu"),
    (42, "cuda"), (42, "cuda:0"), (42, "mps")])
def test_diagnostic_rejects_invalid_seed_or_non_cpu(module, seed, device):
    with pytest.raises(ValueError):
        module.diagnostic(seed, device)
