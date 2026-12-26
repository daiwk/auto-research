"""Independent probability-space controls for CEOS."""

import math

import pytest
import torch
from torch.nn import functional as F

from auto_research.reproductions.ceos import CEOS, ceos_loss, diagnostic


def test_objective_and_gradients_match_probability_space():
    model = CEOS(2).double()
    x = torch.tensor([[1.0, -2.0], [-1.0, 2.0], [3.0, 4.0]], dtype=torch.float64)
    click = x.new_tensor([1, 0, 0])
    order = x.new_tensor([0, 1, 0])
    c, w1, w0 = (t.sigmoid() for t in model(x))
    bce = F.binary_cross_entropy
    expected = (
        bce(c, click)
        + bce(w1[:1], order[:1])
        + 0.5 * bce(w0[1:], order[1:])
        + 0.3 * bce(c * w1 + (1 - c) * w0, order)
        + 1e-6 * sum(p.square().sum() for p in model.parameters())
    )
    actual = ceos_loss(model, x, click, order)
    torch.testing.assert_close(actual, expected)
    for got, want in zip(
        torch.autograd.grad(actual, model.parameters()),
        torch.autograd.grad(expected, model.parameters()),
        strict=True,
    ):
        torch.testing.assert_close(got, want)


@pytest.mark.parametrize("clicked", [True, False])
def test_empty_arm_and_cross_entry_gradient(clicked):
    model = CEOS(1)
    loss = ceos_loss(
        model, torch.ones(1, 1), torch.tensor([clicked]), torch.ones(1), lambda_dec=0, l2=0
    )
    loss.backward()
    active, inactive = (
        (model.clicked, model.unclicked) if clicked else (model.unclicked, model.clicked)
    )
    assert torch.isfinite(loss)
    assert active.bias.grad.item() < 0
    assert inactive.bias.grad.item() == 0


def test_serving_omits_unclicked_head():
    model = CEOS(1)
    x = torch.ones(2, 1)
    before = model.serving_score(x)
    with torch.no_grad():
        model.unclicked.weight.fill_(float("nan"))
    torch.testing.assert_close(model.serving_score(x), before)


def test_decomposition_avoids_probability_underflow():
    model = CEOS(1)
    with torch.no_grad():
        for p in model.parameters():
            p.zero_()
        model.unclicked.bias.fill_(-1000)
        model.clicked.bias.fill_(-1000)
    loss = ceos_loss(
        model, torch.ones(1, 1), torch.zeros(1), torch.ones(1), lambda0=0, lambda_dec=1, l2=0
    )
    assert loss.item() == pytest.approx(1000 + math.log(2))
    loss.backward()
    assert model.clicked.bias.grad.item() == pytest.approx(-0.5)
    assert model.unclicked.bias.grad.item() == pytest.approx(-0.5)


def test_invalid_inputs():
    model = CEOS(1)
    x = torch.ones(2, 1)
    with pytest.raises(ValueError, match="matrix"):
        model(x[:0])
    for invalid in (torch.ones(1), torch.tensor([1.0, 0.25]), torch.tensor([0.0, float("nan")])):
        with pytest.raises(ValueError, match="binary"):
            ceos_loss(model, x, torch.ones(2), invalid)
    with pytest.raises(ValueError, match="weights"):
        ceos_loss(model, x, torch.ones(2), torch.ones(2), lambda_dec=-1)
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    rng = torch.get_rng_state()
    result = diagnostic(seed)
    assert torch.equal(torch.get_rng_state(), rng)
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"
    assert all(ok is True for ok in result["checks"].values())
    assert all(math.isfinite(x) for x in result["metrics"].values())
