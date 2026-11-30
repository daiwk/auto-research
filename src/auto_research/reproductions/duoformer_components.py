"""DuoFormer Eq11/13/21-26 CPU mechanisms, not the full recommender.

No feature encoder, learned gates, attention backbone, data or training loop.
The caller supplies task gradients and learned low-rank factors. Undefined
zero-norm cosine states are rejected, not silently converted to agreement.
"""
from __future__ import annotations

import math
import random

REQUIRES_GPU_VALIDATION = False


def _real(value, name, *, minimum=None):
    if type(value) not in (int, float):
        raise ValueError(f"{name} must be a finite real, not bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds finite range") from exc
    if not math.isfinite(result) or (minimum is not None and result < minimum):
        raise ValueError(f"invalid {name}")
    return result


def _vector(value):
    if isinstance(value, (str, bytes)):
        raise ValueError("nonempty finite vector required")
    try:
        result = tuple(_real(x, "vector entry") for x in value)
    except TypeError as exc:
        raise ValueError("nonempty finite vector required") from exc
    if not result:
        raise ValueError("nonempty finite vector required")
    return result


def role_mask(features: int, tasks: int, facets: int, *, causal_hubs: bool = False):
    """Eq11, rows=queries, columns=keys; True means allowed.

    Ordering is all S, all H, then task-major F. Causal H uses task index order.
    In particular H cannot directly query S, and F cannot query foreign H/F.
    """
    if any(type(v) is not int or v < 1 for v in (features, tasks, facets)) or type(causal_hubs) is not bool:
        raise ValueError("positive integer counts and explicit boolean hub mode required")
    tokens = [("S", None)] * features + [("H", t) for t in range(tasks)]
    tokens += [("F", t) for t in range(tasks) for _ in range(facets)]
    def allowed(query, key):
        qr, qt = query
        kr, kt = key
        if qr == "S":
            return kr == "S"
        if qr == "H":
            return (kr == "H" and (not causal_hubs or kt <= qt)) or (kr == "F" and kt == qt)
        return kr == "S" or kt == qt
    return tuple(tuple(allowed(q, k) for k in tokens) for q in tokens)


def low_rank_increment(feature, down, up, gate, *, alpha):
    """Eq13 with an explicitly supplied bounded learned gamma, not a gate model."""
    x, gamma = _vector(feature), _vector(gate)
    try:
        a, b = tuple(_vector(row) for row in down), tuple(_vector(row) for row in up)
    except TypeError as exc:
        raise ValueError("rectangular low-rank matrices required") from exc
    rank = len(gamma)
    if (len(a) != len(x) or any(len(row) != rank for row in a)
            or len(b) != rank or not b or len({len(row) for row in b}) != 1
            or any(abs(v) > 1 for v in gamma)):
        raise ValueError("factor shapes or tanh gate bounds differ")
    scale = _real(alpha, "alpha", minimum=0) / rank
    hidden = [math.fsum(x[i] * a[i][j] for i in range(len(x))) * gamma[j] for j in range(rank)]
    return tuple(_real(scale * math.fsum(hidden[j] * b[j][k] for j in range(rank)), "increment")
                 for k in range(len(b[0])))


def _state(value, *, normalized):
    try:
        out = tuple(tuple(_vector(v) for v in task) for task in value)
    except TypeError as exc:
        raise ValueError("task-feature-vector tensor required") from exc
    if (len(out) < 2 or not out[0] or any(len(t) != len(out[0]) for t in out)
            or len({len(v) for t in out for v in t}) != 1):
        raise ValueError("at least two aligned tasks, features and vector dimensions required")
    if normalized and any(math.hypot(*v) > 1 + 1e-12 for task in out for v in task):
        raise ValueError("previous normalized EMA must have norm <= 1")
    return out


def ema_signatures(previous, gradients, *, beta, epsilon):
    """Eq21; beta/epsilon are explicit because v1 gives no default values."""
    old, raw = _state(previous, normalized=True), _state(gradients, normalized=False)
    beta, epsilon = _real(beta, "beta", minimum=0), _real(epsilon, "epsilon", minimum=0)
    if beta >= 1 or epsilon == 0 or (len(old), len(old[0]), len(old[0][0])) != (len(raw), len(raw[0]), len(raw[0][0])):
        raise ValueError("aligned state, beta in [0,1), epsilon > 0 required")
    def update(before, gradient):
        magnitude = max(abs(v) for v in gradient)
        if magnitude == 0:
            unit = (0.,) * len(gradient)
        else:
            scaled = tuple(v / magnitude for v in gradient)
            denominator = math.hypot(*scaled) + epsilon / magnitude
            unit = tuple(v / denominator for v in scaled)
        return tuple(beta * a + (1 - beta) * b for a, b in zip(before, unit))
    return tuple(tuple(update(a, b) for a, b in zip(ot, rt)) for ot, rt in zip(old, raw))


