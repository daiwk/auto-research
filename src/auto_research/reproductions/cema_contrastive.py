"""CEMA Stage 2 structured negative groups and explicit weighted InfoNCE."""

from __future__ import annotations

from collections.abc import Collection, Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False
EVENT_WEIGHTS = {"note_click": 1.0, "product_click": 0.5, "poi_navigation": 0.5}


@dataclass(frozen=True)
class Entity:
    item_id: str
    poi_id: str
    entity_type: str
    city: str
    category: str


def sample_negatives(
    anchor_poi: str, positive: Entity, linked_pois: Collection[str],
    catalog: Sequence[Entity], *, rng: np.random.Generator,
) -> tuple[Entity, ...]:
    """Draw up to two city/category hard negatives and fill four distinct slots.

    The random pool consists of the remaining type-matched eligible entities.
    The paper does not specify exact RNG or ordering for random backfill.
    """
    excluded_pois = {anchor_poi, positive.poi_id, *linked_pois}
    if len({item.item_id for item in catalog}) != len(catalog):
        raise ValueError("catalog item IDs must be unique")
    eligible = [item for item in catalog
                if item.entity_type == positive.entity_type and item.poi_id not in excluded_pois
                and item.item_id != positive.item_id]
    if len(eligible) < 4:
        raise ValueError("four type- and POI-eligible negatives required")
    hard = [i for i, item in enumerate(eligible)
            if (item.city, item.category) == (positive.city, positive.category)]
    selected = rng.choice(hard, size=min(2, len(hard)), replace=False).tolist()
    remaining = [i for i in range(len(eligible)) if i not in selected]
    selected.extend(rng.choice(remaining, size=4 - len(selected), replace=False))
    return tuple(eligible[i] for i in selected)


def alignment_loss(
    anchors: ArrayLike, candidates: ArrayLike, events: Sequence[str], *, temperature: float = 0.07,
) -> float:
    """Eqs. (4)–(5) on normalized vectors, positive column first in every group."""
    queries = np.asarray(anchors, dtype=np.float64)
    targets = np.asarray(candidates, dtype=np.float64)
    if (queries.ndim != 2 or not all(queries.shape)
        or targets.shape != (len(queries), 5, queries.shape[1]) or len(events) != len(queries)):
        raise ValueError("each anchor requires one positive, four negatives and an event")
    if not np.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and positive")
    for vectors in (queries, targets):
        if not np.isfinite(vectors).all() or not np.allclose(
            np.linalg.norm(vectors, axis=-1), 1, rtol=0, atol=1e-6
        ):
            raise ValueError("embeddings must be finite, L2-normalized vectors")
    try:
        weights = np.array([EVENT_WEIGHTS[event] for event in events])
    except KeyError as exc:
        raise ValueError(f"unknown behavioral event: {exc.args[0]}") from exc
    scores = np.einsum("bd,bkd->bk", queries, targets)
    with np.errstate(over="ignore"):
        # Subtract the positive score before dividing, keeping its logit zero.
        row_loss = np.logaddexp.reduce((scores - scores[:, :1]) / temperature, axis=1)
        loss = float(np.sum((row_loss / len(weights)) * weights))
    if not np.isfinite(loss):
        raise ValueError("alignment loss is outside the float64 range")
    return loss


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CEMA alignment diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    positive = Entity("positive", "visited", "note", "city", "breakfast")
    pool = [Entity(str(i), f"p{i}", "note", "city" if i < 3 else "other", "breakfast")
            for i in range(7)]
    pool += [Entity("linked", "forbidden", "note", "city", "breakfast"),
             Entity("wrong-type", "shop", "product", "city", "breakfast")]
    negatives = sample_negatives("anchor", positive, ("forbidden",), pool, rng=rng)
    anchors = [[1, 0], [1, 0]]
    candidates = [[[1, 0], [0, 1], [0, -1], [-1, 0], [-1, 0]]] * 2
    value = alignment_loss(anchors, candidates, ["note_click", "poi_navigation"], temperature=.5)
    expected = .75 * float(np.log1p(2 * np.exp(-2) + 2 * np.exp(-4)))
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "two_hard_slots_and_distinct_negatives": (all(n.city == "city" for n in negatives[:2])
                                                       and len(set(negatives)) == 4),
            "type_and_poi_exclusions": all(n.entity_type == "note" and n.poi_id != "forbidden" for n in negatives),
            "explicit_denominators_and_group_count_mean": bool(np.isclose(value, expected, rtol=0, atol=1e-12)),
        },
        "metrics": {"weighted_alignment_loss": value, "negative_count": len(negatives),
                    "analytic_absolute_error": abs(value - expected)},
    }
