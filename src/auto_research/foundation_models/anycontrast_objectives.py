"""AnyContrast v1 forward task-dependent objectives on fixed embeddings."""

from __future__ import annotations

from dataclasses import dataclass
from math import exp, isfinite, log, tanh
from typing import Literal

import numpy as np
from numpy.typing import ArrayLike, NDArray

REQUIRES_GPU_VALIDATION = False

Pool = Literal["D", "Y", "A"]


@dataclass(frozen=True)
class OpenCorpusRules:
    """The caller selects the task's Appendix B rules and training step."""

    margin: float | None = 0.1
    match_identical_queries: bool = False
    target_threshold: float | None = None
    query_threshold: float | None = None
    step: int = 0


@dataclass(frozen=True)
class Candidate:
    identifier: str
    embedding: ArrayLike
    marked_wrong: bool = False


@dataclass(frozen=True)
class Objective:
    loss: float
    row_loss: NDArray[np.float64]
    weights: NDArray[np.float64]
    batch_indices: tuple[tuple[int, ...], ...]
    explicit_indices: tuple[tuple[int, ...], ...]


def logit_scale(rho: float = 0.0) -> float:
    """Convert the fixed task-group parameter to the Eq. 9 scale."""
    if not isfinite(rho):
        raise ValueError("rho must be finite")
    beta = log(2.0)
    return 50.0 * exp(beta * tanh(rho / beta))


def _normalized_matrix(values: ArrayLike) -> NDArray[np.float64]:
    embeddings = np.asarray(values, dtype=np.float64)
    if embeddings.ndim != 2 or min(embeddings.shape) == 0 or not np.all(np.isfinite(embeddings)):
        raise ValueError("embeddings must be a nonempty finite matrix")
    if not np.allclose(np.linalg.norm(embeddings, axis=1), 1.0, rtol=0, atol=1e-6):
        raise ValueError("embeddings must already be L2-normalized")
    return embeddings


def _open_corpus_negative(
    score: float,
    positive_score: float,
    target_similarity: float,
    query_similarity: float | None,
    marked_wrong: bool,
    rules: OpenCorpusRules,
) -> tuple[bool, bool]:
    """Return a hard exclusion and a capped near-duplicate exclusion."""
    above_margin = (
        not marked_wrong and rules.margin is not None and score > positive_score + rules.margin
    )
    near_duplicate = (
        rules.step >= 1000
        and not marked_wrong
        and (
            (rules.target_threshold is not None and target_similarity >= rules.target_threshold)
            or (
                query_similarity is not None
                and rules.query_threshold is not None
                and query_similarity >= rules.query_threshold
            )
        )
    )
    return above_margin, near_duplicate


