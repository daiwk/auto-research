"""MT-STAR frozen actor preference credits/PPO/geographic loss, CPU only.

No CoGeo RQ-VAE, generator, beam/model calls, range estimator or production
recall. Actor log probabilities, observed training positives and ranges are
explicit inputs; beam search scores are NOT actor log probabilities.
"""
from __future__ import annotations

import math
import torch
from torch.nn import functional as F

REQUIRES_GPU_VALIDATION = False


def _logp(value):
    if (not isinstance(value, torch.Tensor) or value.device.type != "cpu" or not value.is_floating_point()
            or value.ndim != 2 or min(value.shape) < 1 or not bool(torch.isfinite(value).all()) or bool((value > 0).any())):
        raise ValueError("finite nonpositive CPU candidate/token actor log probabilities required")
    return value


def positive_prefixes(paths):
    result = {}
    for path in paths:
        for t, token in enumerate(path):
            result.setdefault(tuple(path[:t]), set()).add(token)
    return result


def first_divergences(paths, positives, correct_tokens):
    """Distinct (prefix,positive-child,negative-child) triples.

    The paper does not specify how to select among multiple correct children.
    Require that choice explicitly instead of inventing a tie-breaking method.
    """
    if not isinstance(correct_tokens, dict):
        raise ValueError("explicit positive-child choices required")
    paths = tuple(tuple(p) for p in paths)
    positives = frozenset(tuple(p) for p in positives)
    if not paths or len(set(paths)) != len(paths) or not positives <= set(paths) or len({len(p) for p in paths}) != 1 or any(not p or any(type(v) is not int or v < 0 for v in p) for p in paths):
        raise ValueError("unique uniform integer paths including observed positives required")
    if not positives:
        return ()
    tree, comparisons = positive_prefixes(positives), set()
    for path in paths:
        if path in positives:
            continue
        for t, token in enumerate(path):
            prefix = path[:t]
            if token not in tree.get(prefix, set()):
                chosen = correct_tokens.get(prefix)
                if chosen not in tree.get(prefix, set()):
                    raise ValueError("explicit valid positive-child choice required at divergence")
                comparisons.add((prefix, chosen, token))
                break
    return tuple(sorted(comparisons))


def preference_credits(old_logp, positive_mask, comparisons, old_choice_logp, *, margin_path=0., margin_token=0., tau_path=1., tau_token=1.):
    """Negative gradients of Eq6 with the old actor detached, not optimized losses."""
    _logp(old_logp)
    if (not isinstance(positive_mask, torch.Tensor) or positive_mask.dtype != torch.bool
            or positive_mask.device.type != "cpu" or positive_mask.shape != old_logp.shape[:1]):
        raise ValueError("candidate positive mask required")
    if any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in (margin_path, margin_token)) or any(type(x) not in (int, float) or not math.isfinite(x) or x <= 0 for x in (tau_path, tau_token)):
        raise ValueError("nonnegative margins and positive smoothing scales required")
    leaf = old_logp.detach().clone().requires_grad_(True)
    scores = leaf.sum(1)
    pos, neg = scores[positive_mask], scores[~positive_mask]
    path_loss = tau_path * F.softplus((neg[None, :] - pos[:, None] + margin_path) / tau_path).mean() if len(pos) and len(neg) else leaf.sum() * 0
    path_credit = -torch.autograd.grad(path_loss, leaf)[0].detach()
    token_credits = {}
    unique = tuple(dict.fromkeys(comparisons))
    for prefix, correct, wrong in unique:
        if correct == wrong:
            raise ValueError("distinct positive and negative children required")
        if not isinstance(old_choice_logp, dict) or any((prefix, c) not in old_choice_logp for c in (correct, wrong)):
            raise ValueError("actor choice log probabilities missing at a compared branch")
        values = torch.tensor([old_choice_logp[(prefix, correct)], old_choice_logp[(prefix, wrong)]], dtype=old_logp.dtype, requires_grad=True)
        if not bool(torch.isfinite(values).all()) or bool((values > 0).any()):
            raise ValueError("finite actor choice log probabilities required")
        loss = tau_token * F.softplus((values[1] - values[0] + margin_token) / tau_token) / len(unique)
        gradient = -torch.autograd.grad(loss, values)[0].detach()
        for child, credit in zip((correct, wrong), gradient):
            key = (prefix, child)
            token_credits[key] = token_credits.get(key, 0.) + float(credit)
    return path_credit, token_credits


