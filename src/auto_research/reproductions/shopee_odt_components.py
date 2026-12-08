"""Context-only attention and the per-selection KV update from Shopee ODT §3.5."""

from __future__ import annotations

from math import sqrt

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _context_arrays(keys, values):
    keys = np.asarray(keys, dtype=np.float64)
    values = np.asarray(values, dtype=np.float64)
    if (
        keys.ndim != 3
        or keys.shape != values.shape
        or not keys.shape[0]
        or not keys.shape[2]
        or not np.isfinite(keys).all()
        or not np.isfinite(values).all()
    ):
        raise ValueError("context keys and values require matching finite (head, slot, width) arrays")
    return keys, values


def odt_context_attention(queries, context_keys, context_values):
    """Evaluate Eq. (8) for projected candidate queries and shared context KV.

    Queries have shape (head, candidate, width). KV has shape (head, context,
    width). The output has the query shape. An empty context returns zero.
    """
    keys, values = _context_arrays(context_keys, context_values)
    queries = np.asarray(queries, dtype=np.float64)
    if (
        queries.ndim != 3
        or queries.shape[0] != keys.shape[0]
        or queries.shape[2] != keys.shape[2]
        or not np.isfinite(queries).all()
    ):
        raise ValueError("finite candidate queries require the same head count and width as context")
    if keys.shape[1] == 0:
        return np.zeros_like(queries)

    with np.errstate(over="ignore", invalid="ignore", under="ignore"):
        logits = (queries / sqrt(queries.shape[-1])) @ keys.swapaxes(-1, -2)
        if not np.isfinite(logits).all():
            raise ValueError("attention logits are not representable at float64 precision")
        weights = np.exp(logits - logits.max(axis=-1, keepdims=True))
        weights /= weights.sum(axis=-1, keepdims=True)
        output = weights @ values
    if not np.isfinite(output).all():
        raise ValueError("attention output is not representable at float64 precision")
    return output


def append_selected_context(context_keys, context_values, selected_key, selected_value):
    """Append only the newly selected item's projected layer KV for the next round."""
    keys, values = _context_arrays(context_keys, context_values)
    selected_key = np.asarray(selected_key, dtype=np.float64)
    selected_value = np.asarray(selected_value, dtype=np.float64)
    slot_shape = (keys.shape[0], keys.shape[2])
    if (
        selected_key.shape != slot_shape
        or selected_value.shape != slot_shape
        or not np.isfinite(selected_key).all()
        or not np.isfinite(selected_value).all()
    ):
        raise ValueError("selected key and value require finite (head, width) arrays")
    return (
        np.concatenate((keys, selected_key[:, None, :]), axis=1),
        np.concatenate((values, selected_value[:, None, :]), axis=1),
    )


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Compare shared context SDPA with an explicit one-candidate-at-a-time oracle."""
    if device != "cpu":
        raise ValueError("Shopee ODT references support only cpu")
    rng = np.random.default_rng(seed)
    queries = rng.normal(size=(2, 4, 3))
    keys = rng.normal(size=(2, 3, 3))
    values = rng.normal(size=(2, 3, 3))
    actual = odt_context_attention(queries, keys, values)
    expected = np.empty_like(actual)
    for h, i in np.ndindex(queries.shape[:2]):
        weights = np.exp(keys[h] @ queries[h, i] / sqrt(queries.shape[-1]))
        expected[h, i] = (weights @ values[h]) / weights.sum()
    empty_context = odt_context_attention(queries, keys[:, :0], values[:, :0])
    updated_keys, updated_values = append_selected_context(
        keys, values, rng.normal(size=(2, 3)), rng.normal(size=(2, 3)),
    )
    # Each candidate's output is invariant to the presence of the other queries.
    isolated = odt_context_attention(queries[:, 1:2], keys, values)
    error = float(np.max(np.abs(actual - expected)))
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "checks": {
            "matches_equation_8": error < 1e-12,
            "empty_context_returns_zero": bool(np.all(empty_context == 0)),
            "no_candidate_side_interaction": bool(np.allclose(isolated, actual[:, 1:2])),
            "only_one_selected_token_appended": bool(
                updated_keys.shape[1] == keys.shape[1] + 1
                and np.array_equal(updated_keys[:, :-1], keys)
                and np.array_equal(updated_values[:, :-1], values)
            ),
        },
        "metrics": {
            "max_abs_attention_reference_error": error,
            "empty_context_nonzero_outputs": int(np.count_nonzero(empty_context)),
            "context_slots_after_append": updated_keys.shape[1],
        },
    }
