"""REM Eqs7-14 CPU factor scoring and hierarchical ranking, not a VLM.

Q^g tier thresholds are not specified in the paper: validated tiers must be
supplied explicitly. No invented quantizer, policy teacher or hidden labels.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

REQUIRES_GPU_VALIDATION = False
GRANULARITIES = {2, 3, 4, 5, 8}


def _real(value, name, *, nonnegative=False):
    if type(value) not in (int, float):
        raise ValueError(f"{name} must be a finite real, not bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds finite range") from exc
    if not math.isfinite(result) or (nonnegative and result < 0):
        raise ValueError(f"invalid {name}")
    return result


def attribute_pairs(value):
    """Typed schema keys/values, no normalization guessing or duplicate counts."""
    if isinstance(value, (str, bytes, dict)):
        raise ValueError("explicit key-value pairs required")
    try:
        raw = tuple(value)
        if any(not isinstance(row, (tuple, list)) for row in raw):
            raise ValueError("each pair must be an explicit tuple/list")
        rows = tuple(tuple(row) for row in raw)
    except TypeError as exc:
        raise ValueError("explicit key-value pairs required") from exc
    if any(len(row) != 2 or any(type(x) is not str or not x.strip() for x in row) for row in rows):
        raise ValueError("nonempty string keys/values required")
    return frozenset(rows)


def avf_ipf(catalog_size, catalog_count, candidate_size, candidate_count):
    """Eqs7-9 product occurrence counts, using natural logarithms."""
    values = (catalog_size, catalog_count, candidate_size, candidate_count)
    if any(type(v) is not int for v in values):
        raise ValueError("integer product counts required, not bool")
    if (catalog_size < 1 or not 0 <= catalog_count <= catalog_size or candidate_size < 1
            or not 0 <= candidate_count <= candidate_size):
        raise ValueError("counts must lie within their own populations")
    return ((math.log(catalog_size + 1) - math.log(catalog_count + 1)) *
            (math.log(candidate_size + 1) - math.log(candidate_count + 1)))


@dataclass(frozen=True)
class Policy:
    multipliers: tuple[tuple[str, float], ...] = ()
    order: tuple[str, str] = ("vis", "attr")
    visual_granularity: int = 4
    attribute_granularity: int = 4

    def __post_init__(self):
        try:
            values = tuple(tuple(row) for row in self.multipliers)
        except TypeError as exc:
            raise ValueError("unique factor multipliers required") from exc
        if (any(len(row) != 2 or type(row[0]) is not str or not row[0].strip() for row in values)
                or len({row[0] for row in values}) != len(values)):
            raise ValueError("unique nonempty factor names required")
        converted = tuple((name, _real(weight, "rho", nonnegative=True)) for name, weight in values)
        try:
            order = tuple(self.order)
        except TypeError as exc:
            raise ValueError("two-axis order required") from exc
        if any(v > 5 for _, v in converted) or order not in (("vis", "attr"), ("attr", "vis")):
            raise ValueError("rho in [0,5] and a permutation of the two axes required")
        if any(type(g) is not int or g not in GRANULARITIES for g in (self.visual_granularity, self.attribute_granularity)):
            raise ValueError("paper policy granularities are 2,3,4,5,8")
        object.__setattr__(self, "multipliers", converted)
        object.__setattr__(self, "order", order)


def factor_scores(query_pairs, catalog, candidate_ids, *, policy: Policy):
    """Eqs10-12: catalog and candidate product sets are caller supplied.

    No reference relevance labels are accepted by this scoring boundary.
    Counts use set membership per product, not repeated inventory rows.
    """
    if not isinstance(catalog, dict) or not catalog or not isinstance(policy, Policy):
        raise ValueError("nonempty product catalog and typed policy required")
    if any(type(key) is not str or not key.strip() for key in catalog):
        raise ValueError("nonempty product IDs required")
    products = {key: attribute_pairs(value) for key, value in catalog.items()}
    if isinstance(candidate_ids, (str, bytes)):
        raise ValueError("unique candidate IDs required")
    try:
        ids = tuple(candidate_ids)
    except TypeError as exc:
        raise ValueError("unique candidate IDs required") from exc
    if not ids or any(type(x) is not str or x not in products for x in ids) or len(set(ids)) != len(ids):
        raise ValueError("unique candidates must be in catalog")
    query, rho = attribute_pairs(query_pairs), dict(policy.multipliers)
    weights = {}
    for pair in query:
        weight = avf_ipf(len(products), sum(pair in p for p in products.values()),
                         len(ids), sum(pair in products[key] for key in ids))
        weights[pair] = rho.get(pair[0], 1.) * weight
    return {key: math.fsum(weights[pair] for pair in query & products[key]) for key in ids}


def hierarchical_rank(personalized_scores, visual_tiers, attribute_tiers, *, policy: Policy):
    """Eq14; lower tier is better, higher personalization breaks joint ties.

    The caller owns Q^g. Equal full keys retain input order as an explicitly
    local deterministic tie convention, not an additional semantic score.
    """
    mappings = (personalized_scores, visual_tiers, attribute_tiers)
    if (not isinstance(policy, Policy) or any(not isinstance(m, dict) or not m for m in mappings)
            or any(set(m) != set(personalized_scores) for m in mappings)):
        raise ValueError("three aligned nonempty candidate mappings required")
    if any(type(key) is not str or not key.strip() for key in personalized_scores):
        raise ValueError("nonempty product IDs required")
    personalized = {key: _real(value, "personalized score") for key, value in personalized_scores.items()}
    for tiers, count in ((visual_tiers, policy.visual_granularity), (attribute_tiers, policy.attribute_granularity)):
        if any(type(v) is not int or not 0 <= v < count for v in tiers.values()):
            raise ValueError("explicit integer tiers must lie in [0,g)")
    axes = {"vis": visual_tiers, "attr": attribute_tiers}
    return tuple(sorted(personalized, key=lambda c: (axes[policy.order[0]][c], axes[policy.order[1]][c], -personalized[c])))


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("unsigned 32-bit seed and CPU-only execution required")
    # Explicit teaching controls, not model predictions or true relevance labels.
    products = {"a": [("volume", "200"), ("color", "red")],
                "b": [("volume", "250"), ("color", "red")],
                "c": [("volume", "250"), ("color", "red")]}
    scores = factor_scores(products["a"], products, ["a", "b", "c"], policy=Policy())
    p = {"a": .2, "b": .9, "c": .1}
    vis, attr = {"a": 1, "b": 0, "c": 0}, {"a": 0, "b": 1, "c": 1}
    visual_first = hierarchical_rank(p, vis, attr, policy=Policy())
    attribute_first = hierarchical_rank(p, vis, attr, policy=Policy(order=("attr", "vis")))
    checks = {"ubiquitous_factor_has_zero_weight": avf_ipf(3, 3, 3, 3) == 0,
        "rare_matching_pair_positive": math.isclose(scores["a"], math.log(2)**2),
        "unmatched_candidates_receive_zero": scores["b"] == scores["c"] == 0.,
        "visual_priority_cannot_be_overridden_by_factor": visual_first == ("b", "c", "a"),
        "intent_can_swap_axis_priority": attribute_first == ("a", "b", "c"),
        "personalization_only_breaks_joint_ties": visual_first.index("b") < visual_first.index("c"),
        "zero_rho_disables_factor": factor_scores(products["a"], products, list(products), policy=Policy(multipliers=(("volume", 0.),)))["a"] == 0,
        "duplicate_pairs_not_double_counted": factor_scores(products["a"] * 2, products, list(products), policy=Policy()) == scores}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": checks, "metrics": {"matching_factor_score": scores["a"],
                "ubiquitous_factor_weight": 0., "candidate_count": len(products)}}
