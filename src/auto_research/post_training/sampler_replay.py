"""Sampler Replay STE, recorded expert routing and ATW, 2611.41862v1 §3.

CPU autograd mechanisms only; no vLLM, quantized model, rollout engine or RLVR.
Recorded tensors must correspond to identical prefixes/positions, supplied by
the caller. ATW is the paper's heuristic, not an unbiasedness guarantee.
"""
from __future__ import annotations
import math
import torch

REQUIRES_GPU_VALIDATION=False


def _tensor(x,name):
    if (not isinstance(x,torch.Tensor) or x.device.type!="cpu" or not x.is_floating_point()
            or not x.numel() or not torch.isfinite(x).all()):
        raise ValueError(f"{name}: finite floating CPU tensor required")


def replay(live,recorded):
    """Bit-preserving author implementation of the paper's STE expression.

    clone/copy under no_grad preserves recorded forward bits and identity
    trainer Jacobian, avoiding cancellation in live+sg(recorded-live).
    """
    _tensor(live,"live");_tensor(recorded,"recorded")
    if live.shape!=recorded.shape or live.dtype!=recorded.dtype:
        raise ValueError("matching shapes/dtypes required")
    result=live.clone()
    with torch.no_grad():
        result.copy_(recorded)
    return result


def trust_weights(live_states,recorded_states,threshold=.3):
    """Eqs6–7: detached maximum layer cosine distance, per token."""
    _tensor(live_states,"live states");_tensor(recorded_states,"recorded states")
    if (live_states.shape!=recorded_states.shape or live_states.ndim<3
            or live_states.dtype!=recorded_states.dtype or not math.isfinite(threshold) or threshold<=0):
        raise ValueError("[layers,...tokens,width] states and positive threshold required")
    cutoff=torch.tensor(threshold,dtype=live_states.dtype,device="cpu")
    if not torch.isfinite(cutoff) or cutoff<=0:
        raise ValueError("threshold must be representable as positive finite in the state dtype")
    a,b=live_states.detach(),recorded_states.detach()
    # Finite states may overflow squared norms/products. Per-vector rescaling
    # preserves cosine while keeping both normalizations representable.
    sa,sb=a.abs().amax(-1,keepdim=True),b.abs().amax(-1,keepdim=True)
    if (sa==0).any() or (sb==0).any():
        raise ValueError("cosine distance undefined for zero states")
    a,b=a/sa,b/sb
    a,b=a/a.norm(dim=-1,keepdim=True),b/b.norm(dim=-1,keepdim=True)
    distances=1-(a*b).sum(-1).clamp(-1,1)
    return (1-distances.max(0).values/cutoff).clamp_min(0).detach()


def policy_loss(trainer_logits,sampler_logits,tokens,advantages,*,weights=None,centered=False):
    """Token-mean loss; optional detached ATW. Full-vocab SC iff centered."""
    _tensor(trainer_logits,"trainer logits");_tensor(sampler_logits,"sampler logits")
    _tensor(advantages,"advantages")
    if trainer_logits.shape!=sampler_logits.shape or trainer_logits.ndim<2:
        raise ValueError("matching token/vocabulary logits required")
    shape=trainer_logits.shape[:-1]
    if (not isinstance(tokens,torch.Tensor) or tokens.device.type!="cpu" or tokens.dtype!=torch.int64
            or tokens.shape!=shape or advantages.shape!=shape or (tokens<0).any()
            or (tokens>=trainer_logits.shape[-1]).any()):
        raise ValueError("aligned token IDs and advantages required")
    a=advantages.detach()
    if weights is not None:
        _tensor(weights,"weights")
        if weights.shape!=shape or ((weights<0)|(weights>1)).any():
            raise ValueError("one trust weight in[0,1] per token")
        a=a*weights.detach()
    if centered:
        logs=trainer_logits.log_softmax(-1)
        if not torch.isfinite(logs).all():
            raise ValueError("log probabilities are not representable in the supplied dtype")
        score=logs.gather(-1,tokens[...,None]).squeeze(-1)-(sampler_logits.detach().softmax(-1)*logs).sum(-1)
    else:
        logs=replay(trainer_logits,sampler_logits).log_softmax(-1)
        if not torch.isfinite(logs).all():
            raise ValueError("log probabilities are not representable in the supplied dtype")
        score=logs.gather(-1,tokens[...,None]).squeeze(-1)
    loss=-(a*score).mean()
    if not torch.isfinite(loss):
        raise ValueError("policy loss is not finite in the supplied dtype")
    return loss


