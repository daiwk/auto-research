"""Analytic controls for the December 18 CPU components."""

from fractions import Fraction

import numpy as np
import pytest

from auto_research.agent_research import artrl_online as artrl, creative_trace as trace, proofevolve_closure as proof
from auto_research.multimodal_models import deformer_losses as deformer
from auto_research.reproductions import aira_retail_ads as aira, apple_music_gated as music, cave_value as cave
from auto_research.reproductions import toposid, yuanbao_utility as yuanbao


@pytest.mark.parametrize("module", (trace, aira, artrl, proof, deformer, music, cave, toposid, yuanbao))
def test_component_diagnostic(module):
    result = module.diagnostic(42, device="cpu")
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"]
    assert all(value is True for value in result["checks"].values())
    assert all(np.isfinite(value) for value in result["metrics"].values())
    with pytest.raises(ValueError, match="CPU-only"):
        module.diagnostic(42, device="cuda")


def test_creative_trace_set_path_and_explicit_abstention():
    score = trace.exact_match
    R = trace.RecordedAnswer
    assert score(R("Q_mention", ["c", "a"], ["a", "c"])) == (True, True)
    assert score(R("Q_mention", ["a"], ["a", "c"])) == (False, True)
    assert score(R("Q_grounds", [], trace.ABSTAIN)) == (False, True)
    assert score(R("Q_grounds", trace.ABSTAIN, trace.ABSTAIN)) == (True, True)
    assert score(R("T-anc", ["b", "a"], ["a", "b"])) == (False, True)
    assert score(R("T-anc", "a,b", ["a", "b"])) == (False, False)
    assert score(R("Q_credit", None, "speaker")) == (False, False)


def test_creative_trace_structured_exact_match_and_core_contract():
    gold = trace.Consensus(frozenset({"speaker-a"}), frozenset(), frozenset({"speaker-b"}), "turn")
    wrong = trace.Consensus(gold.proposed, gold.challenged, gold.adopted, "implicit")
    assert trace.exact_match(trace.RecordedAnswer("T-consensus", gold, gold)) == (True, True)
    assert trace.exact_match(trace.RecordedAnswer("T-consensus", wrong, gold)) == (False, True)
    with pytest.raises(ValueError, match="twelve core"):
        trace.core_summary([trace.RecordedAnswer("Q_credit", "speaker", "speaker")])
    with pytest.raises(ValueError, match="annotated"):
        trace.exact_match(trace.RecordedAnswer("Q_mention", [], 1))
    assert trace.headroom(.25, .5) == -.5
    with pytest.raises(ValueError):
        trace.headroom(.9, 1.)


def test_aira_prompt_ties_restore_incumbent_and_success_resets():
    start = aira.PromptState("old", .7)
    first = aira.observe_prompt(start, "tie", .7)
    second = aira.observe_prompt(first.state, "worse", .6)
    accepted = aira.observe_prompt(second.state, "better", .8)
    assert not first.accepted and first.state.incumbent == "old"
    assert accepted.state == aira.PromptState("better", .8)
    for n in range(3):
        accepted = aira.observe_prompt(accepted.state, f"bad-{n}", .8)
        assert accepted.state.incumbent == "better"
        assert accepted.structural_rewrite is (n == 2)
    assert accepted.state.consecutive_misses == 0
    with pytest.raises(ValueError):
        aira.observe_prompt(start, "nan", float("nan"))


def test_aira_disclosed_public_families_with_known_numbers():
    result = aira.public_title_scores([.9, .6], [.1, .8])
    assert set(result) == {"pctr", "additive", "multiplicative"}
    np.testing.assert_allclose(result["additive"], [1., 1.4])
    np.testing.assert_allclose(result["multiplicative"], [.09, .48])
    with pytest.raises(ValueError):
        aira.public_title_scores([.5], [1.2])


@pytest.mark.parametrize("rewards,expected", [([1, 1], "harder"), ([0, 0], "easier"), ([0, 1], None)])
def test_artrl_direction(rewards, expected):
    assert artrl.rewrite_direction(rewards) == expected
    with pytest.raises(ValueError):
        artrl.rewrite_direction([0, 2])


