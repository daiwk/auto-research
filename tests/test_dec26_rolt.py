"""Behavior contracts for the RoLT relative-action codec."""

import numpy as np
import pytest

from auto_research.agent_research.rolt_action import decode_actions, diagnostic, encode_actions


def test_time_aligned_not_just_geometric_distance():
    # All positions lie on one straight line but the intermediate command is early.
    poses = np.zeros((3, 6))
    poses[:, 0] = [0, 80, 100]
    grip = [-1, -1, -1]
    assert encode_actions(poses, grip) == "open; 1 80 0 0 0 0 0; 1 100 0 0 0 0 0"
    assert encode_actions(poses, grip, position_mm=30) == "open; 2 100 0 0 0 0 0"


def test_joint_translation_rotation_error_and_recursive_splits():
    # Neither dimension alone exceeds its tolerance. The joint norm does.
    poses = np.zeros((5, 6))
    poses[1, [1, 3]] = [20, 10]
    poses[3, [1, 3]] = [-20, -10]
    text = encode_actions(poses, [-1] * 5)
    assert text == "open; 1 0 20 0 10 0 0; 2 0 -20 0 -10 0 0; 1 0 0 0 0 0 0"
    recovered, _ = decode_actions(text)
    np.testing.assert_allclose(recovered, poses, atol=1e-12)


def test_forced_grip_changes_survive_even_when_motion_is_zero():
    grip = [1, 1, -1, 1, 1, -1]
    poses = np.zeros((len(grip), 6))
    text = encode_actions(poses, grip)
    assert text == "close; 2 0 0 0 0 0 0 open; 1 0 0 0 0 0 0 close; 2 0 0 0 0 0 0 open"
    decoded, states = decode_actions(text)
    np.testing.assert_array_equal(decoded, poses)
    np.testing.assert_array_equal(states, grip)


def test_rotation_follows_shortest_arc_across_wrap():
    poses, _ = decode_actions("open; 1 0 0 0 0 0 170; 2 8 0 0 0 0 -170")
    assert abs(poses[2, 5]) == pytest.approx(180)
    assert poses[2, 0] == 4


def test_rounding_is_anchor_relative_and_applied_after_splitting():
    poses = np.zeros((3, 6))
    poses[:, 0] = [0, 25.1, 0]
    assert encode_actions(poses, [-1] * 3) == "open; 1 25 0 0 0 0 0; 1 0 0 0 0 0 0"


@pytest.mark.parametrize(
    "text",
    [
        "open",
        "bad; 1 0 0 0 0 0 0",
        "open; 0 0 0 0 0 0 0",
        "open; 1 0 0 0",
        "close; 1 0 0 0 0 0 0 extra",
        "open; 2000 0 0 0 0 0 0; 1 0 0 0 0 0 0",
    ],
)
def test_partial_or_invalid_text_is_not_executed(text):
    with pytest.raises(ValueError):
        decode_actions(text)


@pytest.mark.parametrize(
    "poses,grip,tau",
    [
        (np.ones((2, 6)), [1, 1], 25),
        (np.zeros((2, 5)), [1, 1], 25),
        (np.zeros((2, 6)), [1], 25),
        (np.zeros((2, 6)), [1, 0], 25),
        (np.zeros((2, 6)), [1, 1], 0),
        (np.zeros((2, 6)), [1, 1], np.nan),
        (np.full((2, 6), np.inf), [1, 1], 25),
    ],
)
def test_invalid_trajectory(poses, grip, tau):
    with pytest.raises(ValueError):
        encode_actions(poses, grip, position_mm=tau)


def test_diagnostic_separates_controls_from_capability():
    result = diagnostic(42)
    assert result["diagnostic_only"] and result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert all(value is True for value in result["checks"].values())
    assert result["metrics"]["sparse_commands"] == 3
    assert (
        diagnostic(43)["metrics"]["max_position_error_mm"]
        != result["metrics"]["max_position_error_mm"]
    )
    with pytest.raises(ValueError):
        diagnostic(42, device="cuda")
