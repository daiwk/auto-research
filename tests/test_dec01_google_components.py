import math
import itertools
import numpy as np
import pytest
import torch
from scipy.optimize import minimize
from auto_research.foundation_models import pairwise_eprocess_ranking as ranking
from auto_research.foundation_models import seese3
from auto_research.agent_research import multiverse_scoring as multiverse


def test_importance_factor_outside_bet_and_predictable_bet():
    state = ranking.PairwiseState(np.array([.2, .8]))
    state.observe(0, 1., [.4, .6])
    assert math.exp(state.log_positive) == pytest.approx(.5 * 1.5)
    assert math.exp(state.log_negative) == pytest.approx(.5 * .5)
    assert state.history[0][3] == .75  # new outcome did not select its own bet
    assert state.nu == .5  # importance-weighted mean=.5 after first sample


def test_eprocess_null_supermartingale_by_enumeration():
    # E_q[(p/q)e(Y)] equals E_p[e(Y)] <=1 under the directional null.
    p, pi = np.array([.2, .3, .5]), np.array([.8, .4, .2])
    q = ranking.active_proposal(p, [1, 0, .6], .9, .8, .01)
    for sign in [1, -1]:
        expected = sum(q[i] * p[i] / q[i] * (1 + sign * 1.6 * (pi[i] - .5)) for i in range(3))
        assert expected == pytest.approx(1 + sign * 1.6 * (p @ pi - .5))
        if sign == 1:
            assert expected < 1


def test_proposal_symmetric_directions_full_support_and_uniform_bet():
    p = np.array([.1, .4, .5])
    assert ranking.active_proposal(p, [0, 1, .5], .5) == pytest.approx(p)
    q = ranking.active_proposal(p, [0, 1, .5], .99, 1., .01)
    assert q[1] / p[1] > q[0] / p[0]
    assert np.all(q >= .01 * p)


def test_tie_safe_threshold_and_no_forced_winner_on_budget_exhaustion():
    state = ranking.PairwiseState(np.array([1.]), alpha=.5, tie_safe=True)
    state.observe(0, 1., [1.])
    assert state.winner is None
    out = ranking.pairwise_evaluate([1.], lambda observed: [.5], lambda i: .5, max_steps=3)
    assert out.winner is None and len(out.history) == 3


@pytest.mark.parametrize('rates,gaps,eps,delta,cap', [
    ([.1,.2,.4],[.1,.5,.9],.025,.12,.08),
    ([1,2,3],[0,0,0],1,.3,.2),
    ([1,2,3],[0,.1,1],.01,1,.6),
    ([1,1,1],[.1,.5,.9],10,10,.3),
])
def test_allocation_against_independent_convex_solver(rates,gaps,eps,delta,cap):
    result = ranking.allocate_error(rates,gaps,eps,delta,cap)
    a, g, d = result['alpha'], np.array(rates), np.array(gaps)
    assert a.sum() <= delta+1e-10 and a @ d <= eps+1e-10
    assert np.all((a>0)&(a<=cap))
    initial = np.full(len(g), min(cap,delta/len(g),eps/(d.sum()+1))*.5)
    oracle = minimize(lambda x: np.sum(-np.log(x)/g), initial,
                      bounds=[(1e-10,cap)]*len(g),
                      constraints=[{'type':'ineq','fun':lambda x: delta-x.sum()},
                                   {'type':'ineq','fun':lambda x: eps-x@d}],
                      method='SLSQP', options={'ftol':1e-10,'maxiter':300})
    assert oracle.fun == pytest.approx(result['surrogate_cost'], abs=1e-6)


def test_global_budget_has_inverse_rate_solution_and_caps():
    a = ranking.allocate_error([1,2,4],[0,0,0],1,.35,.9)['alpha']
    assert a == pytest.approx([.2,.1,.05])
    result = ranking.allocate_error([1,2,4],[0,0,0],1,.35,.12)
    assert result['alpha'][0] == pytest.approx(.12)


def test_sort_never_fills_unresolved_winner():
    with pytest.raises(ValueError):
        ranking.cached_mergesort([0,1], lambda a,b: None)
    order, cache = ranking.cached_mergesort([3,0,2,1], lambda a,b: min(a,b))
    assert order == (0,1,2,3) and len(cache) <= 5


@pytest.mark.parametrize('xi', [[0,0,0,0,0,0], [.1,.2,-.3,1e-9,-2e-9,3e-9],
                               [.1,.2,-.3,.7,-.2,.4], [.3,.4,-.2,math.pi-1e-7,0,0]])
def test_se3_log_exp_roundtrip_including_translation_coupling(xi):
    transform = seese3.se3_exp(xi)
    assert seese3.se3_exp(seese3.se3_log(transform)) == pytest.approx(transform, abs=1e-8)
    if np.linalg.norm(xi[3:]) > .1:
        assert not np.allclose(transform[:3,3], xi[:3])


def test_relative_body_frame_invariant_to_world_frame_change():
    a,b,h = [seese3.se3_exp(x) for x in [[.2,0,0,.1,0,.2],[0,.4,.2,0,-.3,0],[2,3,1,.4,.2,.3]]]
    original = seese3.relative_twists([a,b], [[0,1]])
    transformed = seese3.relative_twists([h@a,h@b], [[0,1]])
    assert original == pytest.approx(transformed)


def test_paper_eq1_not_upstream_inverse_and_raw_translation_convention():
    a=np.eye(4)
    b=seese3.se3_exp([.2,.3,-.4,.6,-.2,.3])
    actual=seese3.relative_twists([a,b],[[0,1]])[0]
    inverse=np.linalg.solve(b,a)
    upstream=np.concatenate((inverse[:3,3],seese3.se3_log(inverse)[3:]))
    assert actual==pytest.approx([.2,.3,-.4,.6,-.2,.3])
    assert not np.allclose(actual,upstream)


