import numpy as np
import pytest

from auto_research.foundation_models.gazewam_decision import (
    diagnostic,
    minimum_wrist_box_distances,
    score_clip,
)


def test_rotated_box_uses_world_frame_column_axes_and_volume_distance():
    rotations = [[[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]]
    centers = [[4.0, 2.0, 1.0]]
    half_extents = [[2.0, 0.5, 0.5]]
    wrists = np.full((2, 32, 2, 3), 10.0)
    wrists[0, 7, 1] = [4.75, 3.5, 1.75]
    wrists[1, 31, 0] = [4.0, 3.5, 1.0]
    np.testing.assert_allclose(
        minimum_wrist_box_distances(wrists, centers, rotations, half_extents),
        [[np.hypot(0.25, 0.25)], [0.0]],
    )


def test_time_window_and_both_wrists():
    wrists = np.full((3, 32, 2, 3), 9.0)
    wrists[0, 6, 0] = [0.0, 0.0, 0.0]
    wrists[0, 8, 1] = [0.8, 0.0, 0.0]
    wrists[1, 7, 1] = [0.3, 0.0, 0.0]
    wrists[2, 31, 0] = [0.2, 0.0, 0.0]
    np.testing.assert_allclose(
        minimum_wrist_box_distances(wrists, [[0.0] * 3], [np.eye(3)], [[0.1] * 3]),
        [[0.7], [0.2], [0.1]],
    )


def test_pinned_threshold_and_near_tie_tolerance():
    distances = [[0.25, 0.25 - 5e-10], [0.25, 0.2], [np.nextafter(0.25, np.inf), 1.0]]
    assert score_clip(distances, 0, look_only=False) == pytest.approx(1 / 6)
    assert score_clip(distances, 0, look_only=True) == pytest.approx(2 / 3)


def test_empty_samples_and_nonphysical_values_are_rejected():
    with pytest.raises(ValueError, match="distances"):
        score_clip([], 0, look_only=False)
    with pytest.raises(ValueError, match="distances"):
        score_clip([[-0.3]], 0, look_only=True)
    with pytest.raises(ValueError, match="distances"):
        score_clip([[0.0]], 1, look_only=True)
    with pytest.raises(ValueError, match="boxes"):
        minimum_wrist_box_distances(np.zeros((1, 32, 2, 3)), [[0.0] * 3], [np.eye(3)], [[-1.0] * 3])
    with pytest.raises(ValueError, match="orthonormal"):
        minimum_wrist_box_distances(
            np.zeros((1, 32, 2, 3)), [[0.0] * 3], [np.diag([1.0, 1.0, 2.0])], [[1.0] * 3],
        )


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic_contract(seed):
    result = diagnostic(seed)
    assert result["seed"] == seed
    assert result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"]
    assert all(result["checks"].values())
    assert all(np.isfinite(m) for m in result["metrics"].values())


def test_rejects_cuda_path():
    with pytest.raises(ValueError, match="only cpu"):
        diagnostic(42, device="cuda")
