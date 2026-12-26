"""Controls for the annotated-pair metric, independent of model extraction."""

import pytest

from auto_research.foundation_models.inferential_distance import (
    Atom,
    diagnostic,
    inferential_distance,
    recall_by_distance,
)


def test_table_one_three_atoms_not_four_positions():
    # Abbreviated Table 1, with source "United States more than one year"
    # and target "the country longer than 12 months". "12 months" stays atomic.
    atoms = [Atom((0, 2), (0, 2)), Atom((2, 4), (2, 4), "paraphrase"), Atom((4, 6), (4, 6))]
    score = inferential_distance(6, 6, [1, 2, 4, 5], reversed(atoms), entailed=True)
    assert score.distance == 3
    assert sum(score.type_counts.values()) == score.type_counts["paraphrase"] == 1


def test_repeated_word_occurrences_and_shared_source():
    atoms = [Atom((0, 1), (i, i + 1)) for i in range(3)]
    assert inferential_distance(1, 3, [0, 2], atoms, entailed=True).distance == 2
    assert inferential_distance(1, 100, [0, 2], atoms, entailed=True).distance == 2


def test_undefined_distance_cannot_dilute_zero_bin():
    na = inferential_distance(1, 1, [], [], entailed=False)
    zero = inferential_distance(1, 1, [], [], entailed=True)
    assert recall_by_distance([(na, False)]) == {}
    assert recall_by_distance([(na, False), (zero, True)]) == {0: 1.0}
    with pytest.raises(ValueError, match="prediction"):
        recall_by_distance([(zero, "false")])


@pytest.mark.parametrize(
    "novel, atoms, reason",
    [
        ([1], [], "uncovered"),
        ([0], [Atom((0, 1), (0, 1)), Atom((0, 2), (0, 2))], "overlapping"),
        ([0, 0], [], "unique"),
        ([True], [], "novel positions"),
        ([2], [], "novel positions"),
        ([0], [Atom((0, 3), (0, 1))], "span"),
        ([0], [Atom((0, 1), (0, 0))], "span"),
        ([0], [Atom((0, 1), (0, 1), "unsupported")], "inference type"),
    ],
)
def test_invalid_annotations_fail_closed(novel, atoms, reason):
    with pytest.raises(ValueError, match=reason):
        inferential_distance(2, 2, novel, atoms, entailed=True)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic(seed):
    output = diagnostic(seed)
    assert output["diagnostic_only"] and all(output["checks"].values())
    assert output["metrics"]["multiword_distance"] == 2
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(seed, device="cuda")
