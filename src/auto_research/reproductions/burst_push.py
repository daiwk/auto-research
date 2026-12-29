"""Randomized push withholding (2612.44087v1, Eqs. 1–2 and §4).

Upstream groups user-days into disjoint fitting and evaluation halves. Inputs
here are aggregated contrasts, not per-user records. Cells must use candidate
gaps and type matches measured before treatment. Partial cell cuts use
independent thinning. Only adjacent pairs enter this offline approximation.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from random import Random
from typing import Mapping

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True, order=True)
class Cell:
    score_bin: int
    gap_bin: int
    same_type: bool


@dataclass(frozen=True)
class Effect:
    """Totals of kept-minus-withheld conditional mean differences for a cell."""

    deliveries: float
    clicks: float

    def __post_init__(self):
        if not (
            math.isfinite(self.deliveries) and self.deliveries > 0 and math.isfinite(self.clicks)
        ):
            raise ValueError("need positive net deliveries and finite click loss")


def recovered_share(own_loss: float, later_gain: float) -> float:
    """Eq. 2, based on later candidates arriving within the same hour."""
    if not (math.isfinite(own_loss) and own_loss > 0 and math.isfinite(later_gain)):
        raise ValueError("recovery needs positive own loss and finite gain")
    return later_gain / own_loss


def joint_loss(
    kept_both: float, withhold_first: float, withhold_second: float, withhold_both: float
) -> float:
    """Negative of the 2x2 difference in click outcomes, in loss units."""
    return withhold_first + withhold_second - kept_both - withhold_both


def fit_cut(
    training: Mapping[Cell, Effect], *, withholding: float, deliveries: float
) -> dict[Cell, float]:
    """Learn the cell order and fractional boundary on training data alone."""
    if not training or not 0 < withholding < 1 or not math.isfinite(deliveries):
        raise ValueError("empty table or invalid withholding/budget")
    scale = 1 - withholding
    available = scale * math.fsum(e.deliveries for e in training.values())
    if not 0 <= deliveries <= available:
        raise ValueError("infeasible net cut")
    order = sorted(training, key=lambda c: (training[c].clicks / training[c].deliveries, c))
    remaining = deliveries
    fractions = {}
    for cell in order:
        capacity = scale * training[cell].deliveries
        fractions[cell] = min(1.0, remaining / capacity)
        remaining = max(0.0, remaining - capacity)
    return fractions


def evaluate_cut(
    fractions: Mapping[Cell, float],
    held_out: Mapping[Cell, Effect],
    adjacent_loss: Mapping[tuple[Cell, Cell], float],
    *,
    withholding: float,
) -> tuple[float, float]:
    """Return first-order and adjacent-corrected click losses on held-out cells.

    Pair entries sum joint_loss over actual adjacent occurrences, once per pair.
    For a pair in the same cell independent thinning gives the squared fraction.
    """
    if not 0 < withholding < 1 or not held_out or fractions.keys() != held_out.keys():
        raise ValueError("need matching cell support and valid withholding")
    if any(not 0 <= x <= 1 for x in fractions.values()):
        raise ValueError("cut probabilities must be in [0, 1]")
    scale = 1 - withholding
    single = scale * math.fsum(fractions[c] * e.clicks for c, e in held_out.items())
    pairs = []
    for (left, right), interaction in adjacent_loss.items():
        if left not in fractions or right not in fractions or not math.isfinite(interaction):
            raise ValueError("unknown cell or nonfinite pair contrast")
        pairs.append(fractions[left] * fractions[right] * interaction)
    return single, single + scale**2 * math.fsum(pairs)


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    rng = Random(seed)
    near, far = Cell(1, 0, True), Cell(1, 5, False)
    train = {near: Effect(100, rng.uniform(4, 7)), far: Effect(50, rng.uniform(7, 9))}
    # One half of the near cell, a fixed target learned before seeing evaluation clicks.
    cut = fit_cut(train, withholding=0.2, deliveries=40)
    held = {near: Effect(100, rng.uniform(4, 7)), far: Effect(50, rng.uniform(7, 9))}
    extra = joint_loss(10, 8, 9, 5)
    first, corrected = evaluate_cut(cut, held, {(near, near): extra}, withholding=0.2)
    _, isolated = evaluate_cut(cut, held, {(near, far): extra}, withholding=0.2)
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "single_loss": first,
            "pair_corrected_loss": corrected,
            "extra_joint_loss": extra,
        },
        "checks": {
            "fractional_cut": cut == {near: 0.5, far: 0.0},
            "two_kept_draws": math.isclose(corrected - first, 0.32),
            "uncut_neighbor": first == isolated,
            "no_substitution": recovered_share(3, 0) == 0,
        },
    }
