import pytest
from auto_research.reproductions.regional_sandbox import (
    agreement,
    diagnostic,
    pooled_noise,
    sample_streams,
    shared_view_fraction,
)


def test_equal_budget_and_order():
    rows = [(str(i % 5), str(i), "v") for i in range(100)]
    a, b = sample_streams(rows, "1", 42)
    assert a == rows[1::5] and b == sorted(b, key=rows.index)
    assert len(set(b)) == len(a) == 20 and a != b
    assert (a, b) == sample_streams(rows, "1", 42)
    with pytest.raises(ValueError):
        sample_streams(rows, "5", 42)


def test_repeat_is_not_another_viewer():
    repeats = [("a", "u", "v")] * 2
    assert shared_view_fraction(repeats) == 0
    assert shared_view_fraction(repeats + [("a", "w", "v"), ("a", "w", "x")]) == 0.75


def test_no_cross_window_variance_or_unpaired_broadcasting():
    assert pooled_noise([[0.5, 0.5], [0.7, 0.7]]) == 0
    assert pooled_noise([[0.5, 0.5002], [0.7, 0.7]]) == pytest.approx(1)
    assert agreement([1, -2, 0, 0], [3, 1, 0, 1]) == 0.5
    with pytest.raises(ValueError):
        agreement([1, -2], [1])
    with pytest.raises(ValueError):
        pooled_noise([[1.1, 0.2]])
    with pytest.raises(ValueError):
        agreement([float("nan")], [0])


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_regional_diagnostic(seed):
    assert all(diagnostic(seed)["checks"].values())
