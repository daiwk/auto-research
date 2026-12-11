from math import exp, log, log1p, sqrt

import numpy as np
import pytest

from auto_research.foundation_models.anycontrast_objectives import (
    Candidate,
    OpenCorpusRules,
    cosent_loss,
    diagnostic,
    forward_objective,
    logit_scale,
)


def test_open_corpus_masks_identity_margin_and_identical_queries():
    a, b, c, d = np.eye(4)
    result = forward_objective(
        [a, a, b, d],
        [b, c, b, d],
        pool="D",
        item_ids=("positive", "alias-query-target", "positive", "retained"),
        query_ids=("same", "same", "different-2", "different-3"),
        candidates=(
            (
                Candidate("known-batch-target", c),
                Candidate("retained", c),
                Candidate("strong-mined", a),
                Candidate("verified-wrong", a, marked_wrong=True),
                Candidate("verified-wrong", a, marked_wrong=True),
            ),
            (),
            (),
            (),
        ),
        rules=OpenCorpusRules(match_identical_queries=True),
    )
    assert result.batch_indices[0] == (0, 3)
    assert result.explicit_indices[0] == (0, 3)
    assert result.row_loss[0] == pytest.approx(log(3 + exp(50)))
    unnormalized = np.maximum(np.sqrt(1 - np.exp(-result.row_loss)), 0.05)
    assert result.weights == pytest.approx(4 * unnormalized / unnormalized.sum())
    assert result.loss == pytest.approx(np.average(result.row_loss, weights=unnormalized))


def test_near_duplicates_start_at_step_1000_and_wrong_explicit_candidate_survives():
    a, b, c, d = np.eye(4)
    args = dict(
        pool="D",
        item_ids=("positive", "similar-query", "similar-target", "d"),
        candidates=(
            (
                Candidate("explicit-near", b),
                Candidate("verified-wrong", b, marked_wrong=True),
            ),
            (),
            (),
            (),
        ),
    )
    rules = dict(margin=None, target_threshold=0.97, query_threshold=0.97)
    queries = [a, a, c, d]
    targets = [b, c, b, d]
    before = forward_objective(queries, targets, rules=OpenCorpusRules(**rules, step=999), **args)
    after = forward_objective(queries, targets, rules=OpenCorpusRules(**rules, step=1000), **args)
    assert before.batch_indices[0] == (0, 1, 2, 3)
    assert after.batch_indices[0] == (0, 3)
    assert after.explicit_indices[0] == (1,)


def test_near_duplicate_cap_preserves_additional_candidates():
    query, target = np.eye(2)
    result = forward_objective(
        [query],
        [target],
        pool="D",
        item_ids=("positive",),
        candidates=(tuple(Candidate(str(index), target) for index in range(18)),),
        rules=OpenCorpusRules(target_threshold=0.97, step=1000),
    )
    assert result.explicit_indices == ((16, 17),)
    assert result.loss == pytest.approx(log(3))


def test_class_examples_and_per_query_options_share_no_extra_negatives():
    a, b, c = np.eye(3)
    common = dict(item_ids=("a", "b", "c"))
    classes = forward_objective([a, b, c], [a, b, c], pool="Y", labels=("X", "Y", "Y"), **common)
    assert classes.batch_indices == ((0, 1), (1, 0), (2, 0))
    assert classes.explicit_indices == ((), (), ())
    assert classes.row_loss[0] == pytest.approx(log1p(exp(-50)))

    options = forward_objective(
        [a, b, c],
        [a, b, c],
        pool="A",
        candidates=((Candidate("b", b), Candidate("a", a)), (), ()),
        **common,
    )
    assert options.batch_indices == ((0,), (1,), (2,))
    assert options.explicit_indices == ((0,), (), ())
    assert options.row_loss == pytest.approx([log1p(exp(-50)), 0, 0])
    assert options.weights.tolist() == [1, 1, 1]


def test_weighted_cosent_checks_only_strict_grade_pairs():
    scores, grades = [-0.25, 0.20, 0.25], [1, 2, 2]
    assert cosent_loss(scores, grades) == pytest.approx(0.8 * log1p(exp(-9) + exp(-10)))
    assert cosent_loss(scores, [1, 1, 1]) == 0
    assert cosent_loss(scores, grades) < cosent_loss(scores, [2, 1, 1])
    assert logit_scale(0) == 50
    assert 50 < logit_scale(sqrt(2)) < 100
    assert 25 < logit_scale(-sqrt(2)) < 50


def test_input_validation_and_cpu_diagnostic():
    with pytest.raises(ValueError, match="L2-normalized"):
        forward_objective([[1, 1]], [[1, 0]], pool="A", item_ids=("a",))
    with pytest.raises(ValueError, match="class label"):
        forward_objective([[1, 0]], [[1, 0]], pool="Y", item_ids=("a",))
    with pytest.raises(ValueError, match="cosine scores"):
        cosent_loss([float("nan")], [1])
    with pytest.raises(ValueError, match="requires CPU"):
        diagnostic(42, device="cuda")
    first = diagnostic(42)
    assert first == diagnostic(42)
    assert first["seed"] == 42
    assert first["device"] == "cpu"
    assert first["evaluation_tier"] == "l1_mechanism"
    assert first["diagnostic_only"] is True
    assert all(first["checks"].values())
    assert all(np.isfinite(list(first["metrics"].values())))
