"""AbstentionOPSD Eqs.1--3 over externally aligned CPU logits.

L1 mathematical diagnostic only: no tokenizer, LM, rollout, answer key or judge.
The caller supplies matching student/teacher prefixes and completion masks;
this kernel cannot authenticate their origin or detect missing premises.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

import torch

REQUIRES_GPU_VALIDATION = False


def _tensor(value: torch.Tensor, name: str) -> None:
    if (not isinstance(value, torch.Tensor) or value.device.type != "cpu"
            or not value.is_floating_point() or not torch.isfinite(value).all()):
        raise ValueError(f"{name} must be a finite floating CPU tensor")


def _batch(student: torch.Tensor, teacher: torch.Tensor, completion: torch.Tensor) -> None:
    _tensor(student, "student logits")
    _tensor(teacher, "teacher logits")
    if student.ndim != 3 or min(student.shape) < 1 or student.shape[-1] < 2:
        raise ValueError("logits must have nonempty [rollout, token, vocabulary>=2] shape")
    if teacher.shape != student.shape:
        raise ValueError("teacher and student must score the same prefix/vocabulary shape")
    if (not isinstance(completion, torch.Tensor) or completion.device.type != "cpu"
            or completion.dtype != torch.bool or completion.shape != student.shape[:2]
            or not completion.any(dim=1).all()):
        raise ValueError("completion mask must be CPU bool with at least one token per rollout")


def token_reverse_kl(student: torch.Tensor, teacher: torch.Tensor) -> torch.Tensor:
    """Full-vocabulary D_KL(student || frozen teacher), not sampled-token KL."""
    _tensor(student, "student logits")
    _tensor(teacher, "teacher logits")
    if student.shape != teacher.shape or student.ndim < 1 or student.shape[-1] < 2:
        raise ValueError("matching vocabulary dimensions >=2 are required")
    # FP64 is an explicit local numerical choice; the paper chunks exact FP32 KL.
    log_p = student.to(torch.float64).log_softmax(-1)
    log_q = teacher.detach().to(torch.float64).log_softmax(-1)
    return (log_p.exp() * (log_p - log_q)).sum(-1)


def reverse_kl_loss(student: torch.Tensor, teacher: torch.Tensor,
                    completion: torch.Tensor) -> torch.Tensor:
    """Eq.1: mean token KL inside each completion, then equal rollout mean."""
    _batch(student, teacher, completion)
    kl = token_reverse_kl(student, teacher)
    return ((kl * completion).sum(1) / completion.sum(1)).mean()


@dataclass(frozen=True)
class ExampleRollouts:
    student: torch.Tensor
    teacher: torch.Tensor
    completion: torch.Tensor
    closed_think: tuple[bool, ...]


def disagreement_score(batch: ExampleRollouts) -> float:
    """Eq.3 at caller-asserted step zero: four naturally closed rollouts.

    This does not inspect text or certify that inputs came from theta_0.
    No answerability label, expected answer or verification signal is accepted.
    """
    if not isinstance(batch, ExampleRollouts):
        raise ValueError("ExampleRollouts is required")
    _batch(batch.student, batch.teacher, batch.completion)
    if (batch.student.shape[0] != 4 or type(batch.closed_think) is not tuple
            or len(batch.closed_think) != 4
            or any(type(x) is not bool or not x for x in batch.closed_think)):
        raise ValueError("selector requires exactly four closed diagnostic rollouts")
    return float(reverse_kl_loss(batch.student.detach(), batch.teacher.detach(), batch.completion))


def select_example(candidates: Mapping[str, ExampleRollouts]) -> tuple[str, dict[str, float]]:
    """Choose maximum initial disagreement; exact ties use lexical IDs locally."""
    if not isinstance(candidates, Mapping) or not candidates:
        raise ValueError("nonempty candidate mapping required")
    if any(not isinstance(key, str) or not key.strip() for key in candidates):
        raise ValueError("candidate IDs must be nonempty strings")
    scores = {key: disagreement_score(value) for key, value in candidates.items()}
    return min(scores, key=lambda key: (-scores[key], key)), scores


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    rng = torch.Generator(device="cpu").manual_seed(seed)
    student = torch.randn(4, 3, 5, generator=rng, dtype=torch.float64, requires_grad=True)
    teacher = torch.randn(4, 3, 5, generator=rng, dtype=torch.float64, requires_grad=True)
    mask = torch.tensor([[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 1, 0]], dtype=torch.bool)
    loss = reverse_kl_loss(student, teacher, mask)
    loss.backward()
    before = float(loss.detach())
    after = float(reverse_kl_loss(student.detach() - .1 * student.grad, teacher, mask))
    same = ExampleRollouts(student.detach(), student.detach(), mask, (True,) * 4)
    conflict = ExampleRollouts(student.detach(), teacher.detach(), mask, (True,) * 4)
    selected, scores = select_example({"aligned": same, "conflict": conflict})
    per_token = token_reverse_kl(student.detach(), teacher.detach())
    checks = {
        "identical_distributions_zero": abs(disagreement_score(same)) < 1e-12,
        "full_vocabulary_nonnegative": bool((per_token >= -1e-12).all()),
        "teacher_frozen": teacher.grad is None,
        "student_gradient_nonzero": bool(student.grad.abs().sum() > 0),
        "padding_gradient_zero": bool((student.grad[~mask] == 0).all()),
        "gradient_step_reduces_fixed_prefix_loss": after < before,
        "selector_prefers_disagreement": selected == "conflict" and scores["conflict"] > 0,
        "response_equal_weighting": bool(torch.allclose(loss.detach(),
            torch.stack([per_token[i][mask[i]].mean() for i in range(4)]).mean())),
    }
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"reverse_kl_before": before, "reverse_kl_after": after,
                        "selected_disagreement": scores[selected]}}
