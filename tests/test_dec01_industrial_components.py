"""Formula, folding, full-state continuation and catalog-fork negative controls."""
import math

import numpy as np
import pytest
import torch

from auto_research.reproductions import cc_rankmixer_components as cc
from auto_research.reproductions import omniprerank_continuation as omni
from auto_research.reproductions import mt_star_bgpo as mt
from auto_research.foundation_models import jev_gr as jev


@pytest.mark.parametrize("module", [cc, omni, mt, jev])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostics_execute_real_mechanisms_only(module, seed):
    result = module.diagnostic(seed)
    assert all(result["checks"].values()), result
    assert result["diagnostic_only"] is True
    assert module.REQUIRES_GPU_VALIDATION is False
    with pytest.raises(ValueError):
        module.diagnostic(seed, "cuda")


def test_center_and_offset_chain_rule_and_finite_step():
    c = torch.tensor([[2., -3.]], dtype=torch.float64, requires_grad=True)
    d = torch.tensor([[[.2, .4]], [[-.3, .1]]], dtype=torch.float64, requires_grad=True)
    g = torch.tensor([[[.7, -.2]], [[-.6, .8]]], dtype=torch.float64)
    (cc.compose(c, d) * g).sum().backward()
    assert torch.allclose(c.grad, (g * (1 + d)).sum(0))
    assert torch.allclose(d.grad, g * c)
    expected = cc.compose(c - .1 * c.grad, d - .2 * d.grad) - cc.compose(c, d)
    assert torch.allclose(cc.sgd_effective_change(c, d, g, center_lr=.1, offset_lr=.2), expected)


def test_fold_is_independent_snapshot_for_all_views():
    model = cc.ViewCenteredFFN(3, 6, 7)
    x = torch.arange(36, dtype=torch.float64).reshape(2, 3, 6) / 10
    with torch.no_grad():
        model.d1[1].fill_(.3)
        model.db2[2].fill_(1.)
    folded = model.fold()
    assert torch.equal(model(x), model.apply_weights(x, folded))
    baseline = model.apply_weights(x, folded).clone()
    with torch.no_grad():
        model.w1.add_(10)
    assert torch.equal(model.apply_weights(x, folded), baseline)


@pytest.mark.parametrize("shape", [(2, 3, 7), (2, 0, 4), (3, 4)])
def test_invalid_mix_shapes(shape):
    with pytest.raises(ValueError):
        cc.token_mix(torch.zeros(shape))


def ticket():
    return omni.save_states("req", "v1", ("a", "b"), np.arange(24, dtype=float).reshape(2, 3, 4), now=0., ttl=2.)


@pytest.mark.parametrize("change", [{"request": "other"}, {"revision": "v2"}, {"now": 2.}, {"retained": ("c",)}])
def test_cache_never_reuses_other_request_model_or_missing_candidates(change):
    args = dict(request="req", revision="v1", retained=("a",), now=1.) | change
    with pytest.raises(omni.CacheMiss):
        omni.resume_states(ticket(), **args)


def test_cache_retains_unpooled_state_and_immutable_owner():
    t = ticket()
    with pytest.raises(ValueError):
        t.states.setflags(write=True)
    states = omni.resume_states(t, request="req", revision="v1", retained=("b", "a"), now=1.)
    assert states.shape == (2, 3, 4)
    states.fill(0)
    assert t.states.sum() != 0
    with pytest.raises(ValueError):
        omni.save_states("q", "v", ("a", "b"), t.states.mean(1), now=0., ttl=1.)


def test_cache_fallback_never_calls_suffix():
    def forbidden(_):
        raise AssertionError("no suffix on cache miss")
    out = omni.continue_or_fallback(ticket(), request="req", revision="bad", retained=("b", "a"), now=1., suffix=forbidden, shallow_scores={"a": .1, "b": .7})
    assert out["scores"] == (.7, .1)


def test_seen_filter_preserves_original_probability_not_renormalized():
    catalog = jev.Catalog({0: (0,), 1: (1,)})
    result = catalog.beam(lambda _, children: {c: 0. for c in children}, seen={0})
    assert result == ((1, -math.log(2)),)


def test_branch_loss_equal_example_weights_not_global_token_mean():
    p = torch.tensor([[-1., -3.], [-2., 0.]], dtype=torch.float64)
    mask = torch.tensor([[True, True], [True, False]])
    assert jev.fork_loss(p, mask).item() == 2.
    assert -p.sum().item() / mask.sum().item() == 2.
    p[0, 1] = -5.
    assert jev.fork_loss(p, mask).item() == 2.5
    assert not math.isclose(jev.fork_loss(p, mask).item(), -p.sum().item() / mask.sum().item())


def test_collision_suffix_added_even_to_unique_semantic_codes():
    catalog = jev.Catalog({8: (1, 2), 3: (1, 2), 9: (3, 4)})
    assert catalog.paths == {8: (1, 2, 1), 3: (1, 2, 0), 9: (3, 4, 0)}
    assert not catalog.forks(9)[-1]
    huge = jev.Catalog({0: (0,), 1: (1,)})
    assert huge.beam(lambda _, children: {c: 1e300 for c in children}) == ((0, -math.log(2)), (1, -math.log(2)))


def test_bgpo_first_wrong_token_requires_explicit_positive_branch_choice():
    paths = ((0, 0), (1, 0), (2, 0))
    with pytest.raises(ValueError):
        mt.first_divergences(paths, paths[:2], {})
    assert mt.first_divergences(paths, paths[:2], {(): 1}) == (((), 1, 2),)
    assert mt.first_divergences(paths, (), {}) == ()


def test_bgpo_credits_stopgrad_and_first_divergence_only():
    old = torch.tensor([[-.2, -.3], [-1., -.4]], dtype=torch.float64, requires_grad=True)
    path, tokens = mt.preference_credits(old, torch.tensor([True, False]), (((), 0, 1),), {((), 0): -.2, ((), 1): -1.})
    assert old.grad is None and not path.requires_grad
    assert torch.equal(path[:, 0], path[:, 1])
    assert set(tokens) == {((), 0), ((), 1)}
    assert tokens[((), 0)] > 0 > tokens[((), 1)]


def test_geographic_loss_positive_exemption_and_all_valid_denominator():
    p = torch.tensor([[-.2, -.3], [-1., -.4], [-.2, -.8]], dtype=torch.float64, requires_grad=True)
    out = mt.bgpo_loss(p, p.detach(), torch.zeros_like(p), torch.tensor([True, False, False]),
        distances=torch.tensor([100., 20., 1.]), valid_geo=torch.tensor([True, True, True]), radius=10.)
    assert torch.allclose(out["geo"], -torch.log1p(-torch.exp(p[1].sum())) / 3)
    out["geo"].backward()
    assert torch.equal(p.grad[0], torch.zeros(2, dtype=torch.float64))
    assert bool((p.grad[1] > 0).all()) and torch.equal(p.grad[2], torch.zeros(2, dtype=torch.float64))