def routing_coefficients(previous, *, tau=.25, rho=1.):
    """Eqs22-24/26 using previous-step EMA and equal other-task weights.

    Returns (shared coefficient, low-rank coefficient) per task/feature. A
    zero signature/consensus has undefined cosine in v1 and is rejected.
    """
    state = _state(previous, normalized=True)
    tau, rho = _real(tau, "tau", minimum=0), _real(rho, "rho", minimum=0)
    if tau == 0:
        raise ValueError("tau must be positive")
    result = []
    for t, task in enumerate(state):
        values = []
        for i, signature in enumerate(task):
            consensus = tuple(math.fsum(other[i][j] for u, other in enumerate(state) if u != t)
                              for j in range(len(signature)))
            left, right = math.hypot(*signature), math.hypot(*consensus)
            if left == 0 or right == 0:
                raise ValueError("zero-norm signature/consensus: v1 cosine is undefined")
            cosine = max(-1., min(1., math.fsum((x / left) * (y / right) for x, y in zip(signature, consensus))))
            agreement = math.exp(-max(0., -cosine) / tau)
            values.append((agreement, 1 + rho * (1 - agreement)))
        result.append(tuple(values))
    return tuple(result)


def cdgr_step(previous, gradients, *, beta, epsilon, tau=.25, rho=1.):
    """Current routing first, then collect new EMA for the next step; no mutation."""
    coefficients = routing_coefficients(previous, tau=tau, rho=rho)
    updated = ema_signatures(previous, gradients, beta=beta, epsilon=epsilon)
    return coefficients, updated


def gradient_route(tensor, coefficient):
    """Actual Eq25 stop-gradient graph, explicitly CPU-only, no trainer."""
    import torch
    a = _real(coefficient, "routing coefficient", minimum=0)
    if (not isinstance(tensor, torch.Tensor) or tensor.device.type != "cpu"
            or not tensor.is_floating_point() or not bool(torch.isfinite(tensor).all())):
        raise ValueError("finite floating-point CPU tensor required")
    detached = tensor.detach()
    return detached + a * (tensor - detached)


def diagnostic(seed=42, device="cpu"):
    import torch
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("unsigned 32-bit seed and CPU-only execution required")
    rng = random.Random(seed)
    prior = (((1., 0.),), ((-1., 0.),))
    current = (((rng.uniform(.2, .8), .1),), ((.5, .2),))
    coefficients, updated = cdgr_step(prior, current, beta=.5, epsilon=1e-8)
    shared, adapted = coefficients[0][0]
    x, delta = (torch.tensor([v], dtype=torch.float64, requires_grad=True) for v in (2., .5))
    output = gradient_route(x, shared) + gradient_route(delta, adapted)
    output.sum().backward()
    mask = role_mask(2, 2, 2)
    checks = {
        "feature_queries_block_task_tokens": all(not x for x in mask[0][2:]),
        "hub_cannot_directly_query_features": not any(mask[2][:2]),
        "facets_do_not_query_foreign_hubs": not mask[4][3],
        "opposed_gradients_attenuate_shared": math.isclose(shared, math.exp(-4)),
        "low_rank_gradient_amplified": math.isclose(adapted, 2 - shared),
        "routing_preserves_forward": output.item() == 2.5,
        "actual_backward_shared_scaled": math.isclose(x.grad.item(), shared),
        "actual_backward_adaptation_scaled": math.isclose(delta.grad.item(), adapted),
        "current_gradients_do_not_change_current_routes": coefficients == routing_coefficients(prior),
        "ema_is_new_state": updated != prior and prior[0][0] == (1., 0.),
        "zero_gates_disable_adaptation": low_rank_increment([1., 2.], [[1.], [1.]], [[2., 3.]], [0.], alpha=8) == (0., 0.),
    }
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": checks, "metrics": {"shared_gradient_factor": shared,
                "adaptation_gradient_factor": adapted, "forward_value": output.item(),
                "ema_first_component": updated[0][0][0]}}
