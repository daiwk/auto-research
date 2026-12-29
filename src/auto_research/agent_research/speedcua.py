"""SpeedCUA Algorithm 1 and Eqs. (3)–(6) for small categorical policies.

The two input logit tables stand in for warm starts. A caller-supplied
environment samples joint trajectories using both behavior policies. The L1
diagnostic exercises actual score-function updates on synthetic states only.
No GUI, model pretraining, asynchronous serving or task-speed evaluation.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
import math

import numpy as np

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Rollout:
    """Selected (context, token) pairs per role. None means an invalid evaluation."""

    score: float | None
    steps: int
    supervisor: tuple[tuple[int, int], ...]
    executor: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class Update:
    role: str
    valid_rollouts: int
    target_tokens: int
    parameter_delta: float


def centered_rewards(
    group: Sequence[Rollout], *, horizon: int, bonus: float
) -> list[tuple[Rollout, float]]:
    """Eqs. (3)–(4). Center within a task, including valid zero scores."""
    if type(horizon) is not int or horizon < 1 or not math.isfinite(bonus) or bonus < 0:
        raise ValueError("a positive integer horizon and finite nonnegative bonus are required")
    valid = []
    for rollout in group:
        if rollout.score is None:
            continue
        if (
            not 0 <= rollout.score <= 1
            or type(rollout.steps) is not int
            or not 0 <= rollout.steps <= horizon
        ):
            raise ValueError("score or step count outside its valid range")
        reward = rollout.score * (1 + bonus * (1 - rollout.steps / horizon))
        valid.append((rollout, reward))
    if not valid:
        return []
    mean = math.fsum(r for _, r in valid) / len(valid)
    return [(rollout, reward - mean) for rollout, reward in valid]


def _log_probs(logits: np.ndarray) -> np.ndarray:
    if logits.ndim != 2 or not all(logits.shape) or not np.isfinite(logits).all():
        raise ValueError("expected finite nonempty context-by-token logits")
    shifted = logits - logits.max(axis=1, keepdims=True)
    return shifted - np.log(np.exp(shifted).sum(axis=1, keepdims=True))


def clipped_objective(
    current: np.ndarray,
    old: np.ndarray,
    targets: Sequence[tuple[int, int, float]],
    *,
    clip: float = 0.2,
) -> tuple[float, np.ndarray]:
    """Eqs. (5)–(6), returning mean objective and its gradient w.r.t. logits.

    Targets are (context, token, trajectory advantage) for just the active
    role. The old logits stay detached throughout the optimization step.
    """
    if current.shape != old.shape or not 0 <= clip < 1:
        raise ValueError("incompatible policies or clip range")
    logp = _log_probs(current)
    old_logp = _log_probs(old)
    grad = np.zeros_like(logp)
    if not targets:
        return 0.0, grad
    value = 0.0
    for context, token, advantage in targets:
        if (
            type(context) is not int
            or not 0 <= context < current.shape[0]
            or type(token) is not int
            or not 0 <= token < current.shape[1]
            or not math.isfinite(advantage)
        ):
            raise ValueError("invalid target index or advantage")
        diff = float(logp[context, token] - old_logp[context, token])
        if advantage == 0:
            continue
        # Only the upper side saturates for positive advantages. Negative
        # advantages saturate on the lower side. Compare in log space first.
        if advantage > 0 and diff > math.log1p(clip):
            value += (1 + clip) * advantage
        elif advantage < 0 and diff < math.log1p(-clip):
            value += (1 - clip) * advantage
        else:
            weight = math.exp(diff) * advantage
            value += weight
            grad[context] -= weight * np.exp(logp[context])
            grad[context, token] += weight
    return value / len(targets), grad / len(targets)


def train(
    executor: np.ndarray,
    supervisor: np.ndarray,
    tasks: Sequence[int],
    sample: Callable[[int, np.ndarray, np.ndarray, np.random.Generator], Rollout],
    *,
    seed: int,
    rounds: int,
    supervisor_updates: int,
    executor_updates: int,
    batch_size: int,
    rollouts_per_task: int,
    horizon: int = 150,
    bonus: float = 1.0,
    clip: float = 0.2,
    learning_rate: float = 1e-6,
    gradient_steps: int = 1,
) -> tuple[np.ndarray, np.ndarray, list[Update]]:
    """Alternate Algorithm 1 phases using gradient ascent on the active table.

    sample(task, executor_probs, supervisor_probs, rng) returns one joint rollout.
    Optional extra ascent steps reuse the same frozen behavior snapshot.
    """
    counts = (
        rounds,
        supervisor_updates,
        executor_updates,
        batch_size,
        rollouts_per_task,
        gradient_steps,
    )
    if any(type(n) is not int or n < 1 for n in counts) or batch_size > len(tasks):
        raise ValueError("positive counts and enough tasks for each batch are required")
    if not math.isfinite(learning_rate) or learning_rate <= 0 or not 0 <= clip < 1:
        raise ValueError("invalid learning rate or clipping parameter")
    centered_rewards([], horizon=horizon, bonus=bonus)
    policies = {
        "executor": np.array(executor, dtype=float, copy=True),
        "supervisor": np.array(supervisor, dtype=float, copy=True),
    }
    rng = np.random.default_rng(seed)
    history = []
    for _ in range(rounds):
        for role, updates in (("supervisor", supervisor_updates), ("executor", executor_updates)):
            for _ in range(updates):
                old = policies[role].copy()
                executor_probs = np.exp(_log_probs(policies["executor"]))
                supervisor_probs = np.exp(_log_probs(policies["supervisor"]))
                executor_probs.flags.writeable = supervisor_probs.flags.writeable = False
                targets = []
                valid = 0
                for index in rng.choice(len(tasks), batch_size, replace=False):
                    group = [
                        sample(tasks[index], executor_probs, supervisor_probs, rng)
                        for _ in range(rollouts_per_task)
                    ]
                    centered = centered_rewards(group, horizon=horizon, bonus=bonus)
                    valid += len(centered)
                    for rollout, advantage in centered:
                        targets.extend((c, y, advantage) for c, y in getattr(rollout, role))
                if targets:
                    for _ in range(gradient_steps):
                        _, gradient = clipped_objective(policies[role], old, targets, clip=clip)
                        policies[role] += learning_rate * gradient
                delta = float(np.linalg.norm(policies[role] - old))
                if not math.isfinite(delta):
                    raise ValueError("nonfinite policy update")
                history.append(Update(role, valid, len(targets), delta))
    return policies["executor"], policies["supervisor"], history


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Sample two roles in a small coordination game with partial task credit."""
    if device != "cpu":
        raise ValueError("SpeedCUA diagnostic is CPU-only")

    def sample(task, executor, supervisor, rng):
        hint = int(rng.choice(2, p=supervisor[task]))
        action = int(rng.choice(2, p=executor[hint]))
        score = 0.5 * (action == task) + 0.5 * (action == hint)
        steps = 1 if action == hint else 2
        return Rollout(score, steps, ((task, hint),), ((hint, action),))

    initial = np.zeros((2, 2))
    executor, supervisor, history = train(
        initial,
        initial,
        (0, 1),
        sample,
        seed=seed,
        rounds=2,
        supervisor_updates=2,
        executor_updates=2,
        batch_size=2,
        rollouts_per_task=8,
        horizon=2,
        learning_rate=0.5,
        gradient_steps=2,
    )
    fast = Rollout(0.5, 1, (), ())
    slow = Rollout(0.5, 2, (), ())
    group = centered_rewards([fast, slow], horizon=2, bonus=1)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "supervisor_first": [u.role for u in history]
            == ["supervisor"] * 2 + ["executor"] * 2 + ["supervisor"] * 2 + ["executor"] * 2,
            "target_counts": all(u.target_tokens == u.valid_rollouts == 16 for u in history),
            "both_roles_updated": bool(np.any(executor) and np.any(supervisor)),
            "centered_partial_credit": [a for _, a in group] == [0.125, -0.125],
        },
        "metrics": {
            "joint_rollouts": sum(u.valid_rollouts for u in history),
            "active_tokens": sum(u.target_tokens for u in history),
            "executor_logit_delta": float(np.linalg.norm(executor - initial)),
            "supervisor_logit_delta": float(np.linalg.norm(supervisor - initial)),
        },
    }
