"""Validate explicitly scoped human review watermarks, never advance them automatically."""

from __future__ import annotations

import datetime as dt
import calendar
from hashlib import sha256
import json
from pathlib import Path


POLICY = "review-with-coverage-and-archived-exceptions-v2"
STATUSES = {"out_of_scope", "historical", "after_window", "known", "reviewed", "explicit_exception"}
EXCEPTION_TYPES = {"date_or_identity_unresolved", "document_unavailable", "pagination_unproven"}


def partition_archived_official_reviews(queue: list[dict], archive: dict) -> tuple[list[dict], list[dict]]:
    """Keep unchanged archived titles out of the active queue; new evidence reopens them.

    This never filters identified arXiv candidates or certifies source exhaustiveness.
    A new source, changed title, or newly available date is evidence for reopening.
    """
    entries = {(e["organization"], e["url"]): e for e in archive.get("entries", [])
               if e.get("status") == "archived" and e.get("blocking") is False}
    active, archived = [], []
    for item in queue:
        matches = [entries.get((s.get("organization"), s["url"])) for s in item.get("sources", [])]
        unchanged = bool(matches) and all(
            e is not None and e["title"].strip().casefold() == item["title"].strip().casefold()
            and item.get("source_published") == e.get("observed_source_published") for e in matches
        )
        (archived if unchanged else active).append(item)
    return active, archived



def validated_protected_selections(docs: Path, state: dict, register: dict) -> dict[str, dict]:
    """Admit primary-source selection baselines without promoting method evidence."""
    papers = [p for p in register["papers"] if p.get("status") == "protected_selection_screened"]
    if not papers:
        return {}
    reference = state["protected_primary_selection"]

    def pinned(name: str) -> dict:
        path = (docs / reference[name]).resolve()
        if not path.is_relative_to(docs.resolve()):
            raise ValueError("protected selection provenance escapes docs")
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != reference[name + "_sha256"]:
            raise ValueError("protected selection provenance changed")
        artifact = json.loads(raw)
        if artifact["window"] != state["window"]:
            raise ValueError("protected selection belongs to another window")
        return artifact

    reviewed = pinned("reviews")["reviews"]
    captured = pinned("sources")["records"]
    reviews = {r["id"]: r for r in reviewed}
    receipts = {r["id"]: r for r in captured}
    if len(reviews) != len(reviewed) or len(receipts) != len(captured):
        raise ValueError("duplicate protected source identity")
    expected = {r["id"] for r in reviews.values() if r.get("resolution") == "primary_source_selection_not_prioritized"}
    if expected != {p["id"] for p in papers} or len(expected) != len(papers):
        raise ValueError("protected selection/register mismatch")
    result = {}
    for paper in papers:
        identity = paper["id"]
        review = reviews[identity]
        source = receipts[identity]
        fingerprint = review.get("source_sha256", "")
        if (
            paper.get("reviews") != [review]
            or paper.get("review_scope") != "protected_primary_source_selection"
            or paper.get("selection_review_done") is not True
            or paper.get("method_review_completed") is not False
            or paper.get("originality_not_rejected") is not True
            or paper.get("implementation_status") != "not_changed_by_review"
            or paper.get("automatic_implementation_queue") is not False
            or review.get("decision") != "reviewed_deferred"
            or review.get("primary_source_selection_completed") is not True
            or review.get("review_done") is not True
            or review.get("method_review_completed") is not False
            or review.get("fulltext_review_completed") is not False
            or review.get("automatic_retry") is not False
            or review.get("automatic_implementation_queue") is not False
            or review.get("cost_assessment")
            or any(paper.get(k) != review.get(k) for k in ("id", "revision", "metadata_sha256", "title", "published"))
            or len(fingerprint) != 64 or any(c not in "0123456789abcdef" for c in fingerprint)
            or fingerprint != source.get("sha256")
            or review.get("source_url") != source.get("url")
            or source.get("fixed_id") != f"{identity}v{paper['revision']}"
            or not source.get("section_count") or source["section_count"] != len(source.get("section_index", []))
            or not review.get("locations") or not review.get("reason")
        ):
            raise ValueError("invalid protected primary-source selection: " + identity)
        result[identity] = {
            "arxiv_id": identity, "revision": review["revision"], "metadata_sha256": review["metadata_sha256"],
            "repository_status": "selection-reviewed", "selection_only": True, "catalogued": False,
            "selection_review_done": True, "method_review_completed": False, "fulltext_review_completed": False,
            "originality_not_rejected": True, "primary_source_selection_completed": True,
            "implementation_status": "not_implemented_by_selection", "automatic_implementation_queue": False,
            "review_scope": "protected-primary-source-selection", "selection_artifact": reference["reviews"],
        }
    return result


