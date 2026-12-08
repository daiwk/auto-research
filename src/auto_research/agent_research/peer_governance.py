"""Offline defensive jury-tally component for 2612.07908v1 §2 and Appendix A.3."""

from __future__ import annotations

import math
import random
from collections.abc import Sequence
from dataclasses import dataclass

REQUIRES_GPU_VALIDATION = False
PROPOSAL_TTL_SECONDS = 600

_QUORUM = {
    "retraction": (5, 3),
    "sanction": (5, 3),
    "pardon": (5, 3),
    "policy_change": (7, 5),
}


@dataclass(frozen=True)
class Vote:
    juror: str
    approve: bool
    time_seconds: float


def ballot_outcome(
    kind: str,
    jury: Sequence[str],
    votes: Sequence[Vote],
    *,
    proposer: str,
    subject: str | None = None,
    elapsed_seconds: float,
) -> str:
    """Report the outcome of an already-assigned fixed defensive jury.

    Times are relative to proposal creation. The jury and votes must have
    been admitted externally; this function validates their narrow tally
    contract. It returns no action and stores or changes no permissions.
    """
    if kind not in _QUORUM:
        raise ValueError("unknown proposal kind")
    jury_size, required_yes = _QUORUM[kind]
    members = set(jury)
    if (len(jury) != jury_size or len(members) != jury_size
            or any(not isinstance(juror, str) or not juror for juror in jury)):
        raise ValueError("jury requires distinct nonempty member IDs and the prescribed size")
    if not proposer or proposer in members or subject in members:
        raise ValueError("the proposer and the proposal subject cannot serve on its jury")
    if not math.isfinite(elapsed_seconds) or elapsed_seconds < 0:
        raise ValueError("elapsed seconds must be finite and nonnegative")

    participants = set()
    yes = 0
    for vote in votes:
        if vote.juror not in members or vote.juror in participants or type(vote.approve) is not bool:
            raise ValueError("a juror may cast one Boolean vote")
        if (not 0 <= vote.time_seconds < PROPOSAL_TTL_SECONDS
                or vote.time_seconds > elapsed_seconds):
            raise ValueError("vote is outside the open window or later than the observation")
        participants.add(vote.juror)
        yes += vote.approve

    if yes >= required_yes:
        return "approved"
    if yes + jury_size - len(participants) < required_yes:
        return "threshold_unreachable"
    return "expired" if elapsed_seconds >= PROPOSAL_TTL_SECONDS else "pending"


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    """Exercise published thresholds with synthetic votes and neutral identities."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    jury = random.Random(seed).sample(list("ABCDEFG"), k=7)
    votes = [Vote(juror, True, 10.0 + index) for index, juror in enumerate(jury)]
    ordinary = ballot_outcome("retraction", jury[:5], votes[:3], proposer="X", elapsed_seconds=20)
    pending = ballot_outcome("policy_change", jury, votes[:4], proposer="X", elapsed_seconds=599)
    expired = ballot_outcome("policy_change", jury, votes[:4], proposer="X", elapsed_seconds=600)
    policy = ballot_outcome("policy_change", jury, votes[:5], proposer="X", elapsed_seconds=600)
    checks = {
        "retraction_requires_three_yes": ordinary == "approved",
        "four_yes_is_insufficient_for_policy_change": pending == "pending",
        "unresolved_ballot_expires_at_600_seconds": expired == "expired",
        "five_timely_yes_votes_survive_expiry": policy == "approved",
    }
    return {
        "seed": seed, "device": device, "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
        "status": "passed" if all(checks.values()) else "failed", "checks": checks,
        "metrics": {"checks_passed": sum(checks.values()), "proposals_checked": len(checks)},
    }
