"""CrossIRT fixed Final→Final audit, 2612.04148v1 §3/S3.

CPU-only reanalysis of author-provided scored artifacts; no agent execution,
process reconstruction, neural IRT, semantic judges or capability comparison.
The target benchmark column is excluded before fitting every outer fold.
"""
from __future__ import annotations

import csv
import hashlib
import math
from pathlib import Path

import numpy as np

REQUIRES_GPU_VALIDATION = False
UPSTREAM_COMMIT = "c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db"
SCORES_SHA256 = "d248d56ea436dd3ddb2641cc0e8f4268a7c732b7822f1f824a1614abfa2c1795"
PANEL_SHA256 = "c2d9dfd1683a182495f6355aa69ec4989b6361f95a4b9cf7775613435445f50f"
ASSET_DIR = Path(__file__).resolve().parents[3] / "docs/agent-research/2612.04148-crossirt/assets"


def load_frozen_panel(directory=ASSET_DIR):
    """Verify exact public bytes and complete 48-model × 7-benchmark coverage.

    These scores are author-provided published artifacts, not independent model
    measurements. Different cell denominators remain explicit and are not used
    to reweight the paper's macro-over-benchmarks transfer criterion.
    """
    directory = Path(directory)
    paths = [directory / "frozen-48x7-scores.csv", directory / "model-panel.csv"]
    for path, expected in zip(paths, [SCORES_SHA256, PANEL_SHA256]):
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"frozen author artifact fingerprint mismatch: {path.name}")
    with paths[1].open(encoding="utf-8", newline="") as handle:
        model_rows = list(csv.DictReader(handle))
    models = tuple(row["model_id"] for row in model_rows)
    families = tuple(row["family"] for row in model_rows)
    if len(models) != 48 or len(set(models)) != 48 or len(set(families)) != 13:
        raise ValueError("expected the fixed 48-marker / 13-family panel")
    with paths[0].open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    benchmarks = tuple(sorted({row["benchmark"] for row in rows}))
    if len(rows) != 336 or len(benchmarks) != 7:
        raise ValueError("expected 336 model–benchmark cells")
    scores = np.full((48, 7), np.nan)
    counts = np.zeros((48, 7), dtype=int)
    for row in rows:
        if row["marker"] not in models:
            raise ValueError("unknown marker")
        m, b = models.index(row["marker"]), benchmarks.index(row["benchmark"])
        if np.isfinite(scores[m, b]) or row["family"] != families[m]:
            raise ValueError("duplicate cell or inconsistent family")
        scores[m, b], counts[m, b] = float(row["score01"]), int(row["n_records"])
    if (not np.isfinite(scores).all() or ((scores < 0) | (scores > 1)).any()
            or (counts <= 0).any()):
        raise ValueError("finite bounded scores and positive coverage required")
    return {"models": models, "families": families, "benchmarks": benchmarks,
            "scores": scores, "counts": counts}


def ridge_predict(train_x, train_y, test_x, *, penalty=.1):
    """Training-fold-only imputation/filtering/centering; no variance scaling.

    The ridge penalty is fixed in advance (paper λ=.1), not selected using the
    held-out target. Missing/all-constant source dimensions never consult test
    rows to choose a mean or retain a feature.
    """
    x, y, test = np.asarray(train_x, float), np.asarray(train_y, float), np.asarray(test_x, float)
    if (x.ndim != 2 or test.ndim != 2 or y.shape != (len(x),)
            or len(x) < 2 or test.shape[1] != x.shape[1] or not len(test)
            or not np.isfinite(y).all() or np.isinf(x).any() or np.isinf(test).any()
            or not math.isfinite(penalty) or penalty <= 0):
        raise ValueError("aligned fold arrays and positive fixed ridge penalty required")
    valid = ~np.isnan(x).all(0)
    if not valid.any():
        return np.full(len(test), y.mean())
    x, test = x[:, valid].copy(), test[:, valid].copy()
    means = np.nanmean(x, axis=0)
    x = np.where(np.isnan(x), means, x)
    keep = x.std(0) > 1e-12
    if not keep.any():
        return np.full(len(test), y.mean())
    x, test, means = x[:, keep], test[:, keep], means[keep]
    test = np.where(np.isnan(test), means, test)
    center, target_mean = x.mean(0), y.mean()
    xc, yc = x - center, y - target_mean
    try:
        with np.errstate(over="raise", invalid="raise"):
            beta = np.linalg.solve(xc.T @ xc + penalty * np.eye(xc.shape[1]), xc.T @ yc)
            predictions = (test - center) @ beta + target_mean
    except (FloatingPointError, np.linalg.LinAlgError) as exc:
        raise ValueError("ridge fit not numerically representable") from exc
    if not np.isfinite(predictions).all():
        raise ValueError("nonfinite fold prediction")
    return predictions