def audit_review_watermark(root: Path) -> list[str]:
    path = root / "docs/paper-discovery-watermark.json"
    if not path.exists():
        return []
    errors: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(f"review watermark: {message}")

    def read(reference: str) -> dict:
        target = (root / "docs" / reference).resolve()
        if not target.is_relative_to((root / "docs").resolve()):
            raise ValueError("artifact must remain inside docs")
        return json.loads(target.read_text(encoding="utf-8"))

    def exception(row: dict, label: str) -> None:
        require(row.get("exception_type") in EXCEPTION_TYPES, f"{label}: unknown exception type")
        require(bool(row.get("reason")) and bool(row.get("attempts")), f"{label}: missing reason/attempts")
        require(bool(row.get("url")), f"{label}: missing source URL")
        require(row.get("counts_as_accepted") is False, f"{label}: exception is not an accepted paper")
        require(bool(row.get("reopen_when")), f"{label}: missing reopening condition")
        require(row.get("scope_triage_completed") is True, f"{label}: unread records cannot be ignored")

    def dates(row: dict, *, upper: bool = False) -> list[dt.date]:
        # Structured evidence retains the primary-source URL and exact location.
        result = []
        for item in row.get("date_evidence", []):
            value = item["date"] if isinstance(item, dict) else item
            if isinstance(item, dict) and item.get("precision") == "month" and len(value) == 7:
                year, month = map(int, value.split("-"))
                result.append(dt.date(year, month, calendar.monthrange(year, month)[1] if upper else 1))
            else:
                result.append(dt.date.fromisoformat(value))
        return result

    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        require(state.get("schema_version") == 2 and state.get("policy") == POLICY, "unknown policy")
        require("source_exhaustiveness_watermark" not in state, "retired strict watermark must not return")
        require(state.get("user_authorized_exceptions") is True, "exceptions lack user authorization")
        require(bool(state.get("authorization_record")), "missing authorization record")
        start = dt.date.fromisoformat(state["window"]["start"])
        end = dt.date.fromisoformat(state["window"]["end"])
        watermark = dt.date.fromisoformat(state["review_watermark"])
        require(start <= end == watermark, "inconsistent window/watermarks")
        require(state.get("all_sources_exhaustive") is False, "bounded review cannot claim all-source exhaustiveness")
        require(state.get("implementation_complete") is False, "review closure is not implementation closure")
        register = read(state["candidate_register"])
        papers = register["papers"]
        reviewed_ids = {p["id"] for p in papers}
        require(register.get("candidate_review_complete") is True, "candidate pool has not closed")
        require(not any(p.get("status") == "pending" for p in papers), "candidate pool contains unread papers")
        require(len(reviewed_ids) == len(papers), "duplicate candidate IDs")
        for paper in papers:
            if paper.get("status") == "accepted":
                require(any(r.get("decision") == "accepted" and r.get("fulltext_review_completed")
                            for r in paper.get("reviews", [])), f"{paper['id']}: acceptance lacks full text")
        selected_p2 = [paper for paper in papers if paper.get("status") == "not_selected_p2"]
        if selected_p2:
            semantics = "selection-screening-with-protected-primary-review"
            require(state.get("review_semantics") == register.get("review_semantics") == semantics,
                    "P2 selection must declare its distinct review semantics")
            require(state.get("selection_review_complete") is register.get("selection_review_complete") is True
                    and state.get("method_review_complete") is register.get("method_review_complete") is False,
                    "P2 selection is not complete method verification")
            selection_policy = read(state["selection_policy"])
            require(selection_policy.get("authorization", {}).get("answer") == "允许 P2 选题级结案"
                    and selection_policy["window"] == state["window"], "P2 selection lacks explicit window authorization")
            selection_ref = str(Path(state["candidate_register"]).parent / "p2-selection-screen.json")
            selection = read(selection_ref)
            selected_rows = {row["id"]: row for row in selection["records"]}
            require(len(selected_rows) == len(selection["records"])
                    and set(selected_rows) == {p["id"] for p in selected_p2}, "P2 selection/register mismatch")
            policy_path = root / "docs" / state["selection_policy"]
            require(selection["policy_sha256"] == sha256(policy_path.read_bytes()).hexdigest(),
                    "P2 selection uses a stale policy")
            require(not selection["protected_records"], "protected priority/production records remain unread")
            require(not set(selected_rows).intersection(selection_policy.get("always_protected_identities", {})),
                    "P2 selection cannot close a nonwaivable priority/production identity")
            for paper in selected_p2:
                row = selected_rows.get(paper["id"], {})
                require(paper.get("priority") == row.get("priority") == "P2"
                        and paper.get("selection_review_done") is row.get("selection_review_done") is True
                        and paper.get("method_review_completed") is row.get("method_review_completed") is False
                        and paper.get("fulltext_review_completed") is row.get("fulltext_review_completed") is False
                        and paper.get("originality_not_rejected") is row.get("originality_not_rejected") is True,
                        f"{paper['id']}: inflated or unreviewed P2 selection")
                require(paper.get("protected_priority_signal") is False
                        and paper.get("protected_production_signal") is False
                        and not row.get("high_cost") and not row.get("implementation")
                        and not paper.get("cost_assessment") and not paper.get("reviews")
                        and paper.get("implementation_status") not in {"implemented", "component_only"}
                        and paper.get("automatic_implementation_queue") is row.get("automatic_implementation_queue") is False,
                        f"{paper['id']}: selection cannot imply priority clearance, cost, acceptance or implementation")
                nonwaivable = {"source_priority_flag", "source_priority_query", "source_priority_organization",
                               "official_source_domain", "metadata_conflict", "frozen_industrial_route",
                               "policy_protected_identity"}
                require(not nonwaivable.intersection(row.get("positive_signal_matches", {})),
                        f"{paper['id']}: nonwaivable priority signal cannot become P2")
                require(paper.get("metadata_sha256") == row.get("metadata_sha256")
                        and paper.get("revision") == row.get("revision")
                        and bool(row.get("title_witness")) and bool(row.get("abstract_witness"))
                        and bool(paper.get("reason")), f"{paper['id']}: selection lacks pinned metadata evidence")
        validated_protected_selections(root / "docs", state, register)
        receipts = state.get("retrieval_receipts", [])
        expected = {(track, mode) for track in ("recommendation", "foundation-model", "post-training", "agent")
                    for mode in ("submission-window", "late-index")}
        scope = state["coverage_scope"]
        require(set(scope["tracks"]) == {t for t, _ in expected}
                and set(scope["recall_modes"]) == {m for _, m in expected}, "incomplete coverage scope")
        require(bool(scope.get("limitations")), "coverage limitations must be explicit")
        require({(r["track"], r["mode"]) for r in receipts} == expected and len(receipts) == 8,
                "both recall channels are required for all four tracks")
        for receipt in receipts:
            artifact = read(receipt["artifact"])
            require(artifact.get("requested_window", artifact.get("window")) == state["window"],
                    f"{receipt['artifact']}: receipt belongs to a different window")
            coverage = artifact.get("arxiv_transport", {})
            require(coverage.get("coverage_complete") is True and coverage.get("transport_complete") is True
                    and coverage.get("capped_queries") == 0 and coverage.get("failed_queries") == 0,
                    f"{receipt['artifact']}: retrieval is failed or capped")
            require(all(c["arxiv_id"] in reviewed_ids for c in artifact.get("candidates", [])),
                    f"{receipt['artifact']}: retrieved IDs are not reviewed")
        sources = state.get("source_reviews", [])
        archived_keys = set()
        # An identified paper can have a genuinely unavailable new document too.
        # Keep that exception tied to its reviewed identity and real retrieval
        # attempts, rather than silently omitting it from the candidate pool.
        paper_map = {paper["id"]: paper for paper in papers}
        for row in register.get("source_exceptions", []):
            label = f"candidate source / {row.get('id')}"
            exception(row, label)
            paper = paper_map.get(row.get("id"), {})
            require(bool(paper) and paper.get("status") == "archived_source_exception",
                    f"{label}: exception lacks a non-accepted reviewed candidate")
            require(row.get("organization") == "arXiv" and row.get("exception_type") == "document_unavailable",
                    f"{label}: candidate exception must describe an unavailable primary document")
            attempts = row.get("attempts", [])
            require(bool(attempts) and all(isinstance(attempt, dict) and attempt.get("url")
                                          and attempt.get("result") == "unavailable"
                                          and attempt.get("error") for attempt in attempts),
                    f"{label}: candidate exception lacks failed primary-source attempts")
            require(any(review.get("resolution") == "source_exception_archived"
                        and review.get("review_done") is True
                        and review.get("fulltext_review_completed") is False
                        for review in paper.get("reviews", [])),
                    f"{label}: source exception cannot substitute for an unread or accepted review")
            archived_keys.add((row.get("organization"), row.get("url"), row.get("exception_type")))
        require({s["organization"] for s in sources} >= {"Google", "Meta"}, "Google/Meta reviews are required")
        for source in sources:
            artifact = read(source["artifact"])
            require(artifact.get("window") == state["window"],
                    f"{source['organization']}: source review belongs to a different window")
            rows = artifact["records"]
            declared = [s for s in scope["official_sources"] if s["organization"] == source["organization"]]
            require(len(declared) == 1 and declared[0]["records"] == len(rows)
                    and declared[0]["pages"] == len(artifact.get("pages", [])),
                    f"{source['organization']}: coverage scope count mismatch")
            require(len({r["url"] for r in rows}) == len(rows) == artifact["expected_records"],
                    f"{source['organization']}: source record count mismatch")
            for row in rows:
                label = f"{source['organization']} / {row['url']}"
                require(row.get("review_status") in STATUSES and bool(row.get("reason")), f"{label}: undecided record")
                require(row.get("scope_triage_completed") is True, f"{label}: missing scope triage")
                if row.get("review_status") == "explicit_exception":
                    exception(row, label)
                    archived_keys.add((source["organization"], row["url"], row["exception_type"]))
                elif row.get("review_status") == "reviewed":
                    ids = row.get("arxiv_ids") or [row.get("id")]
                    require(any(i in reviewed_ids for i in ids), f"{label}: missing reviewed candidate")
                    require(any(any(review.get("review_done") is True
                                    and review.get("fulltext_review_completed") is True
                                    for review in paper_map.get(identity, {}).get("reviews", []))
                                for identity in ids), f"{label}: priority source lacks original-method/cost review")
                elif row.get("review_status") == "historical":
                    evidence_dates = dates(row, upper=True)
                    ids = row.get("arxiv_ids", [])
                    dated_before = any(d < start for d in evidence_dates)
                    month_before = any(i[:4].isdigit() and i[:4] < start.strftime("%y%m") for i in ids)
                    require(dated_before or month_before, f"{label}: historical status lacks pre-window evidence")
                elif row.get("review_status") == "after_window":
                    evidence_dates = dates(row)
                    require(bool(evidence_dates) and all(d > end for d in evidence_dates),
                            f"{label}: after-window status lacks post-window evidence")
            for row in artifact.get("directory_exceptions", []):
                exception(row, source['organization'])
                archived_keys.add((source["organization"], row["url"], row["exception_type"]))
        archive = read(state["exception_archive"])
        require(archive.get("blocking") is False and archive.get("retry_policy") == "on-new-evidence-only",
                "archived exceptions must not block or retry indefinitely")
        entries = archive["entries"]
        keys = {(e["organization"], e["url"], e["exception_type"]) for e in entries}
        require(keys == archived_keys and len(keys) == len(entries) == archive["record_count"],
                "exception archive is missing, duplicated or inconsistent")
        for entry in entries:
            exception(entry, entry["url"])
            require(entry.get("status") == "archived" and entry.get("blocking") is False,
                    "exception is not non-blocking archived")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"review watermark: invalid artifact: {exc}")
    return errors
