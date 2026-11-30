"""Memryoshka v1, Eqs.3--16: CPU progressive codec and price allocator.

Supplied PCA coordinates/attention weights are numerical diagnostic inputs,
not VLM outputs. No encoder, reader, dataset, QA accuracy or Evolve operator.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from numbers import Integral, Real

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _int(x, name, minimum=0):
    if isinstance(x, bool) or not isinstance(x, Integral) or x < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return int(x)


def _real(x, name, minimum=0.):
    if isinstance(x, bool) or not isinstance(x, Real) or not math.isfinite(x) or x < minimum:
        raise ValueError(f"{name} must be finite and >= {minimum}")
    return float(x)


def _array(x, ndim, name):
    try:
        a = np.asarray(x)
        if a.dtype.kind not in "iuf" or a.ndim != ndim or not a.size:
            raise ValueError(name)
        a = a.astype(float)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"invalid {name}") from exc
    if not np.isfinite(a).all():
        raise ValueError(f"nonfinite {name}")
    return a


def _cdf(x):
    return .5 * (1. + math.erf(x / math.sqrt(2.)))


def _density(x):
    return math.exp(-x * x / 2.) / math.sqrt(2. * math.pi)


def interval_mean(index: int, bits: int) -> float:
    """Eq.12; outer quantizer cells extend to infinity, not +/-3."""
    bits = _int(bits, "bits")
    index = _int(index, "index")
    if bits > 8 or index >= 2**bits:
        raise ValueError("invalid quantizer cell")
    if bits == 0:
        return 0.
    count = 2**bits
    lo = -math.inf if index == 0 else -3. + 6. * index / count
    hi = math.inf if index == count - 1 else -3. + 6. * (index + 1) / count
    return (_density(lo) - _density(hi)) / (_cdf(hi) - _cdf(lo))


def bit_plane_gains() -> np.ndarray:
    """Eq.14 analytically integrates Gaussian cell probabilities."""
    errors = [1.]
    for bits in range(1, 9):
        count = 2**bits
        recovered = 0.
        for j in range(count):
            lo = -math.inf if j == 0 else -3. + 6. * j / count
            hi = math.inf if j == count - 1 else -3. + 6. * (j + 1) / count
            recovered += (_cdf(hi) - _cdf(lo)) * interval_mean(j, bits)**2
        errors.append(1. - recovered)
    gains = -np.diff(errors)
    if not (np.all(gains > 0) and np.all(np.diff(gains) < 0)):
        raise ValueError("quantizer lacks diminishing positive gains")
    return gains


@dataclass(frozen=True)
class ProgressiveCodec:
    """A fixed orthonormal PCA basis; fitting from model tokens is not done."""
    mean: np.ndarray
    basis: np.ndarray
    sigma: np.ndarray
    ordering: tuple[tuple[int, int], ...]
    values: np.ndarray

    @classmethod
    def create(cls, mean, basis, sigma):
        mean, basis, sigma = (_array(mean, 1, "mean"), _array(basis, 2, "basis"),
                              _array(sigma, 1, "sigma"))
        if basis.shape != (mean.size, sigma.size) or np.any(sigma <= 0):
            raise ValueError("basis/sigma dimensions or scales invalid")
        if not np.allclose(basis.T @ basis, np.eye(sigma.size), atol=1e-10, rtol=1e-10):
            raise ValueError("basis must have orthonormal columns")
        with np.errstate(over="ignore", invalid="ignore"):
            variance = sigma**2
        if not np.isfinite(variance).all() or not math.isfinite(float(variance.sum())):
            raise ValueError("PCA variance overflow")
        gains = bit_plane_gains()
        order = tuple(sorted(((k, p) for k in range(sigma.size) for p in range(8)),
                             key=lambda kp: (-sigma[kp[0]]**2 * gains[kp[1]], *kp)))
        values = np.r_[0., np.cumsum([sigma[k]**2 * gains[p] for k, p in order]) / np.sum(sigma**2)]
        return cls(mean.copy(), basis.copy(), sigma.copy(), order, values)

    def encode(self, token) -> tuple[int, ...]:
        token = _array(token, 1, "token")
        if token.shape != self.mean.shape:
            raise ValueError("token shape mismatch")
        with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
            z = (self.basis.T @ (token - self.mean)) / self.sigma
        if not np.isfinite(z).all():
            raise ValueError("standardized token overflow")
        # Clip before multiplication to avoid overflow for finite extreme z.
        z = np.clip(z, -3., 3.)
        levels = np.clip(np.floor(256. / 6. * (z + 3.)), 0, 255).astype(int)
        return tuple(int((levels[k] >> (7 - p)) & 1) for k, p in self.ordering)

    def decode(self, code) -> np.ndarray:
        try:
            code = tuple(code)
        except TypeError as exc:
            raise ValueError("invalid code") from exc
        if len(code) > len(self.ordering) or any(type(b) is not int or b not in (0, 1) for b in code):
            raise ValueError("code must be a valid binary prefix")
        levels, counts = [0] * self.sigma.size, [0] * self.sigma.size
        for bit, (k, _) in zip(code, self.ordering):
            levels[k] = 2 * levels[k] + bit
            counts[k] += 1
        z = np.array([interval_mean(j, b) for j, b in zip(levels, counts)])
        return self.mean + self.basis @ (self.sigma * z)


def allocate_at_price(weights, novelty, prefix_values, lengths, price, *, caps=None,
                      quality_floor=.5, token_bits=24, frame_bits=4152):
    """Eqs.5--9, deterministic ties and existing-prefix caps from Appendix A.2.

    weights are the externally supplied, stored importance values; no attention
    model is replaced by a heuristic here. Returns lengths, not a VLM memory.
    """
    weights, novelty = _array(weights, 2, "weights"), _array(novelty, 1, "novelty")
    values = _array(prefix_values, 1, "prefix values")
    try:
        lengths = tuple(_int(r, "prefix length", 1) for r in lengths)
    except TypeError as exc:
        raise ValueError("invalid lengths") from exc
    if (len(lengths) != values.size or sorted(set(lengths)) != list(lengths)
            or np.any(np.diff(values) < 0) or np.any(values < 0) or np.any(values > 1)):
        raise ValueError("prefix options must increase in length/value")
    if novelty.shape != (weights.shape[0],) or np.any(weights < 0) or np.any(novelty < 0):
        raise ValueError("negative or mismatched utility inputs")
    price = _real(price, "price")
    floor = _real(quality_floor, "quality floor")
    if floor >= 1:
        raise ValueError("quality floor must be < 1")
    token_bits, frame_bits = _int(token_bits, "token bits"), _int(frame_bits, "frame bits")
    if caps is None:
        caps = np.full(weights.shape, lengths[-1], dtype=int)
    else:
        caps = np.asarray(caps)
        if caps.shape != weights.shape or caps.dtype.kind not in "iu" or np.any(caps < 0):
            raise ValueError("caps must be nonnegative integer stored lengths")
    chosen = np.zeros(weights.shape, dtype=int)
    surplus = np.zeros(weights.shape)
    # Ascending options and strict improvement preserve discard/shorter ties.
    for r, value in zip(lengths, values):
        score = weights * novelty[:, None] * (value - floor) - price * (r + token_bits)
        if not np.isfinite(score).all():
            raise ValueError("utility/price overflow")
        select = (value > floor) & (r <= caps) & (score > surplus)
        chosen[select], surplus[select] = r, score[select]
    keep = surplus.sum(axis=1) > price * frame_bits
    if not np.isfinite(surplus.sum(axis=1)).all() or not math.isfinite(price * frame_bits):
        raise ValueError("frame surplus overflow")
    chosen[~keep] = 0
    bits = int(np.sum(np.where(chosen > 0, chosen + token_bits, 0)) + keep.sum() * frame_bits)
    return {"lengths": chosen, "kept_frames": keep, "model_bits": bits,
            "utility": float(np.sum(weights * novelty[:, None] * np.where(
                chosen > 0, np.interp(chosen, lengths, values) - floor, 0.)))}


def fit_price(weights, novelty, prefix_values, lengths, budget_bytes, *, current_price=0., caps=None,
              headroom=.9, **kwargs):
    """Appendix A.2 monotone price search; full stated serialized overhead.

    Accounting includes the 84-byte header, 4112-byte novelty buffer and
    29-byte/frame records. It is a format-size calculation, not measured RAM.
    """
    budget = _int(budget_bytes, "budget bytes", 1)
    price = _real(current_price, "current price")
    headroom = _real(headroom, "headroom")
    if not 0 < headroom < 1:
        raise ValueError("headroom must be strictly between zero and one")
    base_bytes = 84 + 4112
    if budget * headroom < base_bytes:
        raise ValueError("budget cannot fit fixed format overhead with headroom")

    def evaluate(theta):
        out = allocate_at_price(weights, novelty, prefix_values, lengths, theta, caps=caps, **kwargs)
        out["serialized_bytes"] = base_bytes + 29 * int(out["kept_frames"].sum()) + math.ceil(out["model_bits"] / 8)
        return out

    out = evaluate(price)
    if out["serialized_bytes"] <= budget:
        return out | {"price": price}
    high = 2 * price if price > 0 else 1e-12
    for _ in range(1024):
        out = evaluate(high)
        if out["serialized_bytes"] <= budget * headroom:
            break
        high *= 2
        if not math.isfinite(high):
            raise ValueError("price search overflow")
    else:
        raise ValueError("cannot bracket a feasible price")
    low_log, high_log = math.log(price if price else 1e-300), math.log(high)
    for _ in range(60):
        mid = (low_log + high_log) / 2
        candidate = evaluate(math.exp(mid))
        if candidate["serialized_bytes"] <= budget * headroom:
            high_log, out = mid, candidate
        else:
            low_log = mid
    return out | {"price": math.exp(high_log)}


def diagnostic(seed=42, device="cpu"):
    seed = _int(seed, "seed")
    if seed >= 2**32 or device != "cpu":
        raise ValueError("CPU diagnostic requires seed < 2**32 and device='cpu'")
    rng = np.random.default_rng(seed)
    codec = ProgressiveCodec.create(np.zeros(4), np.eye(4), [2., 1., .5, .25])
    token = rng.normal(size=4)
    code = codec.encode(token)
    lengths = [4, 8, 16, 32]
    values = codec.values[lengths]
    out = fit_price(np.ones((3, 4)), [1., .5, .8], values, lengths, 5400, frame_bits=64)
    higher = allocate_at_price(np.ones((3, 4)), [1., .5, .8], values, lengths,
                               out["price"] * 2, caps=out["lengths"], frame_bits=64)
    return {"seed": seed, "device": device, "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"binary_prefix": all(b in (0, 1) for b in code),
                       "empty_is_mean": bool(np.array_equal(codec.decode(()), codec.mean)),
                       "budget": out["serialized_bytes"] <= 5400,
                       "truncate_only": bool(np.all(higher["lengths"] <= out["lengths"])),
                       "gains_decrease": bool(np.all(np.diff(bit_plane_gains()) < 0))},
            "metrics": {"full_code_bits": float(len(code)), "serialized_bytes": float(out["serialized_bytes"]),
                        "full_code_squared_error": float(np.sum((codec.decode(code) - token)**2)),
                        "price": out["price"]}}
