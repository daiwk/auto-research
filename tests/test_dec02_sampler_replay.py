import pytest
import torch
from auto_research.post_training.sampler_replay import diagnostic,policy_loss,replay,routed_experts,trust_weights


def test_replay_bit_preserving_forward_identity_backward_and_frozen_record():
    live=torch.tensor([1e20,-1e20,3.],requires_grad=True)
    recorded=torch.tensor([1.,2.,-4.],requires_grad=True)
    out=replay(live,recorded);assert torch.equal(out,recorded)
    out.sum().backward()
    assert torch.equal(live.grad,torch.ones(3)) and recorded.grad is None


def test_score_centering_full_vocabulary_gradient_equivalence_and_constant_drift():
    z=torch.tensor([[.2,-1.,2.]],dtype=torch.float64,requires_grad=True)
    q=torch.tensor([[-1.,.4,.1]],dtype=torch.float64,requires_grad=True)
    advantages=torch.tensor([1.],dtype=torch.float64)
    replay_grad=torch.zeros_like(z);naive_grad=torch.zeros_like(z)
    for y in range(3):
        token=torch.tensor([y]);weight=q.detach().softmax(-1)[0,y]
        a=policy_loss(z,q,token,advantages);b=policy_loss(z,q,token,advantages,centered=True)
        ga=torch.autograd.grad(a,z)[0];gb=torch.autograd.grad(b,z)[0]
        assert torch.allclose(ga,gb)
        replay_grad+=weight*ga
        naive_grad+=weight*torch.autograd.grad(-z.log_softmax(-1)[0,y],z)[0]
    assert replay_grad.abs().max()<1e-14
    assert naive_grad.abs().max()>.1


def test_atw_uses_max_layer_distance_and_stops_weight_gradient():
    a=torch.tensor([[[1.,0.],[1.,0.]],[[1.,0.],[1.,0.]]],requires_grad=True)
    b=a.detach().clone();b[1,1]=torch.tensor([-1.,0.])
    w=trust_weights(a,b,threshold=.3)
    assert w.tolist()==[1.,0.] and not w.requires_grad
    with pytest.raises(ValueError):trust_weights(a,torch.zeros_like(b))


def test_recorded_routing_executes_only_recorded_expert_and_trains_selected_parameters():
    experts=[torch.nn.Linear(2,2,bias=False) for _ in range(3)]
    inputs=torch.ones(1,2,requires_grad=True);routes=torch.tensor([[2]],dtype=torch.int64)
    weights=torch.ones(1,1,requires_grad=True)
    out=routed_experts(inputs,experts,routes,weights)
    assert torch.equal(out,experts[2](inputs))
    out.sum().backward()
    assert experts[0].weight.grad is None and experts[1].weight.grad is None
    assert experts[2].weight.grad is not None and weights.grad is not None


@pytest.mark.parametrize('seed',[42,43,44])
def test_diagnostic(seed):assert all(diagnostic(seed)['checks'].values())


@pytest.mark.parametrize('seed,device',[(True,'cpu'),(-1,'cpu'),(2**32,'cpu'),(42,'cuda')])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)


@pytest.mark.parametrize('dtype,value',[(torch.float64,1e308),(torch.float32,3e38)])
def test_atw_finite_extreme_states_do_not_silently_overflow(dtype,value):
    a=torch.full((2,3,4),value,dtype=dtype)
    assert torch.allclose(trust_weights(a,a),torch.ones(3,dtype=dtype),atol=1e-6)
    assert torch.equal(trust_weights(a,-a),torch.zeros(3,dtype=dtype))


@pytest.mark.parametrize('centered',[False,True])
@pytest.mark.parametrize('dtype,value',[(torch.float64,1e308),(torch.float32,3e38)])
def test_policy_rejects_unrepresentable_logprob_instead_of_nan(centered,dtype,value):
    logits=torch.tensor([[value,-value]],dtype=dtype,requires_grad=True)
    with pytest.raises(ValueError,match='not representable'):
        policy_loss(logits,logits.detach(),torch.tensor([0]),torch.ones(1,dtype=dtype),centered=centered)


def test_replay_actual_bfloat16_forward_bits_and_backward():
    live=torch.tensor([1e20,-1e20],dtype=torch.bfloat16,requires_grad=True)
    saved=torch.tensor([1.,-4.],dtype=torch.bfloat16,requires_grad=True)
    out=replay(live,saved)
    assert torch.equal(out,saved)
    out.sum().backward()
    assert torch.equal(live.grad,torch.ones_like(live)) and saved.grad is None


def test_atw_intermediate_weight_and_maximum_layer():
    a=torch.tensor([[[1.,0.]],[[1.,0.]]],dtype=torch.float64,requires_grad=True)
    b=torch.tensor([[[.9,(1-.9**2)**.5]],[[.8,.6]]],dtype=torch.float64)
    assert trust_weights(a,b,threshold=.4).item()==pytest.approx(.5)
    assert not trust_weights(a,b).requires_grad


def test_invalid_state_shapes_and_logit_advantage_alignment():
    with pytest.raises(ValueError):trust_weights(torch.ones(2,3),torch.ones(2,3))
    with pytest.raises(ValueError):policy_loss(torch.ones(2,3),torch.ones(2,3),torch.tensor([0,1]),torch.ones(1))


@pytest.mark.parametrize('threshold',[1e-300,1e300])
def test_atw_rejects_threshold_not_representable_in_state_dtype(threshold):
    a=torch.tensor([[[1.,0.]]],dtype=torch.float32)
    with pytest.raises(ValueError,match='representable'):
        trust_weights(a,a,threshold)