def test_mutual_knn_temporal_exclusion_and_direct_set_oracle():
    rng=np.random.default_rng(1)
    features=rng.normal(size=(15,8))
    poses=np.stack([seese3.se3_exp(x) for x in rng.normal(scale=.1,size=(15,6))])
    result=seese3.mutual_neighborhood(features,poses,k=3,temporal_margin=2)
    for row, neighbors in enumerate(result['image_neighbors']):
        assert all(abs(row-int(j))>2 for j in neighbors)
    expected=sum(len(set(a)&set(b)) for a,b in zip(result['image_neighbors'],result['pose_neighbors']))/(15*3)
    assert result['score']==pytest.approx(expected)


def test_siamese_shared_projection_identity_and_antisymmetry():
    model=seese3.PoincareAdapter(9)
    a,b=torch.randn(4,9),torch.randn(4,9)
    assert torch.equal(model(a,a),torch.zeros(4,6))
    assert torch.allclose(model(a,b),-model(b,a),atol=1e-7)


def test_inverse_poincare_rank_deficient_is_projection_not_guaranteed_pose():
    w=np.zeros((6,8)); w[0,0]=2
    result=seese3.inverse_poincare_step(np.zeros(8),w,[2,1,0,0,0,0])
    assert result[0]==pytest.approx(1)
    assert w@result==pytest.approx([2,0,0,0,0,0])


def test_bad_poses_and_leaking_split_rejected():
    bad=np.eye(4); bad[0,0]=2
    with pytest.raises(ValueError): seese3.se3_log(bad)
    p=np.stack([np.eye(4)]*4)
    with pytest.raises(ValueError): seese3.train_adapter(np.ones((4,3)),p,[[0,1]],[[1,2]],[[2,3]])
    with pytest.raises(ValueError): seese3.mutual_neighborhood(np.ones((4,3)),p,k=3,temporal_margin=1)


def test_scoring_three_votes_and_missing_or_text_not_accepted():
    assert multiverse.majority([True,True,False]) is True
    assert multiverse.majority([False,False,True]) is False
    assert multiverse.majority([True,None,True]) is None
    for invalid in [[True], [True,1,False], ['yes',False,True]]:
        with pytest.raises(ValueError): multiverse.majority(invalid)


def test_applicability_does_not_follow_missing_outputs():
    task={'reference_response':'answer','developer_instructions':[{'rubrics':[{'rubric':'order'}]}]}
    assert multiverse.expected_dimensions(task)==multiverse.DIMENSIONS
    result=multiverse.score_record(task,False,{'dblevel':True})
    assert result['outcome']=='unscored' and not result['in_denominator']
    assert result['dimension_status']['instruction']=='error'
    assert multiverse.expected_dimensions({'developer_instructions':[{'applicable':False,'rubrics':[{'rubric':'x'}]}]})==('dblevel',)
    with pytest.raises(ValueError):
        multiverse.score_record({},True,{'dblevel':True,'instruction':False})


def test_all_applicable_judges_and_assertion_required_for_success():
    for values in itertools.product([False,True],repeat=4):
        task={'reference_response':'answer','developer_instructions':[{'rubrics':[{'rubric':'x'}]}]}
        result=multiverse.score_record(task,values[0],dict(zip(multiverse.DIMENSIONS,values[1:])))
        assert (result['outcome']=='success')==all(values)


def test_infrastructure_and_missing_not_failures_and_empty_rate_is_none():
    records=[multiverse.score_record({},True,{'dblevel':True}),
             multiverse.score_record({},False,{'dblevel':False}),
             multiverse.score_record({},True,{},infrastructure_error=True),
             multiverse.score_record({},False,{}),
             multiverse.score_record({},None,{},skipped=True)]
    summary=multiverse.summarize(records)
    assert summary['denominator']==2 and summary['success_rate']==.5
    assert summary['scoring_coverage']==.4
    assert multiverse.summarize([])['success_rate'] is None


def test_skipped_attempts_remain_in_planned_coverage_denominator():
    success=multiverse.score_record({},True,{'dblevel':True})
    skipped=multiverse.score_record({},None,{},skipped=True)
    summary=multiverse.summarize([success,skipped])
    assert summary['success_rate']==1.0  # complete-case rate is unchanged
    assert summary['denominator']==1 and summary['skipped']==1
    assert summary['scoring_coverage']==.5
    assert multiverse.summarize([skipped,skipped])['scoring_coverage']==0.0
    assert multiverse.summarize([])['scoring_coverage'] is None
    missing=multiverse.score_record({},False,{})
    infra=multiverse.score_record({},True,{},infrastructure_error=True)
    assert multiverse.summarize([success,skipped,missing,infra])['scoring_coverage']==.25


@pytest.mark.parametrize('module',[ranking,seese3,multiverse])
@pytest.mark.parametrize('seed',[42,43,44])
def test_cpu_diagnostics(module,seed):
    out=module.diagnostic(seed,device='cpu')
    assert out['diagnostic_only'] and not out['formal_comparison'] and not out['promotion_eligible']
    assert out['seed']==seed and out['device']=='cpu'
    assert all(type(value) is bool and value for value in out['checks'].values())
    assert all(math.isfinite(value) for value in out['metrics'].values())


@pytest.mark.parametrize('module',[ranking,seese3,multiverse])
@pytest.mark.parametrize('seed,device',[(True,'cpu'),(-1,'cpu'),(2**32,'cpu'),(42,'cuda'),(42,'mps')])
def test_rejects_non_cpu_and_invalid_seeds(module,seed,device):
    with pytest.raises(ValueError):module.diagnostic(seed,device=device)
