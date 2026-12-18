"""Paper-specific numerical and protocol controls for the closure CPU components."""

import importlib
import json
from pathlib import Path

import numpy as np
import pytest

from auto_research.agent_research.dric_repair_control import repair_disposition
from auto_research.agent_research.s1_logit_shap import coalition_attributions
from auto_research.agent_research.tether_abstract_policy import State, monitored_transition
from auto_research.post_training.flex_failure_guidance import guided_logits
from auto_research.post_training.in_context_shapley import influence_scores
from auto_research.reproductions.approx_reverse_index import retrieve
from auto_research.reproductions.bad_backtracking import stationary_scores
from auto_research.reproductions.rlef_retrieval import dr_dcg

ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = json.loads(
    (ROOT / "docs/research-audits/nov16-dec18-review-closure/preflight.json").read_text()
)["components"]


@pytest.mark.parametrize("key", tuple(COMPONENTS))
@pytest.mark.parametrize("seed", (42, 43, 44))
def test_diagnostic_controls(key, seed):
    module = importlib.import_module(
        "auto_research." + COMPONENTS[key]["module"][:-3].replace("/", ".")
    )
    result = module.diagnostic(seed, device="cpu")
    assert result["seed"] == seed and result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"] and all(value is True for value in result["checks"].values())
    assert all(np.isfinite(value) for value in result["metrics"].values())
    with pytest.raises(ValueError, match="CPU-only"):
        module.diagnostic(seed, device="cuda")


def test_reverse_flex_mask_keeps_clean_context():
    assert np.isneginf(guided_logits([0.0, -20.0], [1.0, 100.0], 0.8, 0.01, reverse=True)[1])


def test_bad_stationary_small_return_probability_and_parent_mass():
    parent, children = stationary_scores([0.9, 0.1], [0.9, 1e-200])
    assert np.isclose(parent + sum(children), 1.0)
    assert children[1] > 0.99 and parent > 0.0
    with pytest.raises(ValueError):
        stationary_scores([0.9, 0.1], [0.9, 0.0])


def test_ari_candidate_dedup_uses_max_product_and_filters_ended():
    result = retrieve(
        [[1.0, 0.0], [0.0, 1.0]],
        [[1.0, 0.0], [0.0, 1.0]],
        (((1, 0.5), (2, 0.9)), ((1, 0.8), (3, 0.7))),
        threshold=0.5,
        top_m=3,
        ended=(2,),
    )
    assert result == ((1, 0.8), (3, 0.7))


def test_in_context_isolated_record_has_undefined_active_score():
    score = influence_scores([[1], [0], [0]], [-1.0, -1.0, -1.0], [[0.0], [-2.0], [-3.0]])
    assert np.isnan(score["exemplifying"][2])
    assert score["ook"][2] == 1.0


def test_rlef_cannot_hide_target_outside_frozen_index():
    with pytest.raises(ValueError):
        dr_dcg([0, 1], [2], [1.0])


def test_s1_deficient_coalitions_do_not_identify_attributions():
    with pytest.raises(ValueError):
        coalition_attributions([[0, 0, 0], [1, 0, 0], [1, 1, 1]], [0.1, 0.3, 0.8])


def test_dric_assessment_version_cannot_be_compared_as_repair():
    assert (
        repair_disposition(
            frozenset({"a"}),
            frozenset(),
            adopted_version="1",
            candidate_version="2",
            structural_valid=True,
            complete=True,
            reevaluated_failures=frozenset({"a"}),
        )
        == "rebaseline"
    )


def test_tether_denied_copy_is_abstract_state_identity():
    initial = State((0,), (("source", (2,)),))
    assert monitored_transition(initial, action="copy", resource="dest", allowed=False) is initial