def routed_experts(inputs,experts,recorded_routes,gate_weights):
    """R3 choice kernel: execute recorded expert IDs, not current top-k IDs.

    Gate weights are supplied trainer values and retain their gradient; this
    kernel does not pretend to implement an inference-engine router.
    """
    _tensor(inputs,"inputs");_tensor(gate_weights,"gate weights")
    if (inputs.ndim!=2 or not isinstance(recorded_routes,torch.Tensor)
            or recorded_routes.device.type!="cpu" or recorded_routes.dtype!=torch.int64
            or recorded_routes.ndim!=2 or recorded_routes.shape!=gate_weights.shape
            or len(inputs)!=len(recorded_routes) or not experts
            or (recorded_routes<0).any() or (recorded_routes>=len(experts)).any()
            or (gate_weights<0).any() or not torch.allclose(gate_weights.sum(-1),torch.ones(len(inputs),dtype=gate_weights.dtype))):
        raise ValueError("aligned recorded expert choices and normalized trainer gate weights required")
    if any(len(set(row.tolist()))!=len(row) for row in recorded_routes):
        raise ValueError("duplicate expert choice")
    outputs=[]
    for i in range(len(inputs)):
        outputs.append(sum(gate_weights[i,j]*experts[int(expert)](inputs[i]) for j,expert in enumerate(recorded_routes[i])))
    return torch.stack(outputs)


def diagnostic(seed=42,device="cpu"):
    if type(seed) is not int or not 0<=seed<2**32 or device!="cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    g=torch.Generator().manual_seed(seed)
    trainer=torch.randn(4,7,generator=g,dtype=torch.float64,requires_grad=True)
    sampler=torch.randn(4,7,generator=g,dtype=torch.float64,requires_grad=True)
    tokens=torch.tensor([0,1,2,3]);advantages=torch.tensor([1.,-.5,.2,1.],dtype=torch.float64)
    loss=policy_loss(trainer,sampler,tokens,advantages)
    grad=torch.autograd.grad(loss,trainer)[0]
    centered=policy_loss(trainer,sampler,tokens,advantages,centered=True)
    grad_sc=torch.autograd.grad(centered,trainer)[0]
    expected=advantages[:,None]*(sampler.detach().softmax(-1)-torch.nn.functional.one_hot(tokens,7))/4
    states=torch.randn(2,4,3,generator=g,dtype=torch.float64,requires_grad=True)
    weights=trust_weights(states,states)
    out=replay(states,states.detach()+1)
    backward=torch.autograd.grad(out.sum(),states)[0]
    return {"seed":seed,"device":"cpu","evaluation_tier":"l1_mechanism","diagnostic_only":True,
            "formal_comparison":False,"promotion_eligible":False,
            "checks":{"score_centering_gradient_equivalent":bool(torch.allclose(grad,grad_sc)),
                      "analytic_gradient":bool(torch.allclose(grad,expected)),
                      "recorded_forward_exact":bool(torch.equal(out,states.detach()+1)),
                      "trainer_identity_jacobian":bool(torch.equal(backward,torch.ones_like(states))),
                      "recorded_frozen":sampler.grad is None,
                      "atw_full_for_aligned_states":bool(torch.allclose(weights,torch.ones_like(weights))) and not weights.requires_grad},
            "metrics":{"gradient_norm":float(grad.norm()),"score_centering_gradient_error":float((grad-grad_sc).abs().max())}}
