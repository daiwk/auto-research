from itertools import product
import math

import pytest

from auto_research.reproductions.burst_push import (
    Cell,
    Effect,
    diagnostic,
    evaluate_cut,
    fit_cut,
    joint_loss,
    recovered_share,
)

A, B = Cell(1, 2, True), Cell(2, 1, False)


def test_compare_to_exact_two_push_randomization():
    # Loss of removing either alone depends on whether the other was already held.
    y = {(0, 0): 10, (1, 0): 8, (0, 1): 9, (1, 1): 5}
    p = 0.25
    single_a = (1 - p) * 2 + p * 4
    single_b = (1 - p) * 1 + p * 3
    extra = joint_loss(10, 8, 9, 5)
    for a, b in product([0.0, 0.4, 1.0], repeat=2):

        def expected(x, z):
            return sum(val * (x if i else 1 - x) * (z if j else 1 - z) for (i, j), val in y.items())

        first, second = evaluate_cut(
            {A: a, B: b},
            {A: Effect(1, single_a), B: Effect(1, single_b)},
            {(A, B): extra},
            withholding=p,
        )
        assert second == pytest.approx(expected(p, p) - expected(p + (1 - p) * a, p + (1 - p) * b))
        assert second - first == pytest.approx(a * b * (1 - p) ** 2 * 2)


def test_rank_per_net_delivery_and_freeze_before_evaluation():
    train = {A: Effect(100, 5), B: Effect(20, 2)}
    cut = fit_cut(train, withholding=0.5, deliveries=55)
    assert cut == {A: 1, B: 0.5}
    assert evaluate_cut(cut, {A: Effect(10, 8), B: Effect(20, 0)}, {}, withholding=0.5) == (4, 4)
    assert fit_cut(train, withholding=0.5, deliveries=0) == {A: 0, B: 0}
    assert fit_cut(train, withholding=0.5, deliveries=60) == {A: 1, B: 1}


@pytest.mark.parametrize("p,n", [(0, 0), (1, 0), (0.2, -1), (0.2, 1), (0.2, math.nan)])
def test_invalid_budget(p, n):
    with pytest.raises(ValueError):
        fit_cut({A: Effect(1, 1)}, withholding=p, deliveries=n)


def test_invalid_inputs_and_unclamped_recovery():
    assert recovered_share(2, 3) == 1.5
    with pytest.raises(ValueError):
        recovered_share(0, 1)
    with pytest.raises(ValueError):
        Effect(0, 1)
    with pytest.raises(ValueError):
        evaluate_cut({A: 1}, {B: Effect(1, 0)}, {}, withholding=0.5)
    with pytest.raises(ValueError):
        evaluate_cut({A: 1}, {A: Effect(1, 0)}, {(A, B): 0}, withholding=0.5)
    with pytest.raises(ValueError):
        diagnostic(42, "cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_controls(seed):
    assert all(diagnostic(seed)["checks"].values())
