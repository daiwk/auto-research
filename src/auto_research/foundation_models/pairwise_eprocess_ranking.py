"""arXiv:2611.36603v1: numerical e-process and error-allocation kernels.

Predictions and fresh judgments enter through separate callbacks. This module
does not implement the LLM predictor or expose unseen labels to that predictor.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from numbers import Integral, Real
import math
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _vector(value, name):
    raw = np.asarray(value)
    if raw.dtype.kind not in 'fiu' or raw.ndim != 1 or not raw.size:
        raise ValueError(name)
    out = raw.astype(float)
    if not np.isfinite(out).all():
        raise ValueError(name)
    return out


def _number(value, name, lo, hi, *, closed_hi=False):
    if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value):
        raise ValueError(name)
    if value < lo or (value > hi if closed_hi else value >= hi):
        raise ValueError(name)
    return float(value)


def distribution(value):
    """A supplied *normalized* full-support probability distribution."""
    out = _vector(value, 'probabilities')
    if np.any(out <= 0) or not np.isclose(out.sum(), 1., atol=1e-12, rtol=1e-12):
        raise ValueError('probabilities require full support and sum one')
    return out


def active_proposal(target, predicted_preference, nu, positive_weight=.5, kappa=.001):
    """Eqs.8--10; predictions are not judgments or ground-truth preferences."""
    p = distribution(target)
    pi = _vector(predicted_preference, 'predictions')
    nu = _number(nu, 'nu', .5, 1.)
    w = _number(positive_weight, 'mixture weight', 0., 1., closed_hi=True)
    kappa = _number(kappa, 'exploration', 0., 1., closed_hi=True)
    if not kappa or pi.shape != p.shape or np.any((pi < 0) | (pi > 1)):
        raise ValueError('invalid predictions or exploration')
    log_odds = math.log(nu) - math.log1p(-nu)
    def directional(sign):
        logits = np.log(p) + sign * pi * log_odds
        values = np.exp(logits - logits.max())
        return values / values.sum()
    q = kappa * p + (1 - kappa) * (w * directional(1) + (1 - w) * directional(-1))
    return distribution(q)


@dataclass
class PairwiseState:
    """Eq.4 uses (p/q)*e, NOT 1+lambda*(p/q)*(Y-1/2)."""
    target: np.ndarray
    alpha: float = .05
    nu_cap: float = .99
    initial_nu: float = .75
    tie_safe: bool = False
    log_positive: float = 0.
    log_negative: float = 0.
    history: list = field(default_factory=list)
    weighted_labels: float = 0.

    def __post_init__(self):
        self.target = distribution(self.target).copy()
        self.alpha = _number(self.alpha, 'alpha', 0., 1.)
        self.nu_cap = _number(self.nu_cap, 'nu cap', .5, 1.)
        self.initial_nu = _number(self.initial_nu, 'initial nu', .5, 1.)
        if not self.alpha or self.nu_cap <= .5 or self.initial_nu > self.nu_cap or type(self.tie_safe) is not bool:
            raise ValueError('invalid pairwise configuration')

    @property
    def nu(self):
        if not self.history:
            return self.initial_nu
        mean = np.clip(self.weighted_labels / len(self.history), 0., 1.)
        return min(self.nu_cap, max(float(mean), 1 - float(mean)))

    @property
    def positive_weight(self):
        d = self.log_negative - self.log_positive
        return math.exp(-np.logaddexp(0., d))

    @property
    def winner(self):
        threshold = math.log((2. if self.tie_safe else 1.) / self.alpha)
        if self.log_positive >= threshold:
            return 1
        if self.log_negative >= threshold:
            return 0
        return None

    def observe(self, index, label, proposal):
        if self.winner is not None:
            raise ValueError('comparison already stopped')
        if isinstance(index, bool) or not isinstance(index, Integral) or not 0 <= index < len(self.target):
            raise ValueError('prompt index')
        y = _number(label, 'label', 0., 1., closed_hi=True)
        q = distribution(proposal)
        if q.shape != self.target.shape:
            raise ValueError('proposal shape')
        nu = self.nu  # predictable: computed BEFORE reading this observation
        ratio = self.target[index] / q[index]
        bet = 4 * (nu - .5)
        self.log_positive += math.log(ratio) + math.log1p(bet * (y - .5))
        self.log_negative += math.log(ratio) + math.log1p(-bet * (y - .5))
        self.weighted_labels += ratio * y
        self.history.append((int(index), y, float(q[index]), nu))
        return self.winner


def pairwise_evaluate(target, predictor, judge, *, seed=42, alpha=.05, max_steps=10000, kappa=.001):
    """Predictor sees observed history only; judge supplies the sampled label.

    Returns winner=None on budget exhaustion. There is no forced/tie-breaking
    winner, and bounded numerical examples do not establish a capability gain.
    """
    if isinstance(seed, bool) or not isinstance(seed, Integral) or not 0 <= seed < 2**32:
        raise ValueError('seed')
    if isinstance(max_steps, bool) or not isinstance(max_steps, Integral) or max_steps < 1:
        raise ValueError('max steps')
    rng, state = np.random.default_rng(seed), PairwiseState(target, alpha=alpha)
    for _ in range(max_steps):
        predictions = predictor(tuple(state.history))
        q = active_proposal(state.target, predictions, state.nu, state.positive_weight, kappa)
        index = int(rng.choice(len(q), p=q))
        state.observe(index, judge(index), q)
        if state.winner is not None:
            break
    return state


def allocate_error(rates, gaps, epsilon, delta, cap=.99):
    """Eq.17/B.3 exact convex surrogate, two nested monotone dual searches.

    Estimates must be fixed before ranking (or obey conditional spending).
    This does not optimize actual adaptive-sort cost or bound global Q-regret.
    """
    g, d = _vector(rates, 'rates'), _vector(gaps, 'gaps')
    if g.shape != d.shape or np.any(g <= 0) or np.any((d < 0) | (d > 1)):
        raise ValueError('rates/gaps')
    eps = _number(epsilon, 'epsilon', 0., math.inf)
    total = _number(delta, 'delta', 0., math.inf)
    cap = _number(cap, 'cap', 0., 1.)
    if not eps or not total or not cap:
        raise ValueError('positive budgets/cap')
    def values(xi, zeta):
        denominator = g * (xi * d + zeta)
        return np.minimum(cap, np.divide(1., denominator, out=np.full_like(g, math.inf), where=denominator > 0))
    def inner(xi):
        if values(xi, 0).sum() <= total:
            return values(xi, 0), 0.
        high = 1.
        while values(xi, high).sum() > total:
            high *= 2
            if not math.isfinite(high):
                raise ValueError('budget outside numerical domain')
        low = 0.
        for _ in range(100):
            middle = (low + high) / 2
            if values(xi, middle).sum() > total:
                low = middle
            else:
                high = middle
        return values(xi, high), high
    allocation, zeta = inner(0.)
    xi = 0.
    if float(d @ allocation) > eps:
        high = 1.
        while float(d @ inner(high)[0]) > eps:
            high *= 2
            if not math.isfinite(high):
                raise ValueError('budget outside numerical domain')
        low = 0.
        for _ in range(100):
            middle = (low + high) / 2
            if float(d @ inner(middle)[0]) > eps:
                low = middle
            else:
                high = middle
        xi = high
        allocation, zeta = inner(xi)
    if not np.isfinite(allocation).all() or np.any(allocation <= 0):
        raise ValueError('allocation underflow')
    return {'alpha': allocation, 'xi': xi, 'zeta': zeta,
            'surrogate_cost': float(np.sum(-np.log(allocation) / g))}


def cached_mergesort(models, comparison):
    """Algorithm1 comparator returns a model identity, never a guessed winner."""
    models = tuple(models)
    if not models or len(set(models)) != len(models):
        raise ValueError('distinct nonempty models required')
    cache = {}
    def before(a, b):
        pair = frozenset((a, b))
        if pair not in cache:
            winner = comparison(a, b)
            if winner not in (a, b):
                raise ValueError('unresolved comparison cannot declare a winner')
            cache[pair] = winner
        return cache[pair] == a
    def sort(items):
        if len(items) <= 1:
            return list(items)
        mid = len(items) // 2
        left, right, out = sort(items[:mid]), sort(items[mid:]), []
        while left and right:
            out.append(left.pop(0) if before(left[0], right[0]) else right.pop(0))
        return out + left + right
    return tuple(sort(models)), cache


def diagnostic(seed=42, device='cpu'):
    if device != 'cpu' or isinstance(seed, bool) or not isinstance(seed, Integral) or not 0 <= seed < 2**32:
        raise ValueError('CPU-only diagnostic and unsigned 32-bit seed required')
    state = pairwise_evaluate([.2, .3, .5], lambda observed: [.9, .7, .95],
                              lambda index: 1., seed=seed, max_steps=300)
    result = allocate_error([.1, .2, .4], [.1, .5, .9], .025, .12, .08)
    alpha = result['alpha']
    ordering, cache = cached_mergesort([2, 0, 3, 1], lambda a, b: min(a, b))
    return {'seed': int(seed), 'device': 'cpu', 'evaluation_tier': 'l1_mechanism',
            'diagnostic_only': True, 'formal_comparison': False, 'promotion_eligible': False,
            'checks': {'stopped': state.winner == 1, 'global_budget': bool(alpha.sum() <= .12 + 1e-12),
                       'gap_budget': bool(alpha @ [.1, .5, .9] <= .025 + 1e-12),
                       'cached_sort': ordering == (0, 1, 2, 3),
                       'observations_only': len(state.history) > 0},
            'metrics': {'observed_judgments': float(len(state.history)), 'allocated_error': float(alpha.sum()),
                        'direct_error_surrogate': float(alpha @ [.1, .5, .9]),
                        'sort_comparisons': float(len(cache))}}
