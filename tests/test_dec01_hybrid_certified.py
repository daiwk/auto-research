from fractions import Fraction
from itertools import product
import math

import pytest

from auto_research.post_training.hybrid_certified import audit, completion, diagnostic, exact_tail


def test_full_tail_exact_boundary_not_midp_or_normal():
    assert exact_tail(0,0)==1
    assert exact_tail(5,0)==Fraction(1,32)
    assert exact_tail(4,0)==Fraction(1,16)
    assert completion(5,0,0,0,0,Fraction(1,32))=="accept"
    assert completion(4,0,0,0,0,Fraction(1,20))=="reject"


def test_completion_extrema_match_all_legal_unread_outcomes():
    for b,c,u0,u1,f in product(range(3),range(3),range(3),range(3),range(2)):
        pvalues=[]
        for bits in product((0,1),repeat=u0+u1+2*f):
            pairs=[(0,z) for z in bits[:u0]]+[(1,z) for z in bits[u0:u0+u1]]
            pairs+=list(zip(bits[u0+u1::2],bits[u0+u1+1::2]))
            bb=b+sum(y==0 and z==1 for y,z in pairs)
            cc=c+sum(y==1 and z==0 for y,z in pairs)
            pvalues.append(exact_tail(bb,cc))
        assert min(pvalues)==exact_tail(b+u0+f,c)
        assert max(pvalues)==exact_tail(b,c+u1+f)
        action=completion(b,c,u0,u1,f)
        assert action==("accept" if max(pvalues)<=Fraction(1,20) else
                       "reject" if min(pvalues)>Fraction(1,20) else "continue")


def test_lazy_callbacks_do_not_read_unqueried_outcomes():
    queried=[]
    def child(i):
        queried.append(i)
        return 1
    result=audit([0]*8,child)
    assert result["action"]=="accept" and queried==list(range(5))
    assert result["calls"]==5
    def forbidden(i):raise AssertionError("must not query impossible repair")
    assert audit([1]*12,forbidden)["calls"]==0


def test_fresh_pairs_atomic_two_call_cost_and_complete_stream_equivalence():
    queried=[]
    result=audit([],lambda i:1,fresh_pairs=8,fresh_pair=lambda i:queried.append(i) or (0,1))
    assert result["action"]=="accept"
    assert result["calls"]==2*len(queried) and result["fresh_queried"]==len(queried)


def test_adaptive_child_counterexample_is_not_hidden_by_exact_gate():
    numerator=0
    for a in range(20):
        for b in range(20-a):
            h=19-a-b
            if exact_tail(max(a,b),h)<=Fraction(1,20):
                numerator+=math.factorial(19)//(math.factorial(a)*math.factorial(b)*math.factorial(h))
    assert Fraction(numerator,3**19)==Fraction(20531654,387420489)>Fraction(1,20)


@pytest.mark.parametrize("args", [(-1,0),(True,0),(0,1.5)])
def test_invalid_counts(args):
    with pytest.raises(ValueError):exact_tail(*args)


@pytest.mark.parametrize("seed", [42,43,44])
def test_diagnostic(seed):
    result=diagnostic(seed)
    assert result==diagnostic(seed) and all(result["checks"].values())
    assert result["diagnostic_only"] and result["evaluation_tier"]=="l1_mechanism"


@pytest.mark.parametrize("seed,device", [(True,"cpu"),(-1,"cpu"),(2**32,"cpu"),(42,"cuda")])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)