def test_artrl_current_version_newest_mixed_and_single_inflight():
    G = artrl.GroupObservation
    observations = [G(0, 10, (1, 1)), G(1, 7, (0, 0)), G(1, 8, (1, 0))]
    assert artrl.select_refresh(observations, current_revision=1, rewrite_in_flight=False) is None
    observations.append(G(1, 9, (1, 1)))
    assert artrl.select_refresh(observations, current_revision=1, rewrite_in_flight=False) == artrl.RefreshSignal(1, 9, "harder")
    assert artrl.select_refresh(observations, current_revision=1, rewrite_in_flight=True) is None
    assert artrl.select_refresh(observations, current_revision=2, rewrite_in_flight=False) is None
    assert artrl.mixed_group_probability(1e-14, 8) == pytest.approx(8e-14, rel=1e-12, abs=0)
    assert artrl.mixed_group_probability(.5, 1) == 0


def test_proofevolve_counterfactual_may_switch_best_or_edge():
    graph = {
        "r": (("x", "y", "z"), ("w",)),
        "x": ((),), "y": ((),), "z": (), "w": (),
    }
    assert proof.verified_closure(graph, "r") == Fraction(2, 3)
    assert proof.frontier_gains(graph, "r") == {"z": Fraction(1, 3), "w": Fraction(1, 3)}
    assert proof.verified_closure(graph | {"z": ((),)}, "r") == 1
    assert proof.verified_closure(graph, "r") != 1


def test_proofevolve_shared_subgoals_and_invalid_graph():
    graph = {"r": (("a", "b"),), "a": (("p", "o"),), "b": (("p",),), "p": ((),), "o": ()}
    assert proof.verified_closure(graph, "r") == Fraction(3, 4)
    assert proof.frontier_gains(graph, "r") == {"o": Fraction(1, 4)}
    for invalid in ({"r": (("r",),)}, {"r": (("missing",),)}, {"r": (("a", "a"),), "a": ()}):
        with pytest.raises(ValueError):
            proof.verified_closure(invalid, "r")


def test_deformer_absent_mean_and_present_only():
    mel = np.array([[[10., 10.]], [[2., 2.]], [[6., 6.]]])
    assert deformer.absent_mel_leakage(mel, [[4., 4.]], [True, False, False], alpha=.5) == pytest.approx(.5)
    assert deformer.absent_mel_leakage(mel, [[0., 0.]], [True, True, True], alpha=2.) == 0
    with pytest.raises(ValueError, match="mixture energy"):
        deformer.absent_mel_leakage(mel, [[0., 0.]], [True, False, False], alpha=1.)
    np.testing.assert_array_equal(deformer.remix_waveforms([[1, 2], [7, 7], [3, 4]], [True, False, True]), [4, 6])


def test_deformer_each_present_decoder_gets_same_latent_sum():
    def mutate(z):
        z[:] = 0
        return z

    def absent(_):
        pytest.fail("absent decoder must not run")

    np.testing.assert_array_equal(
        deformer.latent_additive_waveform([[2, 3], [99, 99], [4, 5]], [True, False, True], [mutate, absent, lambda z: z]),
        [3, 4],
    )


def test_apple_music_gate_boundaries_and_history_terms():
    p = music.GateParameters(.2, .8, .5, .1, .2, 3., .75)
    result = music.score([1]*4, [.19, .2, .79, .8], [.5, .49, .5, .1], [1, 0, -.2, .5], [4, 0, 2, 100], parameters=p)
    np.testing.assert_allclose(result["gate"], [0., .1, .395, 1.])
    assert result["score"][0] == 1
    assert result["discovery"][1] == result["discovery"][2] == 0
    assert result["history"][1] == pytest.approx(.75/(1+np.exp(.75)))
    assert result["history"][-1] == pytest.approx(.75)


def test_apple_music_cold_start_and_scale_stable_cosine():
    np.testing.assert_array_equal(music.history_embedding([[2, 0], [0, 2]]), [1, 1])
    np.testing.assert_array_equal(music.history_embedding([], cohort_embedding=[0, 1]), [0, 1])
    with pytest.raises(ValueError, match="cohort"):
        music.history_embedding([])
    np.testing.assert_allclose(music.cosine_taste([1e300, 0], [[1e300, 0], [-1e300, 0]]), [1., -1.])
    p = music.GateParameters(0., .5, .5, 0., 0., 1e300, 0.)
    assert music.score([1], [.9], [.8], [1], [0], parameters=p)["score"][0] == 1


def test_cave_concavity_and_item_conditioned_mix():
    y = cave.normalize_labels([0., 1., 9.], [9., 9., 9.])
    np.testing.assert_allclose(y, [0., np.log(2)/np.log(10), 1.])
    mixed = cave.item_conditioned_mixture([[[1., 2.], [3., 4.]]], [[0., np.log(3.)]])
    np.testing.assert_allclose(mixed, [[2.5, 3.5]])
    with pytest.raises(ValueError):
        cave.normalize_labels([10.], [9.])