def _open_corpus_row(
    row: int,
    queries: NDArray[np.float64],
    targets: NDArray[np.float64],
    scores: NDArray[np.float64],
    item_ids: tuple[str, ...],
    query_ids: tuple[str, ...] | None,
    explicit: tuple[Candidate, ...],
    explicit_vectors: NDArray[np.float64],
    rules: OpenCorpusRules,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    # Canonical positive always survives. Count other target IDs once in input order.
    seen = {item_ids[row]}
    batch_indices = [row]
    explicit_indices = []
    near_duplicate_count = 0
    positive_score = scores[row, row]
    for col, identifier in enumerate(item_ids):
        if identifier in seen:
            continue
        seen.add(identifier)
        if (
            rules.match_identical_queries
            and query_ids is not None
            and query_ids[col] == query_ids[row]
        ):
            continue
        excluded, near_duplicate = _open_corpus_negative(
            scores[row, col],
            positive_score,
            targets[row] @ targets[col],
            queries[row] @ queries[col],
            False,
            rules,
        )
        if excluded:
            continue
        if near_duplicate and near_duplicate_count < 16:
            near_duplicate_count += 1
            continue
        batch_indices.append(col)

    # Explicit IDs already present anywhere in the batch are excluded before other rules.
    seen.update(item_ids)
    for col, candidate in enumerate(explicit):
        if candidate.identifier in seen:
            continue
        seen.add(candidate.identifier)
        vector = explicit_vectors[col]
        excluded, near_duplicate = _open_corpus_negative(
            queries[row] @ vector,
            positive_score,
            targets[row] @ vector,
            None,
            candidate.marked_wrong,
            rules,
        )
        if excluded:
            continue
        if near_duplicate and near_duplicate_count < 16:
            near_duplicate_count += 1
            continue
        explicit_indices.append(col)
    return tuple(batch_indices), tuple(explicit_indices)


def forward_objective(
    queries: ArrayLike,
    targets: ArrayLike,
    *,
    pool: Pool,
    item_ids: tuple[str, ...],
    candidates: tuple[tuple[Candidate, ...], ...] | None = None,
    labels: tuple[str, ...] | None = None,
    query_ids: tuple[str, ...] | None = None,
    rules: OpenCorpusRules = OpenCorpusRules(),
    rho: float = 0.0,
) -> Objective:
    """Evaluate Eqs. 3–5, 9–10 for an asymmetric single-task batch.

    Appendix B leaves tie/order handling at the near-duplicate cap unspecified.
    This reference uses in-batch order followed by explicit input order.
    """
    query_vectors = _normalized_matrix(queries)
    target_vectors = _normalized_matrix(targets)
    if query_vectors.shape != target_vectors.shape:
        raise ValueError("queries and targets must have the same shape")
    count, dimension = query_vectors.shape
    if pool not in {"D", "Y", "A"} or len(item_ids) != count:
        raise ValueError("select pool D, Y or A and provide one item ID per row")
    if candidates is not None and len(candidates) != count:
        raise ValueError("provide one explicit candidate list per row")
    if (query_ids is not None and len(query_ids) != count) or (
        pool == "D" and rules.match_identical_queries and query_ids is None
    ):
        raise ValueError("provide one normalized query ID per row for identity masking")
    first_by_label: dict[str, int] = {}
    if pool == "Y":
        if labels is None or len(labels) != count:
            raise ValueError("provide one class label per row for pool Y")
        for col, label in enumerate(labels):
            first_by_label.setdefault(label, col)

    if pool == "D":
        if rules.margin is not None and (not isfinite(rules.margin) or rules.margin < 0):
            raise ValueError("margin must be nonnegative and finite")
        for cutoff in (rules.target_threshold, rules.query_threshold):
            if cutoff is not None and (not isfinite(cutoff) or not -1.0 <= cutoff <= 1.0):
                raise ValueError("near-duplicate thresholds must be finite cosines")
        if rules.step < 0:
            raise ValueError("step must be nonnegative")

    scale = logit_scale(rho)
    scores = query_vectors @ target_vectors.T
    rows = []
    batch_indices = []
    explicit_indices = []
    for row in range(count):
        others = () if candidates is None or pool == "Y" else candidates[row]
        vectors = (
            _normalized_matrix([candidate.embedding for candidate in others])
            if others
            else np.empty((0, dimension))
        )
        if vectors.shape[1] != dimension:
            raise ValueError("explicit candidates must match the embedding dimension")
        kept_batch = (row,)
        kept_explicit: tuple[int, ...] = ()
        if pool == "D":
            kept_batch, kept_explicit = _open_corpus_row(
                row,
                query_vectors,
                target_vectors,
                scores,
                item_ids,
                query_ids,
                others,
                vectors,
                rules,
            )
        elif pool == "Y" and labels is not None:
            kept_batch += tuple(
                col for label, col in first_by_label.items() if label != labels[row]
            )
        else:
            kept_explicit = tuple(
                col for col, candidate in enumerate(others) if candidate.identifier != item_ids[row]
            )
        batch_indices.append(kept_batch)
        explicit_indices.append(kept_explicit)
        selected = np.concatenate(
            (scores[row, list(kept_batch)], vectors[list(kept_explicit)] @ query_vectors[row])
        )
        rows.append(float(np.logaddexp.reduce(scale * (selected - scores[row, row]))))

    losses = np.asarray(rows)
    weights = np.ones(count)
    if pool != "A":
        weights = np.maximum(np.sqrt(-np.expm1(-losses)), 0.05)
        weights *= count / weights.sum()
    return Objective(
        float(np.mean(weights * losses)),
        losses,
        weights,
        tuple(batch_indices),
        tuple(explicit_indices),
    )


def cosent_loss(similarities: ArrayLike, grades: ArrayLike) -> float:
    """Return the weighted Eq. 7 loss for the five graded tasks in Appendix B."""
    scores = np.asarray(similarities, dtype=np.float64)
    ranks = np.asarray(grades, dtype=np.float64)
    if (
        scores.ndim != 1
        or scores.size == 0
        or scores.shape != ranks.shape
        or np.any(~np.isfinite(ranks))
        or np.any(~np.isfinite(scores) | (np.abs(scores) > 1.0 + 1e-6))
    ):
        raise ValueError("provide equally sized finite vectors of cosine scores and grades")
    lower, higher = np.nonzero(ranks[:, None] < ranks[None, :])
    differences = (scores[lower] - scores[higher]) / 0.05
    return float(0.8 * np.logaddexp.reduce(differences, initial=0.0))


def diagnostic(seed: int, *, device: str = "cpu") -> dict[str, object]:
    """Evaluate seeded algebraic controls on a small synthetic batch."""
    if device != "cpu":
        raise ValueError("AnyContrast fixed-embedding diagnostic requires CPU")
    basis, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(6, 6)))
    queries = basis[:3]
    targets = np.stack((basis[1], basis[2], basis[2]))
    ids = ("a", "b", "b")
    candidates = (
        (Candidate("wrong", basis[0]), Candidate("listed-positive-copy", targets[0])),
        (),
        (),
    )
    unmasked = forward_objective(
        queries,
        targets,
        pool="D",
        item_ids=ids,
        candidates=candidates,
        rules=OpenCorpusRules(margin=None),
    )
    retrieval = forward_objective(queries, targets, pool="D", item_ids=ids, candidates=candidates)
    classes = forward_objective(queries, targets, pool="Y", item_ids=ids, labels=("a", "b", "b"))
    options = forward_objective(
        queries,
        targets,
        pool="A",
        item_ids=ids,
        candidates=((Candidate("a", targets[0]), Candidate("wrong", basis[0])), (), ()),
    )
    graded = cosent_loss((-0.5, 0.0, 0.5), (0, 1, 2))
    reversed_graded = cosent_loss((0.5, 0.0, -0.5), (0, 1, 2))
    return {
        "device": device,
        "seed": seed,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "checks": {
            "margin_removes_too_strong_negative": bool(
                retrieval.explicit_indices[0] == (1,)
                and retrieval.row_loss[0] < unmasked.row_loss[0]
            ),
            "classes_use_first_other_label": classes.batch_indices == ((0, 1), (1, 0), (2, 0)),
            "options_keep_only_explicit_distractor": (
                options.batch_indices[0] == (0,) and options.explicit_indices[0] == (1,)
            ),
            "correct_grade_order_lowers_loss": graded < reversed_graded,
        },
        "metrics": {
            "retrieval_loss": retrieval.loss,
            "unmasked_retrieval_loss": unmasked.loss,
            "class_loss": classes.loss,
            "option_loss": options.loss,
            "graded_loss": graded,
            "reversed_grade_loss": reversed_graded,
        },
    }
