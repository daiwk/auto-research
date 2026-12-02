import itertools
import math
import numpy as np
import pytest
from auto_research.agent_research.branchcert import ResidualCS,certify,diagnostic,history_prediction


def test_true_total_residual_mixtures_are_martingales_over_all_orders():
    differences=np.array([-1,0,1]);prediction=np.array([.2,-.3,.1]);means=np.zeros((3,2))
    for order in itertools.permutations(range(3)):
        cs=ResidualCS(prediction,[-1]*3,[1]*3,lower_level=.01,upper_level=.02)
        for t,i in enumerate(order):
            cs.observe(i,int(differences[i]))
            j=3  # true total0 in grid[-3,3]
            means[t]+= [np.exp(cs.log_plus[j]).mean(),np.exp(cs.log_minus[j]).mean()]
    assert means/6==pytest.approx(np.ones((3,2)),abs=1e-12)


def test_false_total_crossings_and_exact_fallback_at_full_read():
    cs=ResidualCS([0]*5,[-1]*5,[1]*5,lower_level=.1,upper_level=.1)
    for i in range(5):cs.observe(i,1)
    assert cs.bounds(5,5)==(5,5)
    cs.alive_plus[:]=False;cs.alive_minus[:]=False
    assert cs.bounds(5,5)==(5,5)


def test_shared_parent_paid_once_and_unread_cells_not_exposed():
    table=np.array([[0]*5,[0]*5,[1]*5]);queried=[]
    def reveal(p,q,i):queried.append((p,q,i));return int(table[p,i])
    out=certify([5],[1.],2,reveal,seed=5)
    assert out['verdict']=='accept' and out['accepted']==2
    assert len(queried)==len(set(queried))==out['charged_cells']
    assert sum(p==0 for p,q,i in queried)<=5
    for candidate in [1,2]:
        visited=[i for p,q,i in queried if p==candidate]
        assert visited==list(out['orders'][0])[:len(visited)]


def test_paid_cells_zero_cost_budget_and_none_better():
    paid={(0,0,i):0 for i in range(4)}
    out=certify([4],[1.],1,lambda p,q,i:1,seed=1,paid=paid,budget=4)
    assert out['verdict']=='accept' and out['charged_cells']<=4
    assert all(p!=0 for p,q,i in out['reads'])
    assert certify([4],[1.],1,lambda p,q,i:0,budget=0)['verdict']=='undecided'
    assert certify([4],[5.],1,lambda p,q,i:0,budget=0)['verdict']=='none_better'


def test_multiple_targets_require_every_target():
    # Candidate1 improves required target but fails control; candidate2 qualifies both.
    table=[[[0]*4,[1]*4],[[1]*4,[0]*4],[[1]*4,[1]*4]]
    out=certify([4,4],[1.,0.],2,lambda p,q,i:table[p][q][i],seed=43)
    assert out['verdict']=='accept' and out['accepted']==2


def test_history_prediction_frozen_known_parent_ranges_and_unknown_fallback():
    p,a,c=history_prediction([2,1],[3,2],.6,[1,None])
    assert p==pytest.approx([(2+1.2)/5-1,0])
    assert a.tolist()==[-1,-1] and c.tolist()==[0,1]
    with pytest.raises(ValueError):ResidualCS([0],[-1],[0],lower_level=.1,upper_level=.1).observe(0,1)


@pytest.mark.parametrize('seed',[42,43,44])
def test_diagnostic(seed):
    result=diagnostic(seed)
    assert all(result['checks'].values()) and result['diagnostic_only']
    assert result['evaluation_tier']=='l1_mechanism'
    assert all(math.isfinite(x) for x in result['metrics'].values())


@pytest.mark.parametrize('seed,device',[(True,'cpu'),(-1,'cpu'),(2**32,'cpu'),(42,'cuda')])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)


def test_last_budget_parent_read_rechecks_exact_acceptance():
    result=certify([1],[0.],1,lambda p,q,i:0,budget=1)
    assert result['verdict']=='accept' and result['accepted']==1
    assert result['charged_cells']==1 and result['reads']==((0,0,0),)


def test_parent_read_can_decide_positive_threshold_with_paid_history():
    paid={(0,0,1):0,(1,0,1):1}
    result=certify([2],[1.],1,lambda p,q,i:0,seed=3,paid=paid,budget=1)
    assert result['verdict']=='accept' and result['accepted']==1
    assert result['charged_cells']==1
