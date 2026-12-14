"""MAGE log-scale likelihood and fixed grid search for retained rulers."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math

import numpy as np
from numpy.typing import ArrayLike, NDArray


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Ruler:
    """One retained dimension, measured in relative units and image pixels.

    Locations and intrinsic spread are in natural log meters. A None value for
    degrees of freedom selects one Gaussian. A positive integer selects an
    equal-weight Student-t mixture (one component for sample-based priors).
    """

    relative_size: float
    pixel_span: float
    log_locations: tuple[float, ...]
    log_spread: float
    degrees_of_freedom: int | None

    def __post_init__(self) -> None:
        if not all(math.isfinite(x) and x > 0 for x in (self.relative_size, self.pixel_span)):
            raise ValueError("relative size and pixel span must be finite and positive")
        if not self.log_locations or not all(math.isfinite(x) for x in self.log_locations):
            raise ValueError("size distribution requires finite log locations")
        if not math.isfinite(self.log_spread) or self.log_spread < 0:
            raise ValueError("intrinsic log spread must be finite and nonnegative")
        if self.degrees_of_freedom is None:
            if len(self.log_locations) != 1:
                raise ValueError("a Gaussian log-size prior requires one location")
        elif type(self.degrees_of_freedom) is not int or self.degrees_of_freedom < 1:
            raise ValueError("Student-t degrees of freedom must be a positive integer")

    @classmethod
    def known_sizes(cls, relative_size: float, pixel_span: float, sizes_m: Sequence[float]) -> Ruler:
        """Use a t(4) component for each known metric size with equal weight."""
        return cls(relative_size, pixel_span, tuple(math.log(s) for s in sizes_m), 0.0, 4)

    @classmethod
    def from_samples(cls, relative_size: float, pixel_span: float, sizes_m: Sequence[float]) -> Ruler:
        """Fit the sample-based log-size Student-t of Eq. (5)."""
        samples = np.asarray(sizes_m, dtype=np.float64)
        if samples.ndim != 1 or len(samples) < 2 or not np.isfinite(samples).all() or np.any(samples <= 0):
            raise ValueError("at least two finite positive size samples required")
        logs = np.log(samples)
        count = len(logs)
        return cls(relative_size, pixel_span, (float(logs.mean()),),
                   float(logs.std(ddof=1) * math.sqrt(1 + 1 / count)), count - 1)


def scale_log_likelihood(rulers: Sequence[Ruler], log_scales: ArrayLike) -> NDArray[np.float64]:
    """Sum Eq. (S2) log densities after the two Appendix A.1.4 noise terms."""
    theta = np.asarray(log_scales, dtype=np.float64)
    if not rulers or theta.ndim != 1 or not theta.size or not np.isfinite(theta).all():
        raise ValueError("provide retained rulers and a finite one-dimensional log-scale grid")
    total = np.zeros_like(theta)
    for ruler in rulers:
        spread = math.hypot(ruler.log_spread, 0.08, math.sqrt(2) / ruler.pixel_span)
        if not math.isfinite(spread):
            raise ValueError("widened log-size spread is outside the float64 range")
        log_sizes = theta[:, None] + math.log(ruler.relative_size)
        with np.errstate(over="ignore"):
            standardized = (log_sizes - ruler.log_locations) / spread
            df = ruler.degrees_of_freedom
            if df is None:
                total += -0.5 * standardized[:, 0] ** 2 - math.log(spread) - 0.5 * math.log(2 * math.pi)
            else:
                coeff = math.lgamma((df + 1) / 2) - math.lgamma(df / 2)
                coeff -= 0.5 * math.log(df * math.pi) + math.log(spread)
                components = coeff - (df + 1) / 2 * np.log1p(standardized ** 2 / df)
                total += np.logaddexp.reduce(components, axis=1) - math.log(len(ruler.log_locations))
    return total


def grid_scale(rulers: Sequence[Ruler]) -> float:
    """Return the best scale on the paper's 6,001-point log grid.

    Uses the already-filtered dimensions. This is the grid stage, without
    outlier rejection, continuous refinement or scene reconstruction.
    """
    theta = np.linspace(math.log(1e-3), math.log(1e3), 6_001)
    scores = scale_log_likelihood(rulers, theta)
    best = int(np.argmax(scores))
    if not math.isfinite(scores[best]):
        raise ValueError("no grid point has a representable log likelihood")
    return math.exp(theta[best])


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("MAGE ruler grid supports only cpu")
    rng = np.random.default_rng(seed)
    target = 10 ** (int(rng.integers(-500, 501)) / 1000)
    rulers = [Ruler.known_sizes(.4, 100, (.4 * target,)),
              Ruler(.9, 80, (math.log(.9 * target),), .15, None)]
    found = grid_scale(rulers)
    samples = Ruler.from_samples(1, 30, [1.0, 2.0, 4.0])
    coarse = Ruler(1, 5, (0.0,), 0.1, None)
    exact = Ruler(1, 100, (0.0,), 0.1, None)
    coarse_ll = scale_log_likelihood([coarse], [0, .4])
    exact_ll = scale_log_likelihood([exact], [0, .4])
    error = abs(math.log(found / target))
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "common_peak_on_grid": error < 1e-10,
            "short_segment_has_flatter_log_likelihood": bool(coarse_ll[0] - coarse_ll[1] < exact_ll[0] - exact_ll[1]),
            "sample_prior_has_n_minus_one_degrees": samples.degrees_of_freedom == 2,
        },
        "metrics": {"scale": found, "log_scale_error": error, "grid_points": 6001},
    }
