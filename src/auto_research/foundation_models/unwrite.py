"""Unwrite (2612.04321v1, §4): supplied-model CPU counterfactual tracking.

The same deterministic forward function advances the factual and record-free
rows on EVERY suffix token. Only their matrix difference is periodically
compressed; short-convolution caches are never truncated. No checkpoint,
tokenizer, hybrid attention cache, language-model benchmark or Evolve operator
is supplied. Independent multi-record deletion is not joint replay.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

REQUIRES_GPU_VALIDATION = False


@dataclass
class RecurrentState:
    """One matrix per head/layer, plus all uncompressed short-conv caches."""

    matrices: tuple[np.ndarray, ...]
    conv: np.ndarray


def _copy(state: RecurrentState) -> RecurrentState:
    if not isinstance(state, RecurrentState) or not state.matrices:
        raise ValueError("nonempty RecurrentState required")
    matrices = tuple(np.asarray(m, dtype=float).copy() for m in state.matrices)
    conv = np.asarray(state.conv, dtype=float).copy()
    if any(m.ndim != 2 or not m.size or not np.isfinite(m).all() for m in matrices):
        raise ValueError("finite nonempty matrix states required")
    if not np.isfinite(conv).all():
        raise ValueError("finite convolution caches required")
    return RecurrentState(matrices, conv)


def _compatible(a: RecurrentState, b: RecurrentState) -> None:
    if tuple(m.shape for m in a.matrices) != tuple(m.shape for m in b.matrices) or a.conv.shape != b.conv.shape:
        raise ValueError("forward step changed state shapes")


def _difference(a: RecurrentState, b: RecurrentState) -> RecurrentState:
    _compatible(a, b)
    return RecurrentState(tuple(x - y for x, y in zip(a.matrices, b.matrices)), a.conv - b.conv)


def _add(a: RecurrentState, b: RecurrentState) -> RecurrentState:
    _compatible(a, b)
    return _copy(RecurrentState(tuple(x + y for x, y in zip(a.matrices, b.matrices)), a.conv + b.conv))


def randomized_truncation(matrix, rank: int, rng: np.random.Generator):
    """Return L,R for P_r(matrix)=L@R: oversampling=8, power iterations=2.

    This is the source randomized range finder followed by exact SVD in its
    captured subspace, not a once-frozen propagation matrix. Full rank is an
    exact factorization without rounding through an unnecessary SVD.
    """
    a = np.asarray(matrix, dtype=float)
    if a.ndim != 2 or not a.size or not np.isfinite(a).all():
        raise ValueError("finite matrix required")
    if type(rank) is not int or not 1 <= rank <= min(a.shape):
        raise ValueError("rank outside matrix dimensions")
    if rank == min(a.shape):
        return (a.copy(), np.eye(a.shape[1])) if a.shape[1] <= a.shape[0] else (np.eye(a.shape[0]), a.copy())
    width = min(rank + 8, min(a.shape))
    omega = rng.normal(size=(a.shape[1], width))
    q, _ = np.linalg.qr(a @ omega, mode="reduced")
    for _ in range(2):
        z, _ = np.linalg.qr(a.T @ q, mode="reduced")
        q, _ = np.linalg.qr(a @ z, mode="reduced")
    u, s, vh = np.linalg.svd(q.T @ a, full_matrices=False)
    return (q @ u[:, :rank]) * s[:rank], vh[:rank]


@dataclass
class _Row:
    state: RecurrentState
    age: int = 0
    compressed_at: int = -1
    factors: tuple[tuple[np.ndarray, np.ndarray], ...] = ()


class UnwriteTracker:
    """Track record-free rows using the caller's SAME recurrent forward step.

    A dense row/workspace remains active between compression points, as in the
    paper's implementation. No claim of compact total working memory is made.
    Positions and other model-specific state must be part of the supplied state
    if needed; full-attention/hybrid caches are deliberately not supported.
    """

    def __init__(self, initial: RecurrentState, forward: Callable, *, rank: int, interval: int, seed=42):
        self.state = _copy(initial)
        if not callable(forward):
            raise ValueError("forward must be callable")
        if type(rank) is not int or not all(1 <= rank <= min(m.shape) for m in self.state.matrices):
            raise ValueError("rank outside every head's dimensions")
        if type(interval) is not int or interval < 1:
            raise ValueError("positive integer interval required")
        if type(seed) is not int or not 0 <= seed < 2**32:
            raise ValueError("32-bit nonnegative integer seed required")
        self.forward, self.rank, self.interval = forward, rank, interval
        self.rng = np.random.default_rng(seed)
        self.rows: dict[str, _Row] = {}
        self.open_record: str | None = None
        self.tokens = self.forward_calls = self.compressions = 0
        self._record_start = 0

    def begin_record(self, name: str):
        if not isinstance(name, str) or not name or name in self.rows or self.open_record is not None:
            raise ValueError("unique nonempty record name; nested records unsupported")
        self.rows[name] = _Row(_copy(self.state))
        self.open_record, self._record_start = name, self.tokens

    def _step(self, state, token):
        result = _copy(self.forward(_copy(state), token))
        _compatible(state, result)
        self.forward_calls += 1
        return result

    def advance(self, token):
        self.state = self._step(self.state, token)
        self.tokens += 1
        for name, row in self.rows.items():
            if name == self.open_record:
                continue  # This row skips only its own record, including conv.
            row.state = self._step(row.state, token)
            row.age += 1
            if row.age % self.interval == 0:
                self._compress(row)

    def _compress(self, row):
        delta = _difference(row.state, self.state)
        row.factors = tuple(randomized_truncation(m, self.rank, self.rng) for m in delta.matrices)
        row.state = RecurrentState(tuple(m + left @ right for m, (left, right) in zip(self.state.matrices, row.factors)), row.state.conv.copy())
        row.compressed_at = self.tokens
        self.compressions += 1

    def end_record(self):
        if self.open_record is None or self.tokens == self._record_start:
            raise ValueError("a nonempty open record is required")
        self._compress(self.rows[self.open_record])
        self.open_record = None

    def counterfactual(self, name: str) -> RecurrentState:
        if name not in self.rows or name == self.open_record:
            raise ValueError("completed tracked record required")
        return _copy(self.rows[name].state)

    def delete(self, name: str) -> RecurrentState:
        """Eq.7; no forward call. Rebase every row, preserving other deltas.

        The first full-rank deletion equals recurrent replay. Later deletions
        omit record interactions (proofs, p.56) and need not equal joint replay.
        """
        if self.open_record is not None or name not in self.rows:
            raise ValueError("completed tracked record required")
        target = self.rows[name]
        if target.compressed_at != self.tokens:
            self._compress(target)
        delta = _difference(target.state, self.state)
        self.state = _add(self.state, delta)
        for row in self.rows.values():
            row.state = _add(row.state, delta)
        del self.rows[name]
        return _copy(delta)


def _toy_forward(state: RecurrentState, token) -> RecurrentState:
    """Two actual nonlinear recurrent layers; higher-layer gates depend on state.

    A mathematical stress fixture, not a learned language model or a gold-answer
    fixture. Counterfactual rows recompute their own keys, values and gates.
    """
    x = np.asarray(token, float)
    a, b = state.matrices
    h = np.tanh(x + 0.3 * (a @ x) + state.conv)
    key = np.tanh(x + 0.2 * h)
    a_new = 0.79 * a + np.outer(h, key)
    v = np.tanh(a_new @ h + 0.2 * (b @ h))
    gate = 0.65 + 0.12 * np.tanh(b @ v)
    b_new = b * gate[None, :] + np.outer(v, np.tanh(h + b @ x))
    return RecurrentState((a_new, b_new), 0.25 * state.conv + 0.15 * h)


def _norm(state):
    return float(np.sqrt(sum(np.sum(m * m) for m in state.matrices) + np.sum(state.conv * state.conv)))


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only required")
    rng = np.random.default_rng(seed)
    initial = RecurrentState((np.zeros((4, 4)), np.zeros((4, 4))), np.zeros(4))
    prefix, record, suffix = rng.normal(0, 0.5, size=(3, 4)), rng.normal(0, 0.5, size=(2, 4)), rng.normal(0, 0.5, size=(7, 4))
    exact = UnwriteTracker(initial, _toy_forward, rank=4, interval=3, seed=seed)
    low = UnwriteTracker(initial, _toy_forward, rank=1, interval=3, seed=seed)
    replay = _copy(initial)
    for token in prefix:
        replay = _toy_forward(replay, token)
        exact.advance(token); low.advance(token)
    exact.begin_record("r"); low.begin_record("r")
    for token in record:
        exact.advance(token); low.advance(token)
    exact.end_record(); low.end_record()
    frozen = _difference(exact.counterfactual("r"), exact.state)
    for token in suffix:
        replay = _toy_forward(replay, token)
        exact.advance(token); low.advance(token)
    frozen_error = _norm(_difference(_add(exact.state, frozen), replay))
    calls = exact.forward_calls
    exact.delete("r"); low.delete("r")
    error = _norm(_difference(exact.state, replay))
    low_error = _norm(_difference(low.state, replay))
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "formal_comparison": False, "promotion_eligible": False,
            "checks": {"full_rank_single_delete_equals_replay": error < 1e-10,
                       "frozen_record_end_subtraction_fails": frozen_error > 1e-6,
                       "deletion_no_forward_calls": exact.forward_calls == calls,
                       "untruncated_conv_equals_replay": bool(np.allclose(exact.state.conv, replay.conv)),
                       "periodic_low_rank_executed": low.compressions == 4,
                       "finite_errors": bool(np.isfinite([error, low_error, frozen_error]).all())},
            "metrics": {"full_rank_replay_error": error, "low_rank_replay_error": low_error,
                        "frozen_subtraction_error": frozen_error, "forward_calls": calls,
                        "low_rank_compressions": low.compressions}}
