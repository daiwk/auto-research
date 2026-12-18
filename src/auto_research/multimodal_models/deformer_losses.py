"""DeFormer present-stem remix and absent-slot mel leakage terms (§4.3.2)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
import math

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False


def _slot_inputs(values: ArrayLike, present: ArrayLike) -> tuple[np.ndarray, np.ndarray]:
    data = np.asarray(values, dtype=np.float64)
    mask = np.asarray(present)
    if (data.ndim < 2 or not all(data.shape) or mask.dtype != np.bool_
        or mask.shape != (data.shape[0],) or not mask.any() or not np.isfinite(data).all()):
        raise ValueError("finite nonempty stem slots and a boolean present mask required")
    return data, mask


def remix_waveforms(estimated: ArrayLike, present: ArrayLike) -> np.ndarray:
    """Equation 6: add estimated waveforms only over the present stems."""
    waveforms, mask = _slot_inputs(estimated, present)
    remix = waveforms[mask].sum(axis=0)
    if not np.isfinite(remix).all():
        raise ValueError("remix overflow")
    return remix


def absent_mel_leakage(
    stem_mel_power: ArrayLike, mixture_mel_power: ArrayLike, present: ArrayLike, *, alpha: float,
) -> float:
    """Equation 7 using supplied 1024-window, 64-band power mel features."""
    power, mask = _slot_inputs(stem_mel_power, present)
    mix = np.asarray(mixture_mel_power, dtype=np.float64)
    if (mix.shape != power.shape[1:] or not np.isfinite(mix).all() or np.any(mix < 0)
        or np.any(power < 0) or not math.isfinite(alpha) or alpha < 0):
        raise ValueError("nonnegative finite mel power and absent-loss weight required")
    if mask.all():
        return 0.
    denominator = float(mix.mean())
    if denominator <= 0 or not math.isfinite(denominator):
        raise ValueError("a nonzero finite mixture energy is required")
    loss = float(alpha * (power[~mask].mean() / denominator))
    if not math.isfinite(loss):
        raise ValueError("mel leakage overflow")
    return loss


def latent_additive_waveform(
    latents: ArrayLike, present: ArrayLike, decoders: Sequence[Callable[[np.ndarray], ArrayLike]],
) -> np.ndarray:
    """Equation 8: each present decoder sees the same sum of present latents."""
    values, mask = _slot_inputs(latents, present)
    if len(decoders) != len(mask):
        raise ValueError("one decoder slot per stem is required")
    shared = values[mask].sum(axis=0)
    if not np.isfinite(shared).all():
        raise ValueError("latent sum overflow")
    decoded = [np.asarray(dec(shared.copy()), dtype=np.float64) for dec, active in zip(decoders, mask) if active]
    if (not decoded[0].size or any(x.shape != decoded[0].shape or not np.isfinite(x).all() for x in decoded)):
        raise ValueError("present decoders must return compatible finite waveforms")
    remix = np.stack(decoded).mean(axis=0)
    if not np.isfinite(remix).all():
        raise ValueError("decoded mean overflow")
    return remix


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("DeFormer loss diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    first, second = rng.uniform(.1, 1., (2, 4))
    values = np.stack((first, second, np.full(4, 100.)))
    mask = [True, True, False]
    mel = np.stack((np.ones((64, 2)), np.ones((64, 2)), np.full((64, 2), .25)))
    ratio = absent_mel_leakage(mel, np.ones((64, 2)), mask, alpha=2.)
    out = latent_additive_waveform(values, mask, (lambda z: z, lambda z: 3*z, lambda z: z*100))
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "present_remix": bool(np.allclose(remix_waveforms(values, mask), first + second)),
            "absent_ratio": math.isclose(ratio, .5),
            "zero_absent_energy": absent_mel_leakage(mel * np.array([1, 1, 0])[:, None, None],
                np.ones((64, 2)), mask, alpha=2.) == 0.,
            "same_latent_sum_present_decoders": bool(np.allclose(out, 2*(first + second))),
        },
        "metrics": {"absent_leakage": ratio, "additive_waveform_mean": float(out.mean())},
    }
