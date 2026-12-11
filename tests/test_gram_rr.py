import numpy as np
import pytest

from auto_research.reproductions.gram_rr import context_negatives, context_retrieval_loss, diagnostic

PARAMETERS = dict(
    exposed=("clicked-a", "clicked-b", "discarded-current-click", "negative"),
    clicked=("clicked-a", "clicked-b", "discarded-current-click"),
    retained_branch={"clicked-a": "same", "clicked-b": "same"},
    other_retained=(("discarded-current-click", "clicked-b", "negative"),),
    branch_embeddings={"same": [1.0, 0.0]},
    item_embeddings={"clicked-a": [1.0, 0.0], "clicked-b": [0.0, 1.0], "negative": [-1.0, 0.0]},
)


def test_negative_union_deduplicates_and_removes_nonretained_current_clicks():
    assert context_negatives(
        ("a", "b", "d", "n1", "n1"), ("a", "b", "d"), (("d", "n1", "n2"), ("a", "n2"))
    ) == ("n1", "n2")


def test_own_denominator_per_clicked_item_and_shared_same_category_branch():
    result = context_retrieval_loss(**PARAMETERS, temperature=0.5)
    assert result.alignment == pytest.approx(np.mean(np.log1p(np.exp([-4.0, -2.0]))))
    assert result.rpa == pytest.approx(np.mean(np.log1p(np.exp([-2.0, -1.0]))))
    assert result.total == pytest.approx(result.alignment + result.rpa)
    assert result.negative_count == 1


def test_targets_are_averaged_by_item_not_branch():
    items = PARAMETERS["item_embeddings"] | {"extra-click": [0.0, 1.0]}
    result = context_retrieval_loss(
        **(PARAMETERS | {
            "exposed": PARAMETERS["exposed"] + ("extra-click",),
            "clicked": PARAMETERS["clicked"] + ("extra-click",),
            "retained_branch": PARAMETERS["retained_branch"] | {"extra-click": "other"},
            "branch_embeddings": {"same": [1.0, 0.0], "other": [0.0, 1.0]},
            "item_embeddings": items,
        }),
        temperature=1.0,
    )
    assert result.alignment == pytest.approx(np.mean(np.log1p(np.exp([-2.0, -1.0, -1.0]))))


def test_rpa_does_not_use_contrastive_temperature():
    cold = context_retrieval_loss(**PARAMETERS, temperature=0.1)
    warm = context_retrieval_loss(**PARAMETERS, temperature=1.0)
    assert cold.alignment < warm.alignment
    assert cold.rpa == warm.rpa


def test_cosine_is_invariant_to_independent_positive_rescaling():
    expected = context_retrieval_loss(**PARAMETERS, temperature=0.5)
    replacement = {
        "branch_embeddings": {"same": [1e308, 0]},
        "item_embeddings": {"clicked-a": [1e-300, 0], "clicked-b": [0, 1e308], "negative": [-1e-300, 0]},
    }
    actual = context_retrieval_loss(**(PARAMETERS | replacement), temperature=0.5)
    assert actual == expected


def test_impression_only_does_not_read_encoders_or_item_embeddings():
    result = context_retrieval_loss(exposed=("imp",), clicked=(), retained_branch={},
        other_retained=(("batch",),), branch_embeddings={}, item_embeddings={}, temperature=0.4)
    assert result.total == 0.0
    assert result.negative_count == 2


def test_stable_contrastive_loss_for_wrong_direction_under_tiny_temperature():
    result = context_retrieval_loss(
        **(PARAMETERS | {"branch_embeddings": {"same": [-1.0, 0.0]}}), temperature=1e-150,
    )
    assert result.alignment == pytest.approx(1.5e150)
    assert np.isfinite(result.rpa)


@pytest.mark.parametrize("temperature", [0, -0.1, np.inf, np.nan])
def test_requires_valid_temperature(temperature):
    with pytest.raises(ValueError, match="temperature"):
        context_retrieval_loss(**PARAMETERS, temperature=temperature)


@pytest.mark.parametrize(
    "overrides, reason",
    [
        ({"clicked": ("clicked-a", "clicked-b", "not-exposed")}, "exposed"),
        ({"retained_branch": {"negative": "same"}}, "retained"),
        ({"retained_branch": {}}, "negative pairs"),
        ({"exposed": PARAMETERS["clicked"], "other_retained": ()}, "negative pairs"),
        ({"item_embeddings": {}}, "missing"),
        ({"branch_embeddings": {"same": [0.0, 0.0]}}, "nonzero"),
        ({"branch_embeddings": {"same": [0.0, np.nan]}}, "finite"),
        ({"branch_embeddings": {"same": [0.0, 0.0, 1.0]}}, "widths"),
    ],
)
def test_rejects_undefined_retrieval_inputs(overrides, reason):
    with pytest.raises(ValueError, match=reason):
        context_retrieval_loss(**(PARAMETERS | overrides), temperature=0.5)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_retrieval_cpu_envelope(seed):
    result = diagnostic(seed)
    assert result["seed"] == seed and result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism" and result["diagnostic_only"]
    assert all(result["checks"].values())
    assert np.isfinite(list(result["metrics"].values())).all()


def test_requires_cpu():
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(device="cuda")
