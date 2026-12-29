"""Verify Algorithm 1 against hand-computed masks, signed controls and gradients."""

import math

import pytest

torch = pytest.importorskip("torch")
from auto_research.post_training.opd_signs import diagnostic, probe_weights, sampled_loss


@pytest.mark.parametrize(
    "probe,expected",
    [
        ("flip", [-1, 1, 1, 0, 1, -1, 0, 1, -1, 0]),
        ("flip rest", [1, -1, -1, 0, -1, 1, 0, -1, 1, 0]),
        ("mask", [0, -1, 1, 0, 1, -1, 0, 1, -1, 0]),
        ("replace", [-1, -1, 1, 0, 1, -1, 0, 1, -1, 0]),
    ],
)
def test_global_unclipped_ranking_and_four_probes(probe, expected):
    student = torch.full((2, 6), -3.0)
    teacher = student + torch.tensor([[1, -1, 1, 0, 1, -1], [0, 1, -1, 0, 0, 0]])
    reference = student + torch.tensor(
        [[-15, -14, 0, -2, -1, 1], [0, -8, 2, 1, -100, float("nan")]]
    )
    valid = torch.tensor([[True] * 6, [True] * 4 + [False] * 2])
    result = probe_weights(student, teacher, reference, valid, probe=probe)
    assert result.selected.nonzero().tolist() == [[0, 0], [0, 1]]
    assert result.weights[valid].tolist() == expected
    assert result.mismatches.nonzero().tolist() == [[0, 0], [0, 4], [0, 5], [1, 1], [1, 2]]
    assert not result.weights[~valid].any()


def test_native_floors_logs_individually_and_preserves_absolute_weight_on_replace():
    s = torch.tensor([[-14.0, -9.0, -2.0, -3.0]])
    t = torch.tensor([[-12.0, -24.0, -30.0, -3.0]])
    r = torch.tensor([[-18.0, -5.0, -1.0, -5.0]])
    valid = torch.ones_like(s, dtype=torch.bool)
    native = probe_weights(s, t, r, valid, probe="replace", ratio=1, unit_magnitude=False)
    assert native.weights.tolist() == [[0, 1, 8, 0]]
    assert native.edited.tolist() == [[True, True, True, False]]
    unit = probe_weights(s, t, r, valid, probe="replace", ratio=1)
    assert unit.weights.tolist() == [[-1, 1, 1, 0]]


@pytest.mark.parametrize("probe", ["flip", "flip rest", "mask", "replace"])
def test_random_baselines_keep_exact_counts_and_do_not_reselect_padding(probe):
    s = torch.full((2, 8), -20.0)
    t = s + torch.tensor([[1, -1, 2, -1, 1, -1, -1, 1]] * 2)
    r = s + torch.tensor([[-9, 8, -7, 6, 5, 4, -3, -2], [-5, 4, -3, 2, 1, 1, 2, 2]])
    valid = torch.ones_like(s, dtype=torch.bool)
    valid[1, -2:] = False
    fixed = probe_weights(s, t, r, valid, probe=probe, ratio=0.3)
    seen = set()
    for seed in range(12):
        rand = probe_weights(
            s,
            t,
            r,
            valid,
            probe=probe,
            ratio=0.3,
            selection="random",
            generator=torch.Generator().manual_seed(seed),
        )
        assert not rand.edited[~valid].any()
        assert rand.edited.sum() == fixed.edited.sum()
        if probe in ("replace", "mask"):
            assert not (rand.edited & ~fixed.mismatches).any()
            for sign in (t > s, t < s):
                assert (rand.edited & sign).sum() == (fixed.edited & sign).sum()
        seen.add(tuple(rand.edited.flatten().tolist()))
    assert len(seen) > 1


@pytest.mark.parametrize("correct", [False, True])
def test_detached_sampled_loss_counts_masked_tokens_in_denominator(correct):
    student = torch.tensor([[-2.0, -3.0], [-1.0, -4.0]], requires_grad=True)
    teacher = torch.tensor([[-1.0, -5.0], [-0.5, -3.0]], requires_grad=True)
    reference = torch.tensor([[-30.0, -2.0], [-1.5, -2.0]], requires_grad=True)
    rollout = torch.tensor([[-2.0, -13.0], [-1.0, -4.0]], requires_grad=True)
    valid = torch.tensor([[True, True], [True, False]])
    loss, result = sampled_loss(
        student,
        teacher,
        reference,
        valid,
        probe="mask",
        ratio=0.5,
        unit_magnitude=False,
        rollout_log_probs=rollout if correct else None,
    )
    assert not result.weights.requires_grad
    assert result.edited.sum().item() == 1
    loss.backward()
    factor = 5.0 if correct else 1.0
    expected = torch.tensor([[0.0, 2 * factor], [-0.5, 0.0]]) / 3
    torch.testing.assert_close(student.grad, expected)
    assert teacher.grad is None and reference.grad is None and rollout.grad is None


def test_empty_invalid_and_unknown_inputs_fail():
    s = torch.zeros((1, 3))
    valid = torch.ones_like(s, dtype=torch.bool)
    with pytest.raises(ValueError, match="valid token"):
        probe_weights(s, s, s, ~valid, probe="flip")
    with pytest.raises(ValueError, match="probe"):
        probe_weights(s, s, s, valid, probe="unknown")
    with pytest.raises(ValueError, match="finite"):
        probe_weights(s, s - math.inf, s, valid, probe="mask")
    with pytest.raises(ValueError, match="ratio"):
        probe_weights(s, s, s, valid, probe="replace", ratio=1.01)
    with pytest.raises(ValueError, match="CPU"):
        diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_student_resampling_diagnostic(seed):
    row = diagnostic(seed)
    assert row["seed"] == seed and row["device"] == "cpu"
    assert row["evaluation_tier"] == "l1_mechanism" and row["diagnostic_only"] is True
    assert all(v is True for v in row["checks"].values())
    assert all(type(v) in (int, float) and math.isfinite(v) for v in row["metrics"].values())


@pytest.mark.parametrize("unit", [True, False])
def test_replace_mixed_precision_preserves_student_weight_dtype(unit):
    s = torch.full((1, 2), -2.0, dtype=torch.float32)
    result = probe_weights(
        s,
        s + 1,
        (s - 1).double(),
        torch.ones_like(s, dtype=torch.bool),
        probe="replace",
        ratio=1,
        unit_magnitude=unit,
    )
    torch.testing.assert_close(result.weights, -torch.ones_like(s))


def test_decimal_fraction_does_not_lose_a_token_at_integer_boundary():
    s = torch.full((4, 25), -2.0)
    result = probe_weights(
        s, s + 1, s - 1, torch.ones_like(s, dtype=torch.bool), probe="mask", ratio=0.29
    )
    assert result.edited.sum().item() == 29