def bgpo_loss(current_logp, old_logp, fixed_credits, positive_mask, *, distances, valid_geo, radius, clip=.2, nll_weight=1., geo_weight=1.):
    """Eq8-10: direct NLL/GA gradients, fixed-credit clipped PPO, valid denominator."""
    current, old = _logp(current_logp), _logp(old_logp)
    if current.shape != old.shape or not isinstance(fixed_credits, torch.Tensor) or not fixed_credits.is_floating_point() or fixed_credits.shape != current.shape or fixed_credits.requires_grad or fixed_credits.device.type != "cpu" or not bool(torch.isfinite(fixed_credits).all()):
        raise ValueError("aligned actor arrays and detached finite credits required")
    count = len(current)
    for mask in (positive_mask, valid_geo):
        if not isinstance(mask, torch.Tensor) or mask.dtype != torch.bool or mask.device.type != "cpu" or mask.shape != (count,):
            raise ValueError("candidate-length CPU boolean masks required")
    if not isinstance(distances, torch.Tensor) or distances.shape != (count,) or distances.device.type != "cpu" or not bool(torch.isfinite(distances).all()) or bool((distances < 0).any()):
        raise ValueError("finite nonnegative candidate distances required")
    if any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in (radius, nll_weight, geo_weight)) or type(clip) not in (int, float) or not 0 < clip < 1:
        raise ValueError("valid radius, weights and clip interval required")
    ratios = torch.exp(current - old.detach())
    if not bool(torch.isfinite(ratios).all()):
        raise ValueError("probability ratio overflow")
    ppo = -torch.minimum(ratios * fixed_credits, ratios.clamp(1 - clip, 1 + clip) * fixed_credits).mean()
    scores = current.sum(1)
    nll = -scores[positive_mask].mean() if bool(positive_mask.any()) else current.sum() * 0
    out = valid_geo & ~positive_mask & (distances > radius)
    if bool(out.any()) and bool((scores[out] >= 0).any()):
        raise ValueError("unit-probability outlier has infinite unlikelihood")
    geo = -torch.log(-torch.expm1(scores[out])).sum() / valid_geo.sum() if bool(out.any()) else current.sum() * 0
    return {"total": ppo + nll_weight * nll + geo_weight * geo, "ppo": ppo, "nll": nll, "geo": geo}


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("CPU-only unsigned32 seed required")
    gen = torch.Generator().manual_seed(seed)
    paths, positives = ((0, 0), (0, 1), (1, 0)), ((0, 0), (0, 1))
    q = first_divergences(paths, positives, {(): 0})
    prefixes = sorted({sid[:t] for sid in paths for t in range(len(sid))})
    actor = {p: torch.randn(2, generator=gen, dtype=torch.float64, requires_grad=True) for p in prefixes}
    choices = {p: torch.log_softmax(value, dim=0) for p, value in actor.items()}
    current = torch.stack([torch.stack([choices[sid[:t]][c] for t, c in enumerate(sid)]) for sid in paths])
    old = current.detach().clone()
    mask = torch.tensor([True, True, False])
    old_choices = {(p, c): float(values[c].detach()) for p, values in choices.items() for c in (0, 1)}
    path, token = preference_credits(old, mask, q, old_choices)
    credit = path.clone()
    for i, sid in enumerate(paths):
        for t, c in enumerate(sid):
            credit[i, t] += token.get((sid[:t], c), 0.)
    result = bgpo_loss(current, old, credit, mask, distances=torch.tensor([100., 2., 20.]), valid_geo=torch.tensor([True, True, True]), radius=10.)
    result["total"].backward()
    expected_geo = -torch.log1p(-torch.exp(old[2].sum())) / 3
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"one_first_divergence": q == (((), 0, 1),), "old_actor_credit_detached": not path.requires_grad,
                       "positive_credit_positive": bool((path[:2] > 0).all()), "negative_credit_negative": bool((path[2] < 0).all()),
                       "geo_uses_all_valid_denominator": bool(torch.allclose(result["geo"].detach(), expected_geo)),
                       "actual_shared_prefix_actor_gradient": all(v.grad is not None and bool(torch.isfinite(v.grad).all()) for v in actor.values())},
            "metrics": {k + "_loss": float(v.detach()) for k, v in result.items()}}
