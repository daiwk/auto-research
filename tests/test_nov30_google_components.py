"""Independent numerical/negative controls; no evaluated-model results."""
import itertools
import math

import numpy as np
import pytest

from auto_research.foundation_models import fisher_allocation as f
from auto_research.foundation_models import memryoshka as m


def test_gaussian_interval_means_and_analytic_gains():
    assert m.interval_mean(0, 0) == 0
    assert m.interval_mean(0, 1) == pytest.approx(-math.sqrt(2 / math.pi))
    assert m.interval_mean(1, 1) == pytest.approx(math.sqrt(2 / math.pi))
    gains = m.bit_plane_gains()
    assert gains[0] == pytest.approx(2 / math.pi)
    assert gains[:4] == pytest.approx([.6366, .2007, .1164, .0341], abs=5e-5)
    assert np.all(np.diff(gains) < 0) and np.all(gains > 0)
    # Tail cells are not clipped to finite interval midpoints.
    assert m.interval_mean(255, 8) > 3


def test_prefix_order_matches_exhaustive_allocation_at_every_budget():
    codec = m.ProgressiveCodec.create([0., 0.], np.eye(2), [2., 1.])
    gains = m.bit_plane_gains()
    for r in range(17):
        counts = [sum(k == i for k, _ in codec.ordering[:r]) for i in range(2)]
        assert all([p for k, p in codec.ordering[:r] if k == i] == list(range(counts[i])) for i in range(2))
        actual = sum(codec.sigma[i]**2 * sum(gains[:n]) for i, n in enumerate(counts))
        best = max(sum(codec.sigma[i]**2 * sum(gains[:n]) for i, n in enumerate(candidate))
                   for candidate in itertools.product(range(9), repeat=2) if sum(candidate) == r)
        assert actual == pytest.approx(best)
        assert codec.values[r] == pytest.approx(best / 5)


def test_codec_roundtrip_each_prefix_and_truncation_without_original():
    codec = m.ProgressiveCodec.create([10., -2.], [[0., 1.], [1., 0.]], [1., 2.])
    code = codec.encode([20., -100.])
    assert codec.decode(()) == pytest.approx(codec.mean)
    assert len(code) == 16 and set(code) <= {0, 1}
    for r in range(17):
        cropped = code[:r]
        counts, cells = [0, 0], [0, 0]
        for bit, (k, _) in zip(cropped, codec.ordering):
            counts[k] += 1
            cells[k] = cells[k] * 2 + bit
        z = [m.interval_mean(j, b) for j, b in zip(cells, counts)]
        assert codec.decode(cropped) == pytest.approx(codec.mean + codec.basis @ (codec.sigma * z))


def test_fixed_price_matches_exhaustive_surrogate_and_deterministic_ties():
    weights, novelty, lengths, values = [[1., 2.], [1., .5]], [1., .5], [2, 4], [.6, .9]
    price, token_bits, frame_bits = .03, 1, 2
    actual = m.allocate_at_price(weights, novelty, values, lengths, price, token_bits=token_bits, frame_bits=frame_bits)
    objective = actual["utility"] - price * actual["model_bits"]
    best = -math.inf
    for options in itertools.product([0, 2, 4], repeat=4):
        chosen = np.array(options).reshape(2, 2)
        utility = sum(weights[i][j] * novelty[i] * ({0: .5, 2: .6, 4: .9}[chosen[i, j]] - .5)
                      for i in range(2) for j in range(2))
        bits = sum(r + token_bits for r in options if r) + frame_bits * sum(any(row) for row in chosen)
        best = max(best, utility - price * bits)
    assert objective == pytest.approx(best)
    tie = m.allocate_at_price([[1]], [1], [.75], [1], .25, token_bits=0, frame_bits=0)
    assert tie["model_bits"] == 0  # zero surplus discards, including whole-frame tie


def test_price_and_caps_never_resurrect_discarded_bits_or_frames():
    args = ([[2., .2], [1., 3.]], [1., 1.], [.6, .8, .95], [4, 8, 16])
    previous = None
    for price in [0., .001, .01, .05, 1.]:
        current = m.allocate_at_price(*args, price, token_bits=1, frame_bits=2)
        if previous is not None:
            assert np.all(current["lengths"] <= previous["lengths"])
            capped = m.allocate_at_price(*args, price, caps=previous["lengths"], token_bits=1, frame_bits=2)
            assert np.array_equal(capped["lengths"], current["lengths"])
        previous = current


def test_budget_includes_format_headers_and_price_headroom():
    out = m.fit_price(np.ones((8, 8)), np.ones(8), [.6, .8, .95], [128, 512, 4096], 6000)
    assert out["price"] > 0 and out["serialized_bytes"] <= .9 * 6000
    assert out["serialized_bytes"] == 4196 + 29 * out["kept_frames"].sum() + math.ceil(out["model_bits"] / 8)
    retained = m.fit_price([[1]], [1], [.8], [128], 10000)
    assert retained["price"] == 0
    with pytest.raises(ValueError):
        m.fit_price([[1]], [1], [.8], [128], 100)


@pytest.mark.parametrize("args", [(-1, 1), (0, 9), (2, 1), (True, 1), (0, 1.)])
def test_invalid_quantizer(args):
    with pytest.raises(ValueError):
        m.interval_mean(*args)


@pytest.mark.parametrize("mean,basis,sigma", [([0], [[2]], [1]), ([0], [[1]], [0]),
    ([0], [[1]], [float("nan")]), ([0], [[1, 0]], [1]), ([True], [[1]], [1])])
def test_invalid_pca(mean, basis, sigma):
    with pytest.raises(ValueError):
        m.ProgressiveCodec.create(mean, basis, sigma)