def _ranks(values):
    order = np.argsort(values, kind="stable")
    ranks = np.empty(len(values), dtype=float)
    i = 0
    while i < len(values):
        j = i + 1
        while j < len(values) and values[order[j]] == values[order[i]]:
            j += 1
        ranks[order[i:j]] = (i + j - 1) / 2
        i = j
    return ranks


def prediction_metrics(truth, prediction):
    y, p = np.asarray(truth, float), np.asarray(prediction, float)
    if (y.ndim != 1 or y.shape != p.shape or len(y) < 3
            or not np.isfinite(y).all() or not np.isfinite(p).all()):
        raise ValueError("at least three finite paired predictions required")
    mse = float(np.mean((y - p) ** 2))
    # Undefined rank metrics remain None, never fabricated as a zero win/loss.
    if min(y.std(), p.std()) < 1e-12:
        return {"mse": mse, "spearman": None, "pairwise_accuracy": None}
    yr, pr = _ranks(y), _ranks(p)
    rho = float(np.corrcoef(yr, pr)[0, 1])
    a, b = np.triu_indices(len(y), 1)
    dy, dp = y[a] - y[b], p[a] - p[b]
    valid = abs(dy) > 1e-12
    pairwise = float(np.mean(np.sign(dy[valid]) == np.sign(dp[valid]))) if valid.any() else None
    return {"mse": mse, "spearman": rho, "pairwise_accuracy": pairwise}


def final_transfer(scores, families, *, mode="lomo", penalty=.1):
    """Paper's fixed Final→Final Gate-2 arm, plus family-held-out sensitivity.

    This does not implement Gate 1 process validity or infer process features
    from final outcomes. Target values of outer test rows are used only after
    predicting them. All six source benchmarks remain available to that model.
    """
    scores = np.asarray(scores, dtype=float)
    families = np.asarray(families, dtype=object)
    if (scores.ndim != 2 or scores.shape[0] < 5 or scores.shape[1] < 2
            or not np.isfinite(scores).all() or ((scores < 0) | (scores > 1)).any()
            or families.shape != (len(scores),) or any(not isinstance(f, str) or not f for f in families)
            or mode not in {"lomo", "lofo"}):
        raise ValueError("complete bounded model–benchmark panel and family labels required")
    groups = np.arange(len(scores)) if mode == "lomo" else families
    predictions = np.full(scores.shape, np.nan)
    folds = []
    for group in sorted(set(groups)):
        test = np.flatnonzero(groups == group)
        train = np.flatnonzero(groups != group)
        if len(train) < 3:
            raise ValueError("at least three training models per outer fold required")
        folds.append((tuple(train.tolist()), tuple(test.tolist())))
        for target in range(scores.shape[1]):
            source = np.arange(scores.shape[1]) != target
            predictions[test, target] = ridge_predict(
                scores[train][:, source], scores[train, target], scores[test][:, source], penalty=penalty)
    by_target = [prediction_metrics(scores[:, b], predictions[:, b]) for b in range(scores.shape[1])]
    macro = {key: (float(np.mean([row[key] for row in by_target]))
                   if all(row[key] is not None for row in by_target) else None)
             for key in ("mse", "spearman", "pairwise_accuracy")}
    return {"predictions": predictions, "by_target": by_target, "macro": macro, "folds": tuple(folds)}


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    panel = load_frozen_panel()
    lomo = final_transfer(panel["scores"], panel["families"])
    lofo = final_transfer(panel["scores"], panel["families"], mode="lofo")
    # Fixed-artifact reanalysis is deterministic: seeds do not create new model
    # evaluations or independent capability evidence.
    metrics = {f"{mode}_{key}": value for mode, result in [("lomo", lomo), ("lofo", lofo)]
               for key, value in result["macro"].items()}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
            "checks": {"fixed_48_by_7_panel": bool(panel["scores"].shape == (48, 7)),
                       "author_final_to_final_arm": bool(abs(lomo["macro"]["spearman"] - .300) < .002),
                       "lomo_excludes_test_model": bool(all(not set(tr) & set(te) for tr, te in lomo["folds"])),
                       "lofo_excludes_test_family": bool(all(not set(np.asarray(panel["families"])[list(tr)]) & set(np.asarray(panel["families"])[list(te)]) for tr, te in lofo["folds"])),
                       "finite_predictions": bool(np.isfinite(lomo["predictions"]).all() and np.isfinite(lofo["predictions"]).all()),
                       "finite_metrics": bool(all(v is not None and math.isfinite(v) for v in metrics.values()))},
            "metrics": metrics,
            "data": {"source_commit": UPSTREAM_COMMIT, "scores_sha256": SCORES_SHA256,
                     "panel_sha256": PANEL_SHA256, "models": 48, "benchmarks": 7,
                     "process_item_bank_downloaded": False}}
