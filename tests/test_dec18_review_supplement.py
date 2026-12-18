from dataclasses import replace

import numpy as np
import pytest

from auto_research.agent_research import frame_cache_replay as frames
from auto_research.reproductions import cross_division as dcdn


@pytest.mark.parametrize("seed", [42, 43, 44])
@pytest.mark.parametrize("module", [frames, dcdn])
def test_diagnostic(module, seed):
    result = module.diagnostic(seed)
    assert result["diagnostic_only"] is True
    assert all(result["checks"].values())


def test_frame_tail_and_ttl():
    first = frames.FrameCall(0, b"t", b"f", "m", ("e",), 100, 13)
    later = replace(first, timestamp=60, uncached_tokens=19)
    expired = replace(first, timestamp=370)
    actual = frames.replay([first, later, expired], "auto")
    assert actual[0]["cost"] == 138
    assert actual[1]["cost"] == 29
    assert actual[2]["entry_lifetime_seconds"] == 3600 and actual[2]["write"] == 100


def test_frame_bad_trace():
    first = frames.FrameCall(7, b"t", b"p", "m", (), 10)
    with pytest.raises(ValueError):
        frames.replay([first, replace(first, timestamp=1)], "5m")
    with pytest.raises(ValueError):
        frames.replay([first, replace(first, prefix_tokens=11)], "5m")


def test_dcdn_original_anchor_and_zero():
    x0 = np.array([0.0, -0.001])
    x = np.array([2.0, 3.0])
    zeros = np.zeros((2, 2))
    result = dcdn.cross_division(x0, x, zeros, [0, 0], np.eye(2), [0, 0], [True, True])
    assert np.allclose(result, [2, -297])
    with pytest.raises(ValueError):
        dcdn.cross_division(x0, x, zeros, [0, 0], np.eye(2), [0, 0], [True])
