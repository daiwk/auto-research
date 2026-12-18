"""Close the verified Nov16--Dec18 selection window and its fixed implementation scope."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from auto_research.discovery_watermark import audit_review_watermark
from build_nov09_review_inventory import ledger_row
from close_nov15_review import write
from prepare_dec18_review_closure import AUDIT, CACHE, MODES, ROOT, TRACKS, WINDOW, metadata_digest, read

REL = "research-audits/nov16-dec18-review-closure/"
PRIOR = "research-audits/nov15-review-closure/closed-watermark-proposal.json"
SEMANTICS = "selection-screening-with-protected-primary-review"
BATCH = "2026-12-18-selection-review-closeout"
DAY = WINDOW["end"]
RESOURCE = "one NVIDIA A100 or A30, or local Mac"
HIGH_COST = "not_reproduced_high_cost"
PRIVATE = "not_reproduced_private_data"
PRIMARY = "protected-primary-reviews.json"

# Determined from fixed bylines, not the names of compared model providers.
GOOGLE = set("""
2511.22843 2603.02029 2603.17102 2604.23321 2605.23238 2606.10173 2607.14228 2609.06649
2609.28504 2606.12731 2611.26914 2612.15729 2612.23208 2612.00409 2612.10057 2612.14343 2612.14168 2612.13786 2611.05193 2611.09822 2611.22299 2611.22673 2611.23648 2611.26216
2611.27899 2611.28221 2611.28368 2611.31015 2611.31760 2611.31836 2611.31983
2611.36355 2611.39374 2612.01133 2612.01686 2612.02238 2612.05675 2612.09747
2612.09954 2612.11578 2612.11660 2612.16576 2612.16981 2612.22663 2612.26424
2612.27320
""".split())
META = set("""
2512.24551 2606.32008 2609.40195 2610.06064 2610.16078 2611.04515 2611.16301
2611.21920 2611.23417 2611.23891 2611.23910 2611.24161 2611.25288 2611.26752
2611.28356 2611.29773 2611.34943 2611.36706 2611.37579 2612.03329 2612.04678
2612.10396 2612.15929 2612.15996 2612.16782 2612.17333 2612.17745 2612.19763
2612.21445 2612.22924 2612.25124 2612.27628 2612.27648 2612.29441
""".split())

# These have a disclosed controlled production comparison of the paper's
# intervention. Replay, survey, load-test, A/A and unrelated cited trials are
# intentionally kept outside this list.
ONLINE = set("""
2506.21931 2601.21285 2602.23530 2603.22916 2604.05314 2605.14434 2605.17863
2605.21556 2605.21752 2606.27058 2607.26500 2607.29241 2611.08804 2611.12180
2611.20448 2611.22503 2611.23910 2611.28645 2611.33314 2611.34341 2611.38498
2612.08491 2612.10396 2612.10949 2612.12810 2612.15929 2612.16321 2612.16518
2612.21369 2612.22527 2612.27420
""".split())


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def source_locations(source: dict, lead: dict) -> list[str]:
    """Retain actual source headings/pages rather than inventing section labels."""
    terms = re.compile(r"method|approach|algorithm|model|training|experiment|evaluat|result|deployment|limitation|setup|data|cost", re.I)
    locations = [f["location"] for f in lead.get("production_findings", [])[:4]]
    locations.extend(f["location"] for f in lead.get("cost_witnesses", [])[:4])
    sections = source["section_index"]
    locations.extend(s["location"] for s in sections if terms.search(s["location"]))
    if source["kind"] == "pdf":
        locations.extend(s["location"] for s in sections)
    return list(dict.fromkeys(locations + [sections[0]["location"]]))[:12]


def cost(url: str, basis: str, locations: list[str], kind: str) -> dict:
    return {"source_url": url, "basis": basis, "scale": basis,
            "source_locations": locations, "available_resource": RESOURCE,
            "cost_type": kind, "local_full_campaign_measured": False}


def selected_components() -> dict[str, dict]:
    selected = {}
    for directory in (AUDIT, AUDIT / "supplement"):
        task = read(directory / "task-scope.json")
        raw = read(directory / "raw-cpu.json")
        if not task["selected_scope_complete"] or set(raw["components"]) != {r["key"] for r in task["papers"]}:
            raise ValueError("selected implementation not actually completed")
        for paper in task["papers"]:
            if (paper["id"] in selected or not paper["component_implemented"]
                    or not all(all(s["checks"].values()) for s in raw["components"][paper["key"]]["per_seed"])):
                raise ValueError("invalid component completion: " + paper["id"])
            selected[paper["id"]] = paper | {
                "execution_artifact": (directory / "raw-cpu.json").relative_to(ROOT / "docs").as_posix(),
                "source_commit": raw["code_commit"]}
    return selected


def build_primary(frozen: dict) -> tuple[dict[str, dict], list[dict], list[dict]]:
    leads = {r["id"]: r for r in read(CACHE / "source-evidence-queue.json")}
    manual = {r["id"]: r for r in read(AUDIT / "manual-source-decisions.json")["records"]}
    selected = selected_components()
    protected = {r["id"]: r for r in frozen["records"] if r["routing"] == "protected"}
    if not set(selected) <= protected.keys() or not set(manual) <= protected.keys() or set(selected) & set(manual):
        raise ValueError("manual/implementation scope does not match frozen protected candidates")
    strong = {r["id"] for r in leads.values() if r["organization_matches"] or r["production_findings"]}
    if strong - selected.keys() - manual.keys():
        raise ValueError("unclassified possible byline/production source: " + str(sorted(strong - selected.keys() - manual.keys())))
    rows, receipts, exceptions = {}, [], []
    for identity, item in sorted(protected.items()):
        raw = item["metadata"]
        fixed = f"{identity}v{item['revision']}"
        source = read(CACHE / "extracted" / (fixed + ".json"))
        if source["fixed_id"] != fixed:
            raise ValueError("source revision differs: " + identity)
        base = {"id": identity, "title": raw["title"], "published": raw["published"],
                "updated": raw.get("updated"), "revision": item["revision"],
                "metadata_sha256": metadata_digest(raw), "track": (
                    "recommendation" if identity in ONLINE or "frozen_industrial_route" in item["positive_signal_matches"]
                    else "agent" if "agent" in item["tracks"] else item["tracks"][0]),
                "priority": "P0" if identity in GOOGLE | META else "P1",
                "verified_priority_organizations": (["Google"] if identity in GOOGLE else []) + (["Meta"] if identity in META else []),
                "positive_signal_matches": item["positive_signal_matches"],
                "metadata_conflicts_observed": item["conflicting_metadata_sha256"],
                "review_done": True, "automatic_retry": False, "automatic_implementation_queue": False,
                "full_article_read_claimed": False, "production_gate_passed": identity in ONLINE,
                "primary_source_selection_completed": True, "review_artifact": REL + PRIMARY}
        if source["status"] != "captured":
            if identity in selected or identity in manual or source["status"] != "unavailable":
                raise ValueError("missing source for actual decision: " + identity)
            url = "https://arxiv.org/abs/" + fixed
            attempts = [a for a in source["attempts"] if a["result"] == "unavailable"]
            entry = {"organization": "arXiv", "id": identity, "fixed_id": fixed, "url": url,
                     "title": raw["title"], "exception_type": "document_unavailable",
                     "reason": "固定版本 HTML、PDF 与 export PDF 尝试未取得可读原文；保留已有版本与本次选题范围记录。",
                     "attempts": attempts, "counts_as_accepted": False, "scope_triage_completed": True,
                     "reopen_when": "fixed revision becomes readable or new authoritative source evidence"}
            exceptions.append(entry)
            rows[identity] = base | {"source_url": url, "source_sha256": None,
                "locations": [], "decision": "reviewed_deferred", "resolution": "source_exception_archived",
                "reason": entry["reason"], "fulltext_review_completed": False, "method_review_completed": False,
                "primary_source_selection_completed": False, "source_exception": True, "status": "deferred"}
            continue
        path = ROOT / source["capture"]
        if not path.is_file() or digest(path) != source["sha256"]:
            raise ValueError("actual captured source changed: " + fixed)
        lead = leads[identity]
        locations = source_locations(source, lead)
        # Store exact revision, source integrity and actual source-section index.
        # The publication carries finite witnesses, not a copy of the manuscript.
        evidence = {"id": identity, "fixed_id": fixed, "url": source["url"], "sha256": source["sha256"],
                    "bytes": source["bytes"], "kind": source["kind"],
                    "retrieved_or_reused_at": source["retrieved_or_reused_at"],
                    "reused_existing_capture": source["reused_existing_capture"],
                    "section_count": source["section_count"],
                    "section_index": [{"location": s["location"], "words": s["words"],
                        "opening_sha256": sha256(s["opening"].encode()).hexdigest()} for s in source["section_index"]],
                    "front_matter_sha256": sha256(source["front_matter"].encode()).hexdigest(),
                    "organization_witness": lead["organization_matches"][:5],
                    "production_locations": [f["location"] for f in lead["production_findings"]],
                    "cost_locations": list(dict.fromkeys(f["location"] for f in lead["cost_witnesses"])),
                    "capture_attempts": source["attempts"]}
        receipts.append(evidence)
        base |= {"source_url": source["url"], "source_sha256": source["sha256"], "locations": locations,
                 "source_evidence_artifact": REL + "protected-source-receipts.json",
                 "source_kind": source["kind"], "source_section_count": source["section_count"]}
        if identity in selected:
            paper = selected[identity]
            if paper["reviewed_arxiv_id"] != fixed:
                raise ValueError("selected code uses a different version")
            track = {"recommendation": "recommendation", "post-training": "post-training",
                     "agent-research": "agent", "foundation-models": "foundation-model",
                     "multimodal-models": "foundation-model"}[paper["domain"]]
            base |= {"track": track, "priority": paper["priority"],
                "verified_priority_organizations": paper["verified_priority_organizations"],
                "production_gate_passed": bool(paper.get("online_ab")) if track == "recommendation" else False,
                "decision": "accepted", "resolution": "bounded_cpu_component_accepted",
                "reason": "已实现并执行原文限定的 CPU L1 机制；完整实验独立按成本结案。",
                "method_review_completed": True, "fulltext_review_completed": True,
                "component_implemented": True, "implementation_status": "component_only", "status": "implemented",
                "component_key": paper["domain"] + ":" + paper["key"], "doc": paper["detail_path"],
                "execution_artifact": paper["execution_artifact"], "source_commit": paper["source_commit"],
                "full_experiment_status": paper["full_experiment_status"], "full_experiment_review_done": True,
                "cost_assessment": cost(source["url"], paper["cost_assessment"]["basis"], locations,
                                        "published configuration / not locally measured")}
            if track == "recommendation" and not base["production_gate_passed"]:
                raise ValueError("accepted industrial candidate lacks production evidence")
            if paper.get("online_ab"):
                base["online_ab"] = paper["online_ab"]
            rows[identity] = base
            continue
        if identity in manual:
            choice, reason = manual[identity]["disposition"], manual[identity]["reason"]
            if choice in {"H", "R"}:
                base |= {"decision": "reviewed_deferred", "resolution": HIGH_COST if choice == "H" else PRIVATE,
                         "reason": reason + (" 成本过高，不复现（审查 DONE）。" if choice == "H" else " 私有资源不可得，完整实验不复现（审查 DONE）。"),
                         "cost_assessment": cost(source["url"], reason, locations,
                             "published configuration / not locally measured" if choice == "H" else "unavailable original resource"),
                         "fulltext_review_completed": True, "method_review_completed": True}
            elif choice in {"N", "O"}:
                base |= {"decision": "rejected" if choice == "N" else "out_of_scope",
                         "resolution": "industrial_online_gate_not_met" if choice == "N" else "outside_selected_research_scope",
                         "reason": reason, "fulltext_review_completed": True, "method_review_completed": False}
            elif choice == "S":
                base |= {"decision": "reviewed_deferred", "resolution": "primary_source_selection_not_prioritized",
                         "reason": reason + " 本窗口选题结案，保留原创性与方法核验边界。",
                         "fulltext_review_completed": False, "method_review_completed": False}
            else:
                raise ValueError("unknown manual review decision")
            base["manual_evidence_review"] = True
        else:
            previous = item.get("inherited_repository_record") or {}
            if previous.get("catalogued"):
                reason = "固定原文已取得并核对当前修订的署名、章节及实验线索；既有目录与实际执行证据保持原版本，当前未选入新增机制。"
            elif "frozen_industrial_route" in item["positive_signal_matches"]:
                reason = "已取得固定原文并扫描正文实验、结果、表及部署线索；本次未建立需接受的独立量化生产证据，按原文选题级结案。"
            elif "policy_protected_identity" in item["positive_signal_matches"]:
                reason = "已取得固定原文，核对署名与正文方法/评估；作者姓名或相关项目只是召回信号，本窗口未建立新增的优先接收依据。"
            else:
                reason = "已取得固定原文，检查署名、正文方法、结果/部署与成本信号；本窗口未进入进一步方法与实现选择。"
            base |= {"decision": "reviewed_deferred", "resolution": "primary_source_selection_not_prioritized",
                     "reason": reason, "fulltext_review_completed": False, "method_review_completed": False,
                     "manual_evidence_review": False}
        base["review_scope"] = ("bounded_original_source_method_cost_or_gate" if base["fulltext_review_completed"]
                                else "protected_primary_source_selection")
        base["originality_not_rejected"] = base["resolution"] == "primary_source_selection_not_prioritized"
        base["reopen_when"] = ["changed revision or metadata", "new verified priority or production evidence", "user prioritization"]
        rows[identity] = ledger_row(base, REL + PRIMARY)
    if set(rows) != set(protected):
        raise ValueError("incomplete protected primary review partition")
    return rows, receipts, exceptions


def independent_official_paper() -> dict:
    artifact = CACHE / "priority/universal-brain-paper.pdf"
    commit = (CACHE / "priority/universal-brain-head.txt").read_text().strip()
    source = f"https://github.com/facebookresearch/universal-brain/blob/{commit}/paper/universal_brain_model.pdf"
    basis = ("原作者固定 PDF p4、41–43：113.1k 小时、38.1k 参与者、526 studies 的五类脑记录，"
             "预训练配置每模型 8 H100；大规模配置约 590 GPU 小时（73 小时×8），另有多任务适配。")
    return ledger_row({"id": "official:meta-universal-brain-model",
        "title": "Universal Brain Model: a unified architecture to scale with human brain activity",
        "published": None, "updated": None, "revision": None, "metadata_sha256": digest(artifact),
        "publication_date_precision": "unverified", "identity_kind": "official_non_arxiv_fixed_pdf",
        "track": "foundation-model", "priority": "P0", "verified_priority_organizations": ["Meta"],
        "source_url": source, "source_sha256": digest(artifact), "source_kind": "author_repository_pdf",
        "source_bytes": artifact.stat().st_size, "source_commit": commit, "locations": ["PDF page 4", "PDF pages 41–43"],
        "decision": "reviewed_deferred", "resolution": HIGH_COST, "reason": basis + " 成本过高，不复现（审查 DONE）。公开日期待核，官方 repo 事件不等于首发日期。",
        "cost_assessment": cost(source, basis, ["PDF pages 41–43"], "published configuration / not locally measured"),
        "review_done": True, "automatic_retry": False, "automatic_implementation_queue": False,
        "fulltext_review_completed": True, "method_review_completed": True, "full_article_read_claimed": False,
        "primary_source_selection_completed": True}, REL + "official-primary-review.json")


def build_register() -> tuple[dict, list[dict], dict]:
    frozen = read(CACHE / "frozen-inventory.json")
    if frozen["window"] != WINDOW:
        raise ValueError("unexpected review window")
    primary, source_receipts, exceptions = build_primary(frozen)
    official = independent_official_paper()
    write(AUDIT / PRIMARY, {"schema_version": 1, "window": WINDOW,
          "scope": "Fixed original source decisions and primary-source selection, with method/cost evidence limited to selected and manually assessed relevant sections.",
          "reviews": list(primary.values())}, compact="reviews")
    write(AUDIT / "protected-source-receipts.json", {"schema_version": 1, "window": WINDOW,
          "records": source_receipts, "unavailable": exceptions}, compact="records")
    write(AUDIT / "official-primary-review.json", {"schema_version": 1, "window": WINDOW, "reviews": [official]})
    originals = {r["id"]: r for r in frozen["records"]}
    included = {i: r for i, r in originals.items() if r["routing"] != "outside_window_date_screen"}
    policy = {"schema_version": 1, "window": WINDOW, "authorized_on": DAY,
        "authorization": {"source": "User request to complete Nov16–Dec18 under the previously approved Nov11 P2 selection semantics, implementing affordable accepted components and closing high-cost work.",
                          "answer": "允许 P2 选题级结案", "p2_selection_closure_allowed": True,
                          "new_answer_invented": False, "prior_policy": "research-audits/nov15-review-closure/p2-selection-policy.json"},
        "review_scope": "title-abstract-selection", "terminal_selection_decision": "not_selected_this_window_p2",
        "always_protected_identities": {i: r["positive_signal_matches"]["policy_protected_identity"]
            for i, r in included.items() if "policy_protected_identity" in r["positive_signal_matches"]},
        "meaning": "Window-only title/abstract selection. Protected candidates have separate fixed primary-source selection, cost or eligibility records; method origination and capabilities are not inferred.",
        "input_sha256": digest(CACHE / "frozen-inventory.json"),
        "reopen_conditions": ["changed revision or metadata", "new institutional/production evidence", "user prioritization"]}
    write(AUDIT / "p2-selection-policy.json", policy)
    selected_p2, register, index, outside = [], [], [], []
    for identity, item in sorted(originals.items()):
        raw = item["metadata"]
        pinned = {k: raw[k] for k in ("title", "abstract", "authors", "published", "updated", "url", "revision", "arxiv_id") if k in raw}
        if identity not in included:
            outside.append({"id": identity, "revision": item["revision"], "published": raw["published"],
                            "updated": raw.get("updated"), "metadata_sha256": metadata_digest(raw),
                            "review_scope": "window-date-only-not-method-review"})
            continue
        index.append({"id": identity, "revision": item["revision"], "metadata": pinned,
                      "tracks": item["tracks"], "positive_signal_matches": item["positive_signal_matches"],
                      "routing": item["routing"], "capture_refs": item["capture_refs"],
                      "inherited_version_evidence": item.get("inherited_version_evidence", [])})
        paper = {"id": identity, "title": raw["title"], "published": raw["published"],
                 "updated": raw.get("updated"), "revision": item["revision"],
                 "metadata_sha256": metadata_digest(raw), "captures": item["capture_refs"],
                 "automatic_implementation_queue": False, "implementation_status": "not_changed_by_review"}
        if identity in primary:
            review = primary[identity]
            if review["metadata_sha256"] != paper["metadata_sha256"] or review["revision"] != paper["revision"]:
                raise ValueError("stale protected decision")
            status = ("accepted" if review["decision"] == "accepted" else
                      "archived_source_exception" if review.get("source_exception") else
                      "protected_selection_screened" if review["resolution"] == "primary_source_selection_not_prioritized" else
                      "reviewed_deferred" if review["decision"] == "reviewed_deferred" else "rejected_or_out_of_scope")
            paper |= {"status": status, "review_scope": review.get("review_scope", "bounded_original_source_review"),
                      "reviews": [review], "method_review_completed": review["method_review_completed"],
                      "reason": review["reason"]}
            if status == "accepted":
                paper["implementation_status"] = "component_only"
            if status == "protected_selection_screened":
                paper["selection_review_done"] = True
                paper["originality_not_rejected"] = True
        elif item["routing"] == "known":
            paper |= {"status": "known", "inherited_repository_record": item["inherited_repository_record"],
                      "inherited_version_evidence": item["inherited_version_evidence"],
                      "review_scope": "inherited-terminal-not-new-method-or-implementation-review",
                      "method_review_completed": False, "reason": "复用同一已核版本的目录/成本/审查终态。"}
        else:
            if item["routing"] != "p2_pending_selection" or item["positive_signal_matches"]:
                raise ValueError("non-P2 candidate without review: " + identity)
            row = paper | {"abstract_sha256": sha256(raw["abstract"].encode()).hexdigest(),
                "title_witness": raw["title"], "abstract_witness": raw["abstract"].split(". ", 1)[0],
                "tracks": item["tracks"], "priority": "P2", "scope": "title-abstract-selection",
                "decision": "not_selected_this_window_p2", "selection_review_done": True,
                "method_verified": False, "method_review_completed": False, "fulltext_review_completed": False,
                "high_cost": False, "implementation": False, "originality_not_rejected": True,
                "automatic_retry": False, "positive_signal_matches": {}, "signal_clarifications": [],
                "reason": "按本窗口研究优先级未纳入重点；选题结案保留算法原创性及方法、成本和能力的核验边界。"}
            selected_p2.append(row)
            paper |= {k: row[k] for k in ("priority", "selection_review_done", "method_review_completed",
                                          "fulltext_review_completed", "originality_not_rejected", "reason")}
            paper |= {"status": "not_selected_p2", "review_scope": "title-abstract-selection",
                      "protected_priority_signal": False, "protected_production_signal": False}
        register.append(paper)
    register.append({k: official[k] for k in ("id", "title", "published", "updated", "revision", "metadata_sha256")} |
                    {"status": "reviewed_deferred", "review_scope": "official_fixed_primary_source", "method_review_completed": True,
                     "review_done": True, "automatic_implementation_queue": False, "implementation_status": "not_changed_by_review",
                     "reason": official["reason"], "reviews": [official]})
    write(AUDIT / "p2-selection-screen.json", {"schema_version": 1, "window": WINDOW,
          "scope": "title-abstract-selection", "policy_sha256": digest(AUDIT / "p2-selection-policy.json"),
          "protected_records": [], "protected_ids": [], "signal_review_sources": [],
          "method": "Deterministic metadata routing under the approved selection-only policy; protected cases are recorded separately.",
          "global_substantive_ledger_write": False,
          "counts": {"selected_window_only": len(selected_p2), "protected_pending_original": 0}, "records": selected_p2}, compact="records")
    write(AUDIT / "input-index.json", {"schema_version": 1, "window": WINDOW,
          "capture_receipts": frozen["capture_receipts"], "supplemental_receipts": frozen["supplemental_receipts"],
          "amendments": frozen.get("amendments", []), "records": index}, compact="records")
    write(AUDIT / "outside-window.json", {"schema_version": 1, "window": WINDOW,
          "not_global_method_dispositions": True, "records": outside}, compact="records")
    counts = {"raw_unique_arxiv_identities": len(originals), "outside_window_date_only": len(outside),
              "registered_arxiv_identities": len(included), "independent_official_papers": 1,
              "registered_unique_identities": len(register), "matrix_unique_identities": frozen["matrix_unique_identities"],
              "supplemental_unique_arxiv_identities": frozen["supplemental_unique_identities"],
              "primary_decisions": len(primary), "primary_source_captured": len(source_receipts),
              "primary_source_exceptions": len(exceptions), "inherited_terminal": sum(r["status"] == "known" for r in register),
              "p2_selection_only_closed": len(selected_p2),
              "protected_primary_selection_closed": sum(r["status"] == "protected_selection_screened" for r in register),
              "review_only_high_cost": sum(r["resolution"] == HIGH_COST for r in primary.values()) + 1,
              "review_only_private_resource": sum(r["resolution"] == PRIVATE for r in primary.values()),
              "protected_gate_or_scope_closed": sum(r["status"] == "rejected_or_out_of_scope" for r in register),
              "accepted_low_cost_not_implemented": 0, "protected_pending": 0,
              "implementations": sum(r["status"] == "accepted" for r in register), "gpu_runs": 0}
    if counts["implementations"] != len(selected_components()) or len(index) + len(outside) != len(originals):
        raise ValueError("window partition or implementation mismatch")
    write(AUDIT / "paper-register.json", {"schema_version": 2, "requested_window": WINDOW,
          "review_finalized_on": DAY, "candidate_review_complete": True, "review_semantics": SEMANTICS,
          "selection_review_complete": True, "method_review_complete": False, "all_sources_exhaustive": False,
          "implementation_complete": False, "source_exceptions": exceptions,
          "counts": dict(Counter(r["status"] for r in register)), "unique_papers": len(register), "papers": register}, compact="papers")
    return counts, [*primary.values(), official], frozen


def advance(counts: dict, primary: list[dict], frozen: dict) -> None:
    originals = {r["id"]: r for r in frozen["records"]}
    included = {i: r for i, r in originals.items() if r["routing"] != "outside_window_date_screen"}
    references = []
    for track in TRACKS:
        for mode in MODES:
            captures = [r for r in frozen["capture_receipts"] if r["track"] == track and r["mode"] == mode]
            queries = [q for c in captures for q in c["queries"]]
            if len(captures) != 3 or any(q["state"] != "exhausted" or not q["coverage_complete"]
                    or not q["transport_complete"] or q["cache_fallback_pages"] for q in queries):
                raise ValueError("incomplete transport")
            start = date.fromisoformat(frozen["overlap_start"])
            end = date.fromisoformat(DAY)
            covered = {date.fromisoformat(c["captured_window"]["start"]) + timedelta(days=i)
                for c in captures for i in range((date.fromisoformat(c["captured_window"]["end"]) -
                    date.fromisoformat(c["captured_window"]["start"])).days + 1)}
            if any(start + timedelta(days=i) not in covered for i in range((end - start).days + 1)):
                raise ValueError("recall gap")
            raw_ids = set(frozen["retrieval_ids"][f"{track}/{mode}"])
            if not raw_ids <= originals.keys():
                raise ValueError("unclassified raw identity")
            ids = sorted(raw_ids & included.keys())
            filename = f"{track}-{mode}-retrieval.json"
            write(AUDIT / filename, {"schema_version": 1, "track": track, "recall_mode": mode,
                  "requested_window": WINDOW, "containing_captures": captures,
                  "raw_unique_identity_count": len(raw_ids), "outside_window_identity_count": len(raw_ids)-len(ids),
                  "arxiv_transport": {"coverage_complete": True, "transport_complete": True,
                      "capped_queries": 0, "failed_queries": 0, "queries": queries},
                  "candidates": [{"arxiv_id": i, "revision": included[i]["revision"]} for i in ids]}, compact="candidates")
            references.append({"track": track, "mode": mode, "artifact": REL + filename})
    sources, declared, archive = [], [], {}
    source_artifacts = [read(AUDIT / f"{slug}-source-review.json") for slug in ("google", "google-deepmind", "meta")]
    for slug, source in zip(("google", "google-deepmind", "meta"), source_artifacts):
        sources.append({"organization": source["organization"], "artifact": REL + f"{slug}-source-review.json"})
        declared.append({"organization": source["organization"], "records": len(source["records"]), "pages": len(source["pages"])})
        for row in [r for r in source["records"] if r["review_status"] == "explicit_exception"] + source["directory_exceptions"]:
            entry = row | {"organization": source["organization"], "status": "archived", "blocking": False}
            archive[entry["organization"], entry["url"], entry["exception_type"]] = entry
    for row in read(AUDIT / "paper-register.json")["source_exceptions"]:
        entry = row | {"status": "archived", "blocking": False}
        archive[entry["organization"], entry["url"], entry["exception_type"]] = entry
    write(AUDIT / "exception-archive.json", {"schema_version": 1, "archived_on": DAY,
          "blocking": False, "retry_policy": "on-new-evidence-only", "record_count": len(archive),
          "previous_archive": "../nov15-review-closure/exception-archive.json", "entries": list(archive.values())})
    counts["archived_source_exceptions_total"] = len(archive)
    state = {"schema_version": 2, "policy": "review-with-coverage-and-archived-exceptions-v2",
             "checked_on": DAY, "user_authorized_exceptions": True,
             "authorization_record": read(AUDIT / "p2-selection-policy.json")["authorization"]["source"],
             "window": WINDOW, "review_watermark": DAY, "review_as_of": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
             "review_semantics": SEMANTICS, "selection_review_complete": True, "method_review_complete": False,
             "all_sources_exhaustive": False, "implementation_complete": False,
             "selection_policy": REL + "p2-selection-policy.json", "candidate_register": REL + "paper-register.json",
             "protected_primary_selection": {
                 "reviews": REL + PRIMARY, "reviews_sha256": digest(AUDIT / PRIMARY),
                 "sources": REL + "protected-source-receipts.json",
                 "sources_sha256": digest(AUDIT / "protected-source-receipts.json")},
             "retrieval_receipts": references, "source_reviews": sources, "exception_archive": REL + "exception-archive.json",
             "previous_review_state": PRIOR, "previous_review_state_sha256": digest(ROOT / "docs" / PRIOR),
             "next_scan_start_with_overlap": "2026-12-17", "exception_reopening_policy": "new evidence only; no automatic retries",
             "coverage_scope": {"tracks": list(TRACKS), "recall_modes": list(MODES), "official_sources": declared,
                "counts": counts, "limitations": [
                    "Four discovery tracks × two channels × three actual exhausted Actions captures plus bounded official-source supplements; no all-web or organization exhaustiveness.",
                    "Window uses Shanghai publication/update days, observed through the captured Dec18 data, not unseen later announcements or future revisions.",
                    "Authorized P2 selection-only and fixed original-source protected screening. Only selected or explicitly assessed cost/gate sections support substantive conclusions.",
                    "The broad Atom response echoed submittedDate on update queries; older revisions are covered by the independent late-index matrix and observed supplements within their finite recall, not universally.",
                    "High-cost and unavailable private campaigns are review DONE / not reproduced. The 27 CPU components are bounded mechanism evidence, without full model or Evolve acceptance.",
                    "Official publication directories have finite pagination and repository-event scope. Unavailable manuscripts or unresolved publication dates/identity are explicit non-blocking exceptions, reopened on new evidence."]}}
    write(AUDIT / "closed-watermark-proposal.json", state)
    path = ROOT / "docs/paper-discovery-watermark.json"
    previous = path.read_bytes()
    if json.loads(previous)["review_watermark"] != "2026-11-15":
        raise ValueError("current watermark changed independently")
    write(path, state)
    errors = audit_review_watermark(ROOT)
    if errors:
        path.write_bytes(previous)
        raise ValueError("\n".join(errors))
    write(AUDIT / "review-inventory.json", {"schema_version": 1, "window": WINDOW, "counts": counts,
          "candidate_review_complete": True, "review_watermark_advanced": True, "all_sources_exhaustive": False})
    ledger_path = ROOT / "docs/paper-discovery-ledger.json"
    ledger = read(ledger_path)
    if any(b["batch"] == BATCH for b in ledger["batches"]):
        raise ValueError("completed ledger already present")
    # Component deliveries are already independently present in their execution batches.
    # Protected selection-only decisions reside in the hash-verified window register,
    # just as P2 selections do, without becoming substantive global deferrals.
    ledger["batches"].append({"schema_version": 1, "batch": BATCH, "date": DAY, "window": WINDOW,
         "scope_kind": "bounded-review-reconciliation", "source_artifact": REL + "README.md",
         "delivery_status": "review_complete_implementation_separate", "selected_scope_complete": True,
         "all_sources_exhaustive": False, "review_watermark_advanced": True,
         "review_watermark": {"before": "2026-11-15", "after": DAY}, "review_semantics": SEMANTICS,
         "counts": counts, "candidates": [r for r in primary if r["decision"] != "accepted"
                                             and r["resolution"] != "primary_source_selection_not_prioritized"]})
    write(ledger_path, ledger)
    versions_path = ROOT / "docs/paper-discovery-versions.json"
    versions = read(versions_path)
    existing = {r["arxiv_id"]: r for r in versions["papers"]}
    for review in primary:
        identity = review["id"]
        if not re.fullmatch(r"\d{4}\.\d{4,5}", identity):
            continue
        if existing.get(identity, {}).get("revision", 0) > review["revision"]:
            continue
        previous_observation = existing.get(identity)
        observation = {"arxiv_id": identity, "revision": review["revision"], "reviewed_at": DAY,
            "metadata_sha256": review["metadata_sha256"], "review_scope": review.get("review_scope", "selected_original_source_sections"),
            "review_artifact": review["review_artifact"], "algorithm_acceptance_inferred": False,
            "implementation_acceptance": "separate_component_evidence" if review["decision"] == "accepted" else "not_upgraded_by_review",
            "source_evidence": [{"url": review["source_url"], "sha256": review["source_sha256"]}]}
        if review["resolution"] == "primary_source_selection_not_prioritized":
            observation |= {"review_scope": "protected-primary-source-selection", "selection_only": True,
                            "repository_status": "selection-reviewed", "primary_source_selection_completed": True,
                            "method_review_completed": False, "fulltext_review_completed": False}
        if review.get("source_exception"):
            observation |= {"review_scope": "archived_primary_document_unavailable",
                            "source_evidence": [{"url": review["source_url"], "exception_archive": REL + "exception-archive.json"}],
                            "automatic_retry": False}
        if previous_observation:
            observation["previous_observation"] = previous_observation
        existing[identity] = observation
    versions["papers"] = list(existing.values())
    versions["reviewed_at"] = DAY
    versions["coverage"] = f"{len(existing)} explicitly observed version baselines. Selection, original method/cost decisions and actual component execution remain distinct; previous fixed evaluations are preserved. Missing versions are not assumed v1."
    write(versions_path, versions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--advance", action="store_true")
    args = parser.parse_args()
    counts, primary, frozen = build_register()
    if args.advance:
        advance(counts, primary, frozen)
    print(json.dumps(counts, ensure_ascii=False))
