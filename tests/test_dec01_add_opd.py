import math

import pytest
import torch

from auto_research.post_training.adaptive_decoupled_distillation import add_loss, diagnostic


def manual_loss(student,teacher,k,weight=.7):
    p,q=student.softmax(-1),teacher.softmax(-1)
    selected=student.topk(k).indices
    mass_s=[];mass_t=[];conditional=0.
    for sign in (True,False):
        idx=[int(i) for i in selected if bool(q[i]>=p[i])==sign]
        if not idx:continue
        ws,wt=p[idx].sum(),q[idx].sum()
        mass_s.append(ws);mass_t.append(wt)
        ps,pt=p[idx]/ws,q[idx]/wt
        conditional+=weight*max(float(ws.detach()),float(wt.detach()))*(ps*(ps/pt).log()).sum()
    if k<len(p):
        mass_s.append(1-p[selected].sum());mass_t.append(1-q[selected].sum())
    return sum(x*(x/y).log() for x,y in zip(mass_s,mass_t))+conditional


def test_exact_topk_tail_sign_regions_match_independent_formula():
    student=torch.tensor([1.,2.,-.3,.4,1.5],dtype=torch.float64,requires_grad=True)
    teacher=torch.tensor([2.,1.,.5,-.2,.2],dtype=torch.float64,requires_grad=True)
    for k in [1,3,5]:
        assert float(add_loss(student,teacher,top_k=k).detach())==pytest.approx(float(manual_loss(student,teacher,k).detach()))
    add_loss(student,teacher,top_k=3).backward()
    assert teacher.grad is None and torch.isfinite(student.grad).all()


def test_identical_distribution_empty_negative_region_has_finite_zero_gradient():
    student=torch.tensor([1.,2.,3.,4.],dtype=torch.float64,requires_grad=True)
    loss=add_loss(student,student,top_k=3)
    loss.backward()
    assert abs(float(loss.detach()))<1e-14
    assert torch.isfinite(student.grad).all() and student.grad.abs().max()<1e-14


def test_detached_weights_remove_mass_shortcut_not_mass_calibration():
    s=torch.tensor([1.,2.,-.3,.4,1.5],dtype=torch.float64,requires_grad=True)
    t=torch.tensor([2.,1.,.5,-.2,.2],dtype=torch.float64)
    a=add_loss(s,t,top_k=4);g=torch.autograd.grad(a,s)[0]
    b=add_loss(s,t,top_k=4,detach_weights=False);g_bad=torch.autograd.grad(b,s)[0]
    assert a==b and not torch.allclose(g,g_bad)
    # Reconstruct one fixed update objective with detached original weights.
    p,q=s.softmax(-1),t.softmax(-1);selected=s.detach().topk(4).indices
    original_weights=[]
    for mask in [q[selected]>=p[selected],q[selected]<p[selected]]:
        original_weights.append(torch.maximum(p[selected][mask].sum(),q[selected][mask].sum()).detach())
    assert all(not x.requires_grad for x in original_weights)
    assert g.abs().sum()>0


def test_full_vocabulary_kl_decomposition_with_student_mass_weights():
    s=torch.tensor([1.,2.,-.3,.4],dtype=torch.float64)
    t=torch.tensor([2.,1.,.5,-.2],dtype=torch.float64)
    p,q=s.softmax(-1),t.softmax(-1)
    total=0.
    for mask in [q>=p,q<p]:
        ws,wt=p[mask].sum(),q[mask].sum()
        ps,pt=p[mask]/ws,q[mask]/wt
        total+=ws*(ws/wt).log()+ws*(ps*(ps/pt).log()).sum()
    assert float(total)==pytest.approx(float((p*(p/q).log()).sum()))
    assert not torch.allclose(add_loss(s,t,top_k=4),total)


@pytest.mark.parametrize("k", [0,6,True,1.5])
def test_invalid_topk(k):
    with pytest.raises(ValueError):add_loss(torch.ones(5),torch.zeros(5),top_k=k)


def test_invalid_logits_and_weight():
    for a,b in [(torch.ones(3),torch.ones(4)),(torch.ones(3,dtype=torch.int64),torch.ones(3)),
                (torch.tensor([float("inf")]),torch.ones(1))]:
        with pytest.raises(ValueError):add_loss(a,b,top_k=1)
    with pytest.raises(ValueError):add_loss(torch.ones(3),torch.zeros(3),top_k=1,alignment_weight=0)


@pytest.mark.parametrize("dtype,limit", [(torch.float64,1e308),(torch.float32,3e38)])
@pytest.mark.parametrize("extreme_teacher", [False,True])
def test_finite_extreme_logit_range_is_explicitly_rejected(dtype,limit,extreme_teacher):
    extreme=torch.tensor([limit,-limit,0.],dtype=dtype)
    ordinary=torch.tensor([0.,1.,2.],dtype=dtype)
    s,t=(ordinary,extreme) if extreme_teacher else (extreme,ordinary)
    assert torch.isfinite(s).all() and torch.isfinite(t).all()
    with pytest.raises(ValueError,match="log-probability overflow"):
        add_loss(s,t,top_k=2)


@pytest.mark.parametrize("dtype,limit", [(torch.float64,1e308),(torch.float32,3e38)])
def test_large_equal_finite_logits_do_not_overflow_connected_zero(dtype,limit):
    student=torch.full((3,),limit,dtype=dtype,requires_grad=True)
    teacher=torch.full((3,),limit,dtype=dtype)
    loss=add_loss(student,teacher,top_k=2)
    loss.backward()
    assert torch.isfinite(loss) and abs(float(loss.detach()))<1e-6
    assert torch.isfinite(student.grad).all() and student.grad.abs().max()<1e-6


@pytest.mark.parametrize("seed", [42,43,44])
def test_diagnostic(seed):
    result=diagnostic(seed)
    assert result==diagnostic(seed) and all(result["checks"].values())
    assert result["diagnostic_only"] and all(math.isfinite(x) for x in result["metrics"].values())


@pytest.mark.parametrize("seed,device", [(True,"cpu"),(-1,"cpu"),(2**32,"cpu"),(42,"cuda")])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)