@pytest.mark.parametrize("bad", [None, [True], [2], [-1], [1.]])
def test_invalid_code(bad):
    codec = m.ProgressiveCodec.create([0], [[1]], [1])
    with pytest.raises(ValueError):
        codec.decode(bad)


def test_finite_extremes_do_not_silently_overflow_codec():
    with pytest.raises(ValueError):
        m.ProgressiveCodec.create([0], [[1]], [1e300])
    codec = m.ProgressiveCodec.create([0], [[1]], [1])
    assert codec.encode([1e300]) == (1,) * 8
    assert codec.encode([-1e300]) == (0,) * 8


@pytest.mark.parametrize("kwargs", [{"price": float("nan")}, {"price": -1}, {"quality_floor": 1},
    {"caps": [[-1]]}, {"caps": [[1.]]}, {"caps": [[True]]}, {"token_bits": True}])
def test_invalid_allocation(kwargs):
    params = {"price": .1} | kwargs
    with pytest.raises(ValueError):
        m.allocate_at_price([[1]], [1], [.8], [1], **params)


def test_fisher_is_mean_squared_per_example_gradient_not_squared_mean():
    assert f.observed_fisher([[1, 2], [-1, -2]]) == pytest.approx([1, 4])
    assert np.square(np.mean([[1, 2], [-1, -2]], axis=0)).sum() == 0


def test_fair_and_total_have_distinct_budget_contracts():
    fisher, sizes = [1, 2, 3], np.array([8, 40, 20])
    fair, total = f.difw_ratios(fisher, 2), f.difw_ratios(fisher, 2, sizes=sizes)
    assert fair == pytest.approx([2.5, 2., 1.5])
    assert fair.mean() == pytest.approx(2)
    assert np.sum(sizes / fair) != pytest.approx(sum(sizes) / 2)
    assert np.sum(sizes / total) == pytest.approx(sum(sizes) / 2)
    assert np.all(np.diff(fair) < 0)
    assert f.difw_ratios(np.array(fisher) * 10, 2) == pytest.approx(fair)


def test_weighted_spectrum_orientation_and_energy():
    w, fi = np.array([[1, 2, 3], [-1, 0, 2]]), np.array([1, 4, 9])
    spectrum = f.weighted_spectrum(w, fi)
    assert spectrum.sum() == pytest.approx(np.sum(w**2 * fi))
    assert np.all(np.diff(spectrum) <= 0)
    assert f.weighted_spectrum(w, [0, 0, 0]) == pytest.approx([0, 0])


def test_heap_equal_costs_matches_exhaustive_rank_prefix_optimum():
    spectra, shapes = [[9, 3, 1], [8, 4, 2]], [(3, 3), (3, 3)]
    for budget in range(0, 37):
        out = f.dtfmw(spectra, shapes, budget)
        best = max(sum(sum(s[:r]) for s, r in zip(spectra, rs))
                   for rs in itertools.product(range(4), repeat=2) if sum(rs) * 6 <= budget)
        assert out["retained_fisher"] == best and out["parameters"] <= budget


def test_unequal_integer_costs_are_not_mislabeled_global_optimal():
    # Density-greedy buys cost4/value5; cost5/value6 is the better integer fit.
    out = f.dtfmw([[5], [6]], [(1, 3), (1, 4)], 5)
    assert out["ranks"] == (1, 0) and out["retained_fisher"] == 5
    assert 6 > out["retained_fisher"]
    floor = f.dtfmw([[9, 1], [8, 2]], [(2, 2), (2, 2)], 8, rank_floor=1)
    assert floor["ranks"] == (1, 1) and floor["parameters"] == 8


@pytest.mark.parametrize("totals,c,kwargs", [([0, 0], 2, {}), ([1], 2, {}), ([0, 1], 2, {}),
    ([1, -1], 2, {}), ([1, float("inf")], 2, {}), ([1, 3], 1, {}), ([1, 1], True, {}),
    ([1, 1], 2, {"sizes": [0, 1]}), ([1, 1], 2, {"sizes": [1]})])
def test_invalid_difw(totals, c, kwargs):
    with pytest.raises(ValueError):
        f.difw_ratios(totals, c, **kwargs)


@pytest.mark.parametrize("spectra,shapes,budget,floor", [([[1]], [(1, 1)], 0, 1),
    ([[1]], [(2, 2)], 4, 0), ([[1, 2]], [(2, 2)], 4, 0), ([[-1]], [(1, 1)], 4, 0),
    ([[1]], [(True, 1)], 4, 0), ([[1]], [(1, 1)], True, 0), ([[1]], [(1, 1)], 4, 2)])
def test_invalid_heap(spectra, shapes, budget, floor):
    with pytest.raises(ValueError):
        f.dtfmw(spectra, shapes, budget, rank_floor=floor)


@pytest.mark.parametrize("module", [m, f])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic_contract(module, seed):
    out = module.diagnostic(seed, device="cpu")
    assert out["seed"] == seed and out["device"] == "cpu"
    assert out["evaluation_tier"] == "l1_mechanism" and out["diagnostic_only"] is True
    assert out["checks"] and all(type(x) is bool and x for x in out["checks"].values())
    assert all(math.isfinite(x) for x in out["metrics"].values())
    assert module.REQUIRES_GPU_VALIDATION is False


@pytest.mark.parametrize("module", [m, f])
@pytest.mark.parametrize("seed,device", [(-1, "cpu"), (2**32, "cpu"), (True, "cpu"), (1., "cpu"),
    (42, "cuda"), (42, "mps")])
def test_diagnostic_rejects_gpu_and_invalid_seeds(module, seed, device):
    with pytest.raises(ValueError):
        module.diagnostic(seed, device)
