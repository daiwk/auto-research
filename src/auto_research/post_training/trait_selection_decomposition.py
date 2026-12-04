"""TSD, 2612.04323v1 §3, Algorithm 1: CPU score-gradient decomposition.

Inputs are caller-supplied per-completion gradients of log policy probability,
not rewards standing in for gradients. Training and readout samples must be
independent; this numerical kernel cannot authenticate their provenance.
Only the stated vanilla-SGD single-step decomposition is implemented, not the
AdamW/GRPO/KL generalization or an LLM training/trait-detection pipeline.
"""
from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name, ndim):
    value = np.asarray(value, dtype=float)
    if value.ndim != ndim or not value.size or not np.isfinite(value).all():
        raise ValueError(f"{name}: finite nonempty {ndim}D array required")
    return value


def _labels(value, size):
    value = _array(value, "labels", 1)
    if value.shape != (size,) or not np.isin(value, [0, 1]).all():
        raise ValueError("one binary trait label per completion required")
    return value


def decompose(train_scores, train_labels, rewards, readout_scores, readout_labels,
              *, learning_rate=1.0):
    """Algorithm 1 with independently sampled, possibly unequal batch sizes.

    Readout covariance uses Nro-1; training means use Ntr. S and W separately
    can be sample-biased, while S+W exactly recovers the sampled centered-SGD
    update projected onto the unbiased readout-gradient estimator. Empty trait
    classes use the paper's S=0 and globally centered W branch.
    """
    # Check original storage BEFORE dtype conversion: converting int/float32
    # views independently to float64 would otherwise hide their aliasing.
    if (train_scores is readout_scores
            or (isinstance(train_scores, np.ndarray) and isinstance(readout_scores, np.ndarray)
                and np.shares_memory(train_scores, readout_scores))):
        raise ValueError("training and independent readout arrays must not alias")
    train = _array(train_scores, "training score gradients", 2)
    readout = _array(readout_scores, "readout score gradients", 2)
    if readout.shape[0] < 2 or train.shape[1] != readout.shape[1]:
        raise ValueError("Nro>=2 and common parameter coordinates required")
    if np.shares_memory(train, readout):
        raise ValueError("training and independent readout arrays must not alias")
    labels = _labels(train_labels, len(train))
    ro_labels = _labels(readout_labels, len(readout))
    reward = _array(rewards, "rewards", 1)
    if reward.shape != (len(train),) or not math.isfinite(learning_rate) or learning_rate < 0:
        raise ValueError("aligned rewards and nonnegative finite learning rate required")
    with np.errstate(over="raise", invalid="raise"):
        try:
            g_ro = ((ro_labels - ro_labels.mean())[:, None] * readout).sum(0) / (len(readout) - 1)
            p = float(labels.mean())
            g_tr = ((labels - p)[:, None] * train).mean(0)
            update = ((reward - reward.mean())[:, None] * train).mean(0)
            if p in (0.0, 1.0):
                gap = 0.0
                within_update = update
            else:
                yes = labels.astype(bool)
                positive, negative = reward[yes].mean(), reward[~yes].mean()
                gap = float(positive - negative)
                centered = reward - np.where(yes, positive, negative)
                within_update = (centered[:, None] * train).mean(0)
            selection = float(learning_rate * gap * np.dot(g_ro, g_tr))
            within = float(learning_rate * np.dot(g_ro, within_update))
            total = float(learning_rate * np.dot(g_ro, update))
        except FloatingPointError as exc:
            raise ValueError("decomposition is not representable at float64 precision") from exc
    values = [selection, within, total, gap, *g_ro, *g_tr, *update]
    if not np.isfinite(values).all():
        raise ValueError("nonfinite decomposition")
    return {"selection": selection, "within": within, "total": total,
            "reward_gap": gap, "train_trait_rate": p,
            "readout_gradient": g_ro, "train_probability_gradient": g_tr,
            "sampled_update_gradient": update}


def decompose_prompts(training: Sequence, readout_scores, readout_labels,
                      *, weights=None, learning_rate=1.0):
    """Mix prompt-specific products, never product of globally pooled means.

    Each training entry is (scores, labels, rewards). Readout samples represent
    one fixed readout distribution, independently drawn from all training data.
    Weights are fixed sampling probabilities, not selected using test outcomes.
    """
    if not len(training):
        raise ValueError("at least one training prompt required")
    weight = (np.ones(len(training)) / len(training) if weights is None
              else _array(weights, "prompt probabilities", 1))
    if (weight.shape != (len(training),) or (weight < 0).any()
            or not np.isclose(weight.sum(), 1.0, rtol=0, atol=1e-12)):
        raise ValueError("fixed nonnegative prompt probabilities must sum to one")
    parts = [decompose(*batch, readout_scores, readout_labels,
                       learning_rate=learning_rate) for batch in training]
    result = {key: float(np.dot(weight, [part[key] for part in parts]))
              for key in ("selection", "within", "total")}
    if not all(math.isfinite(value) for value in result.values()):
        raise ValueError("nonfinite prompt mixture")
    return {**result, "per_prompt": parts}


def categorical_scores(logits, completions):
    """Exact log-softmax score derivatives for a tiny categorical policy.

    This is a genuine analytic score function used by tests, not an LLM-gradient
    importer or random vectors advertised as per-rollout gradients.
    """
    logits = _array(logits, "categorical logits", 1)
    ids = np.asarray(completions)
    if (ids.ndim != 1 or not ids.size or ids.dtype.kind not in "iu"
            or (ids < 0).any() or (ids >= len(logits)).any()):
        raise ValueError("valid categorical completion indices required")
    p = np.exp(logits - logits.max())
    p /= p.sum()
    return np.eye(len(logits))[ids] - p


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    rng = np.random.default_rng(seed)
    logits = np.array([0.2, -0.1, 0.5, -0.3])
    p = np.exp(logits - logits.max()); p /= p.sum()
    training = rng.choice(4, size=64, p=p)
    readout = rng.choice(4, size=79, p=p)  # separate draw, not training reuse
    trait = np.array([1, 1, 0, 0])
    reward = np.array([0.8, -0.1, 0.3, 0.5])
    ts, rs = categorical_scores(logits, training), categorical_scores(logits, readout)
    result = decompose(ts, trait[training], reward[training], rs, trait[readout], learning_rate=.01)
    constant = decompose(ts, trait[training], np.ones(64), rs, trait[readout])
    empty = decompose(ts, np.zeros(64), reward[training], rs, trait[readout])
    error = abs(result["selection"] + result["within"] - result["total"])
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
            "checks": {"sampled_update_decomposition": bool(error < 1e-12),
                       "constant_reward_zero": bool(constant["total"] == 0),
                       "empty_class_boundary": bool(empty["selection"] == 0 and np.isclose(empty["within"], empty["total"])),
                       "true_categorical_score_derivatives": bool(np.allclose(p @ (np.eye(4) - p), 0)),
                       "finite_components": bool(np.isfinite([result[k] for k in ("selection", "within", "total")]).all())},
            "metrics": {"selection": result["selection"], "within": result["within"],
                        "total": result["total"], "decomposition_error": error}}
