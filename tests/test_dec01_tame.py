import math

import pytest

from auto_research.agent_research.tame import AnchorState, diagnostic, fresh_bounds, reuse_bounds, step


def test_start_and_record_anchors_reject_accumulating_regression():
    state = AnchorState.initialize((.75, .0))
    first, keep = step(state, (.75, .0), (.625, .5), tolerance=.125, margin=.1)
    assert keep and state.records == (.75, .0) and first.records == (.75, .5)
    _, incumbent = step(first, (.625, .5), (.5, .875), anchor="incumbent", tolerance=.125, margin=.1)
    assert incumbent
    for anchor in ["start", "record"]:
        rejected, keep = step(first, (.625, .5), (.5, .875), anchor=anchor, tolerance=.125, margin=.1)
        assert not keep and rejected is first


def test_record_preserves_gains_that_start_may_trade_back():
    state = AnchorState.initialize((.25, .25))
    raised, keep = step(state, state.start, (.75, .5), anchor="record", margin=.1)
    assert keep
    assert step(raised, (.75, .5), (.5, 1), anchor="start", margin=.1)[1]
    assert not step(raised, (.75, .5), (.5, 1), anchor="record", margin=.1)[1]


def test_exact_boundary_and_zero_margin_tie_rule():
    state = AnchorState.initialize((.25, .25))
    assert step(state, state.start, (.5, .5), margin=.25)[1]
    assert not step(state, state.start, state.start, anchor="none", margin=0)[1]
    assert step(state, state.start, (.25, .5), anchor="none", tolerance=math.inf)[1]


def test_statistical_bounds_match_theorems_not_ad_hoc_confidence():
    eps, nu = fresh_bounds(4, 2, 100, .01)
    assert eps == pytest.approx(math.sqrt(math.log(1600)/200))
    assert nu == pytest.approx(math.sqrt(2*math.log(200)/400))
    eps_r, nu_r = reuse_bounds(4, 2, 100, 20, 3, .01)
    assert eps_r == pytest.approx(math.sqrt((3*math.log(21)+math.log(32000))/200))
    assert nu_r == pytest.approx(math.sqrt(2*(3*math.log(21)+math.log(8000))/400))


@pytest.mark.parametrize("kwargs", [{"anchor":"fake"},{"tolerance":-1},{"margin":float("nan")},
                                    {"margin":True},{"tolerance":True}])
def test_invalid_gate_arguments(kwargs):
    state = AnchorState.initialize((.5,.5))
    with pytest.raises(ValueError):step(state,state.start,(.75,.75),**kwargs)


@pytest.mark.parametrize("bad", [[], [float("inf")], [-.1], [1.1]])
def test_invalid_scores(bad):
    with pytest.raises(ValueError):AnchorState.initialize(bad)


@pytest.mark.parametrize("seed", [42,43,44])
def test_diagnostic(seed):
    result=diagnostic(seed)
    assert result==diagnostic(seed)
    assert all(result["checks"].values()) and result["diagnostic_only"]
    assert result["evaluation_tier"]=="l1_mechanism"
    assert all(math.isfinite(x) for x in result["metrics"].values())


@pytest.mark.parametrize("seed,device", [(True,"cpu"),(-1,"cpu"),(2**32,"cpu"),(42,"cuda")])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)
