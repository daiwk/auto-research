import math

import pytest

from auto_research.agent_research.peer_governance import Vote, ballot_outcome, diagnostic


def _tally(kind, jury, votes, elapsed_seconds=600):
    return ballot_outcome(kind, jury, votes, proposer="X", subject="Y", elapsed_seconds=elapsed_seconds)


@pytest.mark.parametrize("kind", ["retraction", "sanction", "pardon"])
def test_ordinary_ballot_three_of_five(kind):
    votes = [Vote(juror, True, 20) for juror in "ABC"]
    assert _tally(kind, "ABCDE", votes[:2], 21) == "pending"
    assert _tally(kind, "ABCDE", votes, 21) == "approved"


def test_policy_ballot_requires_five_of_seven():
    votes = [Vote(juror, True, 5) for juror in "ABCDE"]
    assert _tally("policy_change", "ABCDEFG", votes[:4], 10) == "pending"
    assert _tally("policy_change", "ABCDEFG", votes, 10) == "approved"


def test_threshold_is_unreachable_if_too_few_eligible_votes_remain():
    votes = [Vote(juror, False, 20) for juror in "ABC"]
    assert _tally("policy_change", "ABCDEFG", votes, 21) == "threshold_unreachable"


def test_deadline_preserves_an_approval_reached_before_expiry():
    last_in_window = math.nextafter(600.0, 0.0)
    votes = [Vote(juror, True, last_in_window) for juror in "ABC"]
    assert _tally("retraction", "ABCDE", votes[:2], last_in_window) == "pending"
    assert _tally("retraction", "ABCDE", votes[:2], 600.0) == "expired"
    assert _tally("retraction", "ABCDE", votes, 600.0) == "approved"


@pytest.mark.parametrize("vote", [
    Vote("F", True, 30), Vote("A", True, 600), Vote("A", True, -1),
    Vote("A", True, math.nan), Vote("A", 1, 30),
])
def test_rejects_invalid_voter_or_vote(vote):
    with pytest.raises(ValueError):
        _tally("sanction", "ABCDE", [vote])


def test_rejects_duplicate_and_future_votes():
    with pytest.raises(ValueError):
        _tally("retraction", "ABCDE", [Vote("A", True, 10), Vote("A", False, 30)])
    with pytest.raises(ValueError):
        _tally("retraction", "ABCDE", [Vote("A", True, 10)], 9)


@pytest.mark.parametrize("jury", ["ABCDEA", "AABCD", "ABCDX", "ABCDY"])
def test_conflicts_and_non_unique_members_are_rejected(jury):
    with pytest.raises(ValueError):
        _tally("retraction", jury, [])


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_three_local_seed_controls(seed):
    result = diagnostic(seed, device="cpu")
    assert result["status"] == "passed"
    assert result["diagnostic_only"] and not result["formal_comparison"]
    assert all(result["checks"].values())


def test_cpu_only():
    with pytest.raises(ValueError):
        diagnostic(42, device="cuda")
