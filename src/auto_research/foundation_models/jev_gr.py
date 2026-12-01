"""Jev-GR catalog-fork loss/decoding; no Qwen/OpenJev or learned scorer.

The academic decision-model application is not an eligible industrial A/B
reproduction. Caller-supplied logits never establish pretrained capabilities.
"""
from __future__ import annotations

import math
import random
import torch

REQUIRES_GPU_VALIDATION = False


class Catalog:
    def __init__(self, codes):
        if not isinstance(codes, dict) or not codes or any(type(i) is not int or i < 0 for i in codes):
            raise ValueError("nonempty integer-ID catalog required")
        values = {i: tuple(code) for i, code in codes.items()}
        lengths = {len(v) for v in values.values()}
        if len(lengths) != 1 or not next(iter(lengths)) or any(type(c) is not int or c < 0 for v in values.values() for c in v):
            raise ValueError("uniform nonempty integer semantic codes required")
        groups = {}
        for i in sorted(values):
            groups.setdefault(values[i], []).append(i)
        suffix = any(len(ids) > 1 for ids in groups.values())
        self.paths = {i: code + ((groups[code].index(i),) if suffix else ()) for i, code in values.items()}
        self.depth = len(next(iter(self.paths.values())))
        self.descendants = {}
        self.children = {}
        for i, path in self.paths.items():
            for t in range(self.depth + 1):
                self.descendants.setdefault(path[:t], set()).add(i)
                if t < self.depth:
                    self.children.setdefault(path[:t], set()).add(path[t])
        self.children = {p: tuple(sorted(c)) for p, c in self.children.items()}

    def forks(self, item):
        path = self.paths[item]
        return tuple(len(self.children[path[:t]]) > 1 for t in range(self.depth))

    def beam(self, score_logits, *, seen=(), width=20):
        """Normalize all children BEFORE removing fully seen subtrees, Eq10."""
        if type(width) is not int or width < 1:
            raise ValueError("positive beam width required")
        seen = set(seen)
        if not seen <= self.paths.keys():
            raise ValueError("seen IDs must belong to catalog")
        beam = [((), 0.)]
        for _ in range(self.depth):
            extended = []
            for prefix, log_score in beam:
                children = self.children[prefix]
                logits = score_logits(prefix, children)
                if not isinstance(logits, dict) or set(logits) != set(children) or any(type(v) not in (int, float) or not math.isfinite(v) for v in logits.values()):
                    raise ValueError("explicit finite logits for ALL legal children required")
                maximum = max(logits.values())
                log_z_shifted = math.log(math.fsum(math.exp(v - maximum) for v in logits.values()))
                for child in children:
                    path = prefix + (child,)
                    if self.descendants[path] - seen:
                        extended.append((path, log_score + (logits[child] - maximum) - log_z_shifted))
            beam = sorted(extended, key=lambda v: (-v[1], v[0]))[:width]
        by_path = {path: i for i, path in self.paths.items()}
        return tuple((by_path[path], score) for path, score in beam)


def fork_loss(log_probabilities, branching):
    """Eq9 equal example mean, not global mean over all branching tokens."""
    p, mask = log_probabilities, branching
    if (not isinstance(p, torch.Tensor) or p.device.type != "cpu" or not p.is_floating_point()
            or p.ndim != 2 or min(p.shape) < 1 or not bool(torch.isfinite(p).all()) or bool((p > 0).any())
            or not isinstance(mask, torch.Tensor) or mask.dtype != torch.bool or mask.device.type != "cpu" or mask.shape != p.shape):
        raise ValueError("finite nonpositive CPU log-probability B,D and matching bool mask required")
    if bool((p[~mask].abs() > 1e-12).any()):
        raise ValueError("singleton catalog transitions must have zero log probability")
    return (-p.sum(1) / mask.sum(1).clamp_min(1)).mean()


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("CPU-only unsigned32 seed required")
    rng = random.Random(seed)
    catalog = Catalog({0: (0, 0), 1: (0, 0), 2: (1, 0)})
    offsets = {(p, c): rng.uniform(-.1, .1) for p, children in catalog.children.items() for c in children}
    logits = lambda prefix, children: {c: .1 * c + offsets[(prefix, c)] for c in children}
    ranked = catalog.beam(logits, seen={0}, width=3)
    p = torch.tensor([[-.4, 0., -.6], [-.8, 0., 0.]], dtype=torch.float64, requires_grad=True)
    mask = torch.tensor([[True, False, True], [True, False, False]])
    loss = fork_loss(p, mask)
    loss.backward()
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"uniform_collision_suffix": catalog.depth == 3,
                       "seen_not_returned": 0 not in {i for i, _ in ranked},
                       "all_unseen_returned": {i for i, _ in ranked} == {1, 2},
                       "equal_example_normalization": abs(loss.item() - .65) < 1e-12,
                       "fork_gradient": abs(p.grad[0, 0].item() + .25) < 1e-12},
            "metrics": {"fork_loss": loss.item(), "unseen_leaves": float(len(ranked)), "sid_depth": float(catalog.depth)}}