def test_cave_serving_value_changes_single_mode():
    initial = cave.scoring_modes([.3, .9], [10., 1.], [.2, .8])
    changed = cave.scoring_modes([.3, .9], [1., 10.], [.2, .8])
    np.testing.assert_allclose(initial["cave_m"], [3., .9])
    np.testing.assert_allclose(changed["cave_m"], [.3, 9.])
    np.testing.assert_equal(initial["cave_v"], changed["cave_v"])


def test_toposid_pure_order_walks_keep_multiplicity():
    g = {"a": {"u", "v"}, "b": {"u", "w"}, "c": {"u", "v", "w"},
         "u": {"a", "b", "c"}, "v": {"a", "c"}, "w": {"b", "c"}}
    a, b = list(g["a"]), list(g["b"])
    brute = []
    for k in range(1, 5):
        if k == 1:
            a_pure, b_pure = a, b
        else:
            def residual(first, second):
                remaining = first.copy()
                for node in second:
                    if node in remaining:
                        remaining.remove(node)
                return remaining
            a_pure = [v for node in residual(a, b) for v in g[node]]
            b_pure = [v for node in residual(b, a) for v in g[node]]
            a = [v for node in a for v in g[node]]
            b = [v for node in b for v in g[node]]
        numerator = sum(x == y for x in a_pure for y in b_pure)
        brute.append(numerator / (len(a_pure)*len(b_pure)) if a_pure and b_pure else 0.)
    np.testing.assert_allclose(toposid.pure_order_similarities(g, "a", "b", 4), brute)
    assert brute[0] == .25 and brute[1] == .25


def test_toposid_zero_walks_margin_and_nonzero_code_vectors():
    assert toposid.pure_order_similarities({"a": (), "b": ()}, "a", "b", 3) == (0., 0., 0.)
    with pytest.raises(ValueError):
        toposid.pure_order_similarities({"a": {"b"}, "b": ()}, "a", "b", 1)
    assert toposid.sid_cosine([[1, 0], [0, 1]], [[1, 0], [0, -1]]) == pytest.approx(0)
    assert toposid.alignment_loss([.2, .5], [.25, .9], epsilon=.1) == pytest.approx(.045)
    with pytest.raises(ValueError, match="nonzero"):
        toposid.sid_cosine([[0., 0.]], [[1., 0.]])


def _rubric():
    return yuanbao.Rubric(
        (.6, .4), (2, 1), frozenset({0}), (True, False, False), (True, False, False),
        .25, .5, 10., .5, .5, .2, .05,
    )


def test_yuanbao_document_partial_essential_freshness_and_quality():
    r = _rubric()
    D = yuanbao.DocumentEvidence
    score = yuanbao.document_utility(r, D("d", (True, False, True), (False,)*3, .1, 10., True))
    assert score.coverage == pytest.approx(.7)
    assert score.authority_bonus == .1
    assert score.utility == pytest.approx(.7*.75+.1)
    assert yuanbao.document_utility(r, D("bad", (True, True, True), (False,)*3, .9, 0., False)).utility == 0.
    missing = yuanbao.document_utility(r, D("m", (False, False, True), (False,)*3, .9, 0., True))
    assert missing.capped_coverage == missing.utility == .25
    assert missing.authority_bonus == 0.


def test_yuanbao_set_requirements_union_and_counts():
    r = _rubric()
    D = yuanbao.DocumentEvidence
    price = D("price", (True, False, False), (False,)*3, .2, 10., True)
    extra = D("extra", (False, True, True), (False,)*3, 0., 30., True)
    no_tier = D("old", (True, False, False), (False, True, False), 0., 11., True)
    bad = D("bad", (False, True, True), (False, True, False), .1, 0., False)
    # A stale unqualified document adds no qualified coverage.
    missing = yuanbao.set_utility(r, [no_tier])
    assert missing.utility == 0.
    joint = yuanbao.set_utility(r, [price, extra, no_tier, bad])
    assert joint.coverage == pytest.approx(1.)
    assert joint.conflicts == pytest.approx(.4)
    assert joint.redundancy == pytest.approx(.15)
    assert joint.utility == pytest.approx(.45)
    with pytest.raises(ValueError, match="unique"):
        yuanbao.set_utility(r, [price, price])
