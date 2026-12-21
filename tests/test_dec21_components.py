"""Analytic controls for the December 21 CPU mechanism intake."""

import importlib
import json
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = json.loads((ROOT / "docs/research-audits/dec21-latest/preflight.json").read_text())["components"]


@pytest.mark.parametrize("key", tuple(COMPONENTS))
@pytest.mark.parametrize("seed", (42, 43, 44))
def test_component_diagnostic(key, seed):
    module_path = COMPONENTS[key]["module"][:-3].replace("/", ".")
    result = importlib.import_module("auto_research." + module_path).diagnostic(seed, device="cpu")
    assert result["seed"] == seed
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"
    assert all(value is True for value in result["checks"].values())
    assert all(np.isfinite(value) for value in result["metrics"].values())
    with pytest.raises(ValueError, match="CPU-only"):
        importlib.import_module("auto_research." + module_path).diagnostic(seed, device="cuda")


def test_agre_rank_blocks_a_drifting_candidate():
    from auto_research.reproductions.agre_rank import expand_and_gate

    result = expand_and_gate(
        [1.0, 0.0], [[1.0, 0.0], [-1.0, 0.0], [0.8, 0.6], [0.0, 1.0]],
        [0.9, 0.1, 0.8, 0.2], [0.9, 0.2, 0.8, 0.3], threshold=.66,
    )
    assert np.isneginf(result["gated_scores"][1])


def test_apex_projection_removes_incorrect_reference_mass():
    from auto_research.post_training.apex_projection import accuracy_projection

    np.testing.assert_allclose(accuracy_projection([.6, .4], [1, 0]), [1, 0])


def test_rebasis_keeps_factorized_rank():
    from auto_research.foundation_models.rebasis_compression import rebasis_step

    basis, coefficients, readout, error = rebasis_step(
        np.eye(3, 2), [[1, 0], [0, 1]], .9, [0, 0, 1], [1, 1], 2
    )
    assert basis.shape == (3, 2) and coefficients.shape == (2, 2)
    assert readout.shape == (3, 2) and error >= 0


def test_vam_is_presence_absence_difference():
    from auto_research.agent_research.vam_memory_selection import value_scores

    scores = value_scores([[1, 0], [0, 1], [1, 1]], [1, 0, 1])
    np.testing.assert_allclose(scores, [1.0, -0.5])


def test_livelock_governor_stops_bounded_no_progress():
    from auto_research.agent_research.livelock_governor import GovernorConfig, governor_stop

    stopped, epochs = governor_stop(
        [("agent", "same"), ("agent", "same"), ("agent", "same")],
        GovernorConfig(100, 30, 80),
    )
    assert stopped and epochs == 3


def test_hazard_metric_neutralizes_position_shortcut():
    from auto_research.post_training.curse_corpus_audit import hazard_auc, pooled_auc

    scores = [.1, .8, .8, .1, .8, .8]
    labels = [False, False, True, False, False, True]
    corpora = ["a", "a", "a", "b", "b", "b"]
    positions = [1, 2, 2, 1, 2, 2]
    lengths = [2] * 6
    assert hazard_auc(scores, labels, corpora, positions, lengths) == pytest.approx(.5)
    assert pooled_auc(scores, labels) > .5
