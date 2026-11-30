"""Universal scaling law, fixed v1 Eqs.2.1-2.4,3.1-3.2 and Appendix C.

CPU curve arithmetic on externally supplied observations only. Synthetic
diagnostics do not establish LLM scaling, model training or compute savings.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name, *, ndim=1):
    raw = np.asarray(value)
    if raw.dtype.kind not in "iuf" or raw.ndim != ndim or not raw.size:
        raise ValueError(f"{name} must be a nonempty real {ndim}-D array")
    result = raw.astype(np.float64, copy=True)
    if not np.isfinite(result).all():
        raise ValueError(f"{name} must be finite")
    return result


def _scalar(value, name):
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, float, np.integer, np.floating)):
        raise ValueError(f"{name} must be a finite real scalar")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def _integral(y, x):
    return np.sum((y[..., 1:] + y[..., :-1]) * np.diff(x) / 2, axis=-1)


@dataclass(frozen=True)
class CurveRun:
    compute: float
    steps: tuple[float, ...]
    values: tuple[float, ...]

    def arrays(self):
        compute = _scalar(self.compute, "compute")
        steps, values = _array(self.steps, "steps"), _array(self.values, "values")
        if compute <= 0 or len(steps) < 2 or len(steps) != len(values):
            raise ValueError("positive compute and matching curves with at least two points required")
        if steps[0] < 0 or np.any(np.diff(steps) <= 0):
            raise ValueError("steps must be nonnegative and strictly increasing")
        return compute, steps, values


def normalize_curves(runs, x_grid, *, time_offset, value_offset):
    """Eqs.2.1-2.2, interpolation confined to each observed curve."""
    runs = tuple(runs)
    x = _array(x_grid, "x_grid")
    t0, l0 = _scalar(time_offset, "time_offset"), _scalar(value_offset, "value_offset")
    if not runs or len(x) < 2 or x[0] < 0 or x[-1] != 1 or np.any(np.diff(x) <= 0):
        raise ValueError("runs and increasing normalized grid ending at one required")
    observations, normalized, computes = [], [], []
    for run in runs:
        c, steps, values = run.arrays()
        if not steps[0] <= t0 < steps[-1]:
            raise ValueError("time_offset must lie inside every observed training horizon")
        denominator = values[-1] - l0
        if abs(denominator) <= 1e-12 * max(1., abs(values[-1]), abs(l0)):
            raise ValueError("endpoint cannot equal or nearly equal value_offset")
        y = np.interp(t0 + x * (steps[-1] - t0), steps, values)
        observations.append(y)
        normalized.append((y - l0) / denominator)
        computes.append(c)
    return np.array(computes), np.array(observations), np.array(normalized)


@dataclass(frozen=True)
class Forecast:
    time_offset: float
    value_offset: float
    floor: float
    amplitude: float
    beta: float
    compute_reference: float
    x_grid: tuple[float, ...]
    trajectory: tuple[float, ...]
    collapse_objective: float
    fit_objective: float

    def predict(self, compute, horizon, steps):
        """Eq.3.1; does not accept target-run values or endpoint gold."""
        c, horizon = _scalar(compute, "compute"), _scalar(horizon, "horizon")
        t = _array(steps, "prediction steps")
        if c <= 0 or horizon <= self.time_offset:
            raise ValueError("positive compute and horizon above fitted offset required")
        x = (t - self.time_offset) / (horizon - self.time_offset)
        if x.min() < self.x_grid[0] or x.max() > self.x_grid[-1]:
            raise ValueError("prediction steps must be within the fitted normalized interval")
        phi = np.interp(x, self.x_grid, self.trajectory)
        endpoint = self.floor + self.amplitude * (c / self.compute_reference)**self.beta
        result = (1 - phi) * self.value_offset + phi * endpoint
        if not np.isfinite(result).all():
            raise ValueError("forecast overflow")
        return result


def fit_curves(runs, *, x_grid, time_offsets, value_offsets, beta_grid):
    """Train-only offset collapse followed by projected power-law fitting.

    Search bounds are caller-declared modeling assumptions, not universal
    identification guarantees. A scaled compute coordinate avoids ill-
    conditioning; amplitude refers to C/compute_reference, not raw FLOPs.
    """
    runs = tuple(runs)
    x = _array(x_grid, "x_grid")
    ts, ls, betas = [_array(v, n) for v, n in
                     [(time_offsets, "time_offsets"), (value_offsets, "value_offsets"), (beta_grid, "beta_grid")]]
    if len(runs) < 3 or np.any(betas >= 0):
        raise ValueError("three distinct-compute fitting runs and negative beta candidates required")
    best = None
    for t0 in ts:
        for l0 in ls:
            c, y, f = normalize_curves(runs, x, time_offset=t0, value_offset=l0)
            if len(set(c)) < 3:
                raise ValueError("three distinct compute scales required")
            phi = np.mean(f, axis=0)
            objective = float(np.mean(_integral((f - phi)**2, x)))
            if best is None or objective < best[0]:
                best = objective, t0, l0, c, y, phi
    collapse, t0, l0, computes, y, phi = best
    norm = float(_integral(phi**2, x))
    if norm <= 1e-15:
        raise ValueError("degenerate shared trajectory")
    projected = _integral(phi * (y - (1 - phi) * l0), x) / norm
    reference = float(np.exp(np.mean(np.log(computes))))
    power_best = None
    for beta in betas:
        z = np.exp(beta * np.log(computes / reference))
        centered = z - z.mean()
        denominator = float(centered @ centered)
        if denominator <= 1e-24:
            raise ValueError("compute/beta candidates are numerically unidentifiable")
        amplitude = float(centered @ (projected - projected.mean()) / denominator)
        floor = float(projected.mean() - amplitude * z.mean())
        objective = float(np.sum((projected - floor - amplitude * z)**2))
        if amplitude >= 0 and (power_best is None or objective < power_best[0]):
            power_best = objective, floor, amplitude, beta
    if power_best is None:
        raise ValueError("no nonnegative-amplitude power-law candidate")
    objective, floor, amplitude, beta = power_best
    return Forecast(float(t0), float(l0), floor, amplitude, float(beta), reference,
                    tuple(x), tuple(phi), collapse, objective)


def select_forecast(candidates, validation_runs):
    """Freeze a fitted candidate using validation only; no test input."""
    candidates, validation = tuple(candidates), tuple(validation_runs)
    if not candidates or not validation:
        raise ValueError("candidates and nonempty validation curves required")
    errors = []
    for model in candidates:
        losses = []
        for run in validation:
            compute, steps, values = run.arrays()
            mask = steps >= model.time_offset + model.x_grid[0] * (steps[-1] - model.time_offset)
            if not mask.any():
                raise ValueError("validation curve has no supported steps")
            predicted = model.predict(compute, steps[-1], steps[mask])
            losses.append(float(np.mean((predicted - values[mask])**2)))
        errors.append(float(np.mean(losses)))
    return candidates[int(np.argmin(errors))], tuple(errors)


def scaled_hyperparameters(horizon, *, reference_horizon, learning_rate, weight_decay):
    """Theorem 1: scale both peak LR and weight decay as T**(-1/2)."""
    t, ref, lr, wd = [_scalar(v, n) for v, n in [(horizon, "horizon"),
        (reference_horizon, "reference_horizon"), (learning_rate, "learning_rate"), (weight_decay, "weight_decay")]]
    if min(t, ref, lr) <= 0 or wd < 0:
        raise ValueError("positive horizons/LR and nonnegative weight decay required")
    ratio = math.sqrt(ref / t)
    return lr * ratio, wd * ratio


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    # The generator owns coefficients; fitting sees only small-scale curves.
    # This manufactured family tests arithmetic, not empirical universality.
    rng = np.random.default_rng(seed)
    def generated(compute, horizon):
        steps = np.linspace(0, horizon, 201)
        x = np.maximum((steps - 10) / (horizon - 10), 0)
        phi = 1 + .8 * (1 - x) + .1 * (1 - x)**2
        values = 1 + phi * (1.7 + 3 * compute**(-.4) - 1)
        return CurveRun(compute, tuple(steps), tuple(values))
    train = [generated(c, t) for c, t in [(1, 100), (2, 150), (4, 200)]]
    validation = [generated(8, 250)]
    test = generated(16, 300)  # never passed into fitting or selection
    x = np.linspace(.05, 1, 40)
    common = dict(x_grid=x, value_offsets=[.5, 1., 1.5], beta_grid=[-.6, -.5, -.4, -.3, -.2])
    candidates = [fit_curves(train, time_offsets=[0, 5, 10, 15], **common),
                  fit_curves(train, time_offsets=[0], **common)]
    selected, val_errors = select_forecast(candidates, validation)
    c, steps, actual = test.arrays()
    mask = steps >= 30
    predicted = selected.predict(c, steps[-1], steps[mask])
    lr, wd = scaled_hyperparameters(400, reference_horizon=100, learning_rate=.02, weight_decay=.1)
    permuted = fit_curves([train[i] for i in rng.permutation(3)], time_offsets=[0, 5, 10, 15], **common)
    metrics = {"synthetic_holdout_mse": float(np.mean((predicted - actual[mask])**2)),
               "validation_mse": min(val_errors), "collapse_objective": selected.collapse_objective,
               "fitted_beta": selected.beta, "fitted_time_offset": selected.time_offset,
               "fitted_value_offset": selected.value_offset}
    checks = {"endpoint_normalization": selected.trajectory[-1] == 1.,
              "offset_grid_recovered": selected.time_offset == 10. and selected.value_offset == 1.,
              "beta_grid_recovered": selected.beta == -.4,
              "synthetic_holdout_arithmetic": metrics["synthetic_holdout_mse"] < 1e-8,
              "validation_selected_offset_model": selected is candidates[0],
              "run_order_invariant": np.allclose(permuted.trajectory, selected.trajectory),
              "timescale_invariant": math.isclose(lr * wd * 400, .02 * .1 * 100),
              "test_not_fit_or_selection_input": c not in [r.compute for r in train + validation]}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": {k: bool(v) for k, v in checks.items()}, "metrics": metrics}
