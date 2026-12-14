import math

import numpy as np
import pytest

from auto_research.reproductions.cema_contrastive import Entity, alignment_loss, diagnostic, sample_negatives


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_three_seed_diagnostics(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_scarce_hard_pool_backfills_without_using_linked_pois():
    positive = Entity("p", "target", "note", "city", "food")
    pool = [Entity(str(i), f"free-{i}", "note", "other", "other") for i in range(3)]
    hard = Entity("h", "free-h", "note", "city", "food")
    pool += [hard, positive, Entity("l", "linked", "note", "city", "food"),
             Entity("a", "anchor", "note", "city", "food"),
             Entity("other", "free-wrong", "poi", "city", "food")]
    actual = sample_negatives("anchor", positive, {"linked"}, pool, rng=np.random.default_rng(42))
    assert actual[0] == hard
    assert set(actual[1:]) == set(pool[:3])


def test_all_random_backfill_and_small_pools():
    positive = Entity("p", "target", "note", "city", "food")
    pool = [Entity(str(i), f"free-{i}", "note", "other", "other") for i in range(4)]
    rng = np.random.default_rng(42)
    assert set(sample_negatives("anchor", positive, (), pool, rng=rng)) == set(pool)
    with pytest.raises(ValueError, match="four"):
        sample_negatives("anchor", positive, (), pool[:3], rng=rng)


def test_behavior_weights_are_divided_by_group_count():
    embeddings = [[[1, 0]] * 5] * 3
    actual = alignment_loss([[1, 0]] * 3, embeddings, ["note_click", "product_click", "poi_navigation"])
    assert actual == pytest.approx(2 * math.log(5) / 3)


def test_other_groups_cannot_supply_implicit_negatives():
    a = [[1, 0]]
    c = [[[1, 0], [0, 1], [0, 1], [0, 1], [0, 1]]]
    one = alignment_loss(a, c, ["note_click"])
    two = alignment_loss(a * 2, c * 2, ["note_click"] * 2)
    assert one == two == pytest.approx(math.log1p(4 * math.exp(-1 / .07)))


@pytest.mark.parametrize("event,candidate_count", [("unknown", 5), ("note_click", 4)])
def test_invalid_groups_are_rejected(event, candidate_count):
    with pytest.raises(ValueError):
        alignment_loss([[1, 0]], [[[1, 0]] * candidate_count], [event])
