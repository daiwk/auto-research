"""Reconcile the actual 2026-11-16--12-18 selection recall captures."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re

from auto_research.discovery import repository_paper_records, repository_paper_versions
from auto_research.discovery_review import disposition_rank, priority_organizations
from auto_research.papers import canonical_arxiv_id, parse_arxiv_feed
from prepare_nov15_review_closure import local_day, metadata_digest
from screen_nov09_p2_selection import protection_signals

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache/nov16-dec18-closure"
AUDIT = ROOT / "docs/research-audits/nov16-dec18-review-closure"
WINDOW = {"start": "2026-11-16", "end": "2026-12-18"}
OVERLAP = "2026-11-14"
RUNS = ("45589174432", "47460583484", "50200302487")
TRACKS = ("recommendation", "foundation-model", "post-training", "agent")
MODES = {"submission-window": "candidates", "late-index": "late-index"}

INDUSTRIAL_TITLE = re.compile(
    r"recommendation|recommender|click-through|advertis|conversion rate|e-commerce|\bCTR\b", re.I
)
INDUSTRIAL_TOPIC = re.compile(
    r"\b(?:recommender\w*|recommendation|ranking|search|advertis\w*|click.through|conversion|"
    r"marketplace|e.commerce|user engagement|short.video|retail|shopping|serving)\b", re.I
)
PRODUCTION = re.compile(
    r"\b(?:A\s*[/–-]\s*B\s*(?:test\w*|experiment\w*)|online (?:A/B|experiment\w*)|"
    r"(?:live|production|full)[ -]traffic|deployed to (?:100%|all|millions|hundreds))\b", re.I
)
TOPIC = re.compile(
    r"\b(?:agent\w*|language models?|LLMs?|transformer\w*|recommend\w*|retrieval|search ranking|"
    r"advertis\w*|post.training|reinforcement learning|JEPA|world models?|multimodal|"
    r"vision.language|inference|latent action|video generation|tokeniz\w*)\b", re.I
)
ORG = re.compile(r"\b(?:Google|DeepMind|Meta|Facebook|YouTube|FAIR)\b", re.I)
OFFICIAL_LINK = re.compile(
    r"https?://(?:github\.com/(?:facebookresearch|google-research|google-deepmind)|"
    r"(?:research\.google|deepmind\.google|ai\.meta\.com))", re.I
)
# Exact independently resolved official code releases or source leads. Historical
# original dates stay intact. A release is an independent recall reason only.
OFFICIAL = {
    "2607.22766": "https://github.com/google-research/in-context-data-valuation",
    "2610.16078": "https://github.com/facebookresearch/hace",
    "2612.05675": "https://github.com/google-research/dream-folding-bench",
    "2612.06653": "https://github.com/facebookresearch/GazeWAM",
    "2612.09674": "https://github.com/facebookresearch/fuxi",
    "2612.10865": "https://github.com/facebookresearch/loopmap",
    "2612.17333": "https://github.com/facebookresearch/Mini-Frontier-Lab",
    "2612.17745": "https://github.com/facebookresearch/laxe",
    "2612.19763": "https://github.com/facebookresearch/leanified-hoare-logic",
    "2612.21487": "https://github.com/facebookresearch/FLEx",
    "2612.22924": "https://github.com/facebookresearch/surround",
    "2612.25124": "https://github.com/facebookresearch/r2r",
    "2612.01686": "https://github.com/google-deepmind/arrow",
    "2612.16782": "https://github.com/facebookresearch/grog3d",
    "2612.15729": "https://research.google/pubs/auditing-evidence-use-in-llm-judges-an-evidence-contract-pilot/",
    "2611.26914": "https://research.google/pubs/multi-tier-edge-triage-optimizing-latency-and-cost-for-safe-enterprise-clinical-agents/",
    "2612.23208": "https://research.google/pubs/global-fidelity-hides-queue-churn-evaluating-compressed-tree-ensembles-for-retrospective-fraud-review/",
    "2612.00409": "https://research.google/pubs/source-exclusion-and-datamarking-in-scientific-claim-verification-under-prompt-injection/",
    "2612.10057": "https://research.google/pubs/iar-impact-aware-recovery-scheduling-for-resource-constrained-ml-feature-pipelines/",
    "2612.14343": "https://research.google/pubs/freshdebt-freshness-aware-scheduling-for-shared-feature-pipelines/",
    "2612.14168": "https://research.google/pubs/lepallas-lean-assisted-formal-verification-of-tpu-pallas-kernels/",
    "2612.13786": "https://research.google/pubs/skewguard-lineage-guided-localization-of-silent-feature-inconsistencies-in-forecasting-pipelines/",
}
SOURCE_EVENT_BACKFILL = {"2607.22766", "2610.16078"}


def read(path):
    return json.loads(path.read_bytes())


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def version_of(row):
    for field in ("revision", "reviewed_version", "reviewed_arxiv_id", "reviewed_version_url", "url"):
        value = row.get(field)
        if type(value) is int:
            return value
        if match := re.search(r"v(\d+)(?:$|[?#])", str(value or "")):
            return int(match[1])
    return 0


def in_window(row):
    return any(WINDOW["start"] <= local_day(row[k]) <= WINDOW["end"]
               for k in ("published", "updated") if row.get(k))


def normalized_row(row):
    row = dict(row)
    row["arxiv_id"] = canonical_arxiv_id(row["arxiv_id"])
    row["revision"] = version_of(row) or 1
    digest = metadata_digest(row)
    if row.get("metadata_sha256") and row["metadata_sha256"] != digest:
        raise ValueError(f"Captured metadata digest mismatch: {row['arxiv_id']}")
    row["metadata_sha256"] = digest
    return row


def known_evidence():
    docs = ROOT / "docs"
    manifest = read(docs / "research-manifest.json")["papers"]
    ledger = read(docs / "paper-discovery-ledger.json")["batches"]
    records = repository_paper_records(docs / "research-manifest.json", docs / "paper-discovery-ledger.json")
    baselines = repository_paper_versions(docs / "paper-discovery-versions.json")
    versions = defaultdict(list)
    explicit = {}
    for row in manifest:
        url = row.get("paper_url", "")
        if not re.search(r"arxiv.org/(?:abs|pdf|html)/", url):
            continue
        identity = canonical_arxiv_id(url.rstrip("/").split("/")[-1].split("#")[0])
        version = version_of(row) or version_of({"url": url})
        if version:
            versions[identity].append({"revision": version, "source": "research-manifest.json",
                "reference": row["domain"] + ":" + row["key"], "catalog_implementation": row.get("implementation_status")})
    for batch in ledger:
        for row in batch.get("candidates", []):
            identity = canonical_arxiv_id(str(row.get("id", "")))
            if not re.fullmatch(r"\d{4}\.\d{4,5}", identity):
                continue
            rank = disposition_rank(row)
            version = version_of(row)
            if version and rank >= 3:
                versions[identity].append({"revision":version,"source":"paper-discovery-ledger.json",
                    "reference":batch["batch"],"disposition_rank":rank,
                    "resolution":row.get("resolution"),"status":row.get("status")})
            if re.match(r"2026-(?:11-(?:1[6-9]|2\d|30)|12-\d\d)",batch["batch"]):
                explicit[identity] = batch["batch"]
    for identity, row in baselines.items():
        if row.get("repository_status") != "selection-reviewed" and row.get("revision"):
            versions[identity].append({"revision":row["revision"],"source":"paper-discovery-versions.json",
                "reference":row.get("review_artifact"),"metadata_sha256":row.get("metadata_sha256")})
    names = {p["first_author"] for p in manifest if p.get("first_author")
             and ORG.search(str(p.get("first_author_affiliation", "")))}
    return records, versions, baselines, explicit, names


def track_for(row):
    text = f"{row['title']} {row['abstract']}"
    if INDUSTRIAL_TOPIC.search(row["title"]):
        return "recommendation"
    if re.search(r"\b(?:agent\w*|tool use|tool-use|harness)\b", row["title"], re.I):
        return "agent"
    if re.search(r"\b(?:reinforcement learning|post.training|distill\w*|preference|reward)\b", row["title"], re.I):
        return "post-training"
    if TOPIC.search(text):
        return "foundation-model"
    return "foundation-model"


def prepare():
    repo, version_evidence, baselines, explicit, names = known_evidence()
    for source in (ROOT / "docs/research-audits/dec18-latest").glob("*primary-review.json"):
        for item in read(source)["candidates"]:
            identity = canonical_arxiv_id(item.get("identity", ""))
            if re.fullmatch(r"\d{4}\.\d{4,5}", identity):
                explicit[identity] = source.relative_to(ROOT).as_posix()
    observed = {}
    refs = []
    receipt_ids = {}
    supplement_sources = {}

    def observe(row, tracks, capture, *, broad_signals=None):
        row = normalized_row(row)
        identity = row["arxiv_id"]
        rank = (row["revision"], row.get("updated", ""))
        value = observed.setdefault(identity, {"metadata": row, "rank": rank, "tracks":set(),
            "capture_refs":set(), "signals":{}, "digest_conflicts":set()})
        value["tracks"].update(tracks)
        value["capture_refs"].add(capture)
        sig = protection_signals(row,"generic",{"always_protected_identities":OFFICIAL})
        if priority_organizations(row):
            sig["source_priority_organization"] = ", ".join(priority_organizations(row))
        value["signals"].update(sig)
        value["signals"].update(broad_signals or {})
        if rank > value["rank"]:
            value.update(metadata=row, rank=rank, digest_conflicts=set())
        elif rank == value["rank"] and metadata_digest(row) != metadata_digest(value["metadata"]):
            value["digest_conflicts"].add(metadata_digest(row))

    for track in TRACKS:
        for mode,prefix in MODES.items():
            covered = set()
            for run in RUNS:
                path=CACHE/"captures"/run/(track+"-paper-candidates")/f"paper-{prefix}-{track}.json"
                payload=read(path)
                transport=payload["arxiv_transport"]
                if (payload["track"]!=track or payload["recall_mode"]!=mode or
                    not all(q["state"]=="exhausted" and q["coverage_complete"] is True
                            and q["transport_complete"] is True and not q["cache_fallback_pages"]
                            for q in transport["queries"])):
                    raise ValueError(f"Non-exhausted or incorrect capture: {path}")
                a,b=(date.fromisoformat(payload["window"][k]) for k in ("start","end"))
                covered.update(a+timedelta(days=i) for i in range((b-a).days+1))
                reference=f"actions/{run}/{track}-paper-candidates/{path.name}"
                rows=payload["candidates"]
                ref={"source_run":run,"track":track,"mode":mode,"capture":reference,
                     "artifact_sha256":sha256(path.read_bytes()).hexdigest(),"captured_window":payload["window"],
                     "queries":transport["queries"],"raw_identity_count":len({r["arxiv_id"] for r in rows})}
                refs.append(ref)
                ids=receipt_ids.setdefault((track,mode),set())
                for row in rows:
                    ids.add(canonical_arxiv_id(row["arxiv_id"]))
                    observe(row,(track,),reference)
            start,end=date.fromisoformat(OVERLAP),date.fromisoformat(WINDOW["end"])
            if not all(start+timedelta(days=i) in covered for i in range((end-start).days+1)):
                raise ValueError(f"Window gap for {track}/{mode}")
    matrix_ids=set(observed)

    def maybe_supplement(path, rows, *, exact=False):
        reference=path.relative_to(ROOT).as_posix()
        retained=set()
        for raw in rows:
            row=normalized_row(raw)
            identity=row["arxiv_id"]
            if not row.get("published") or not row.get("abstract"):
                continue
            text=row["title"]+" "+row["abstract"]
            broad={}
            if identity in OFFICIAL:
                broad["policy_protected_identity"]=OFFICIAL[identity]
            if TOPIC.search(text) and (matches:=sorted(set(row["authors"]) & names)):
                broad["policy_protected_identity"]="historically verified first-author name match (recall only): "+", ".join(matches)
            if TOPIC.search(text) and INDUSTRIAL_TOPIC.search(text) and PRODUCTION.search(text):
                broad["frozen_industrial_route"]="independent possible production evidence in metadata"
            if TOPIC.search(text) and OFFICIAL_LINK.search(text):
                broad["official_source_domain"]=OFFICIAL_LINK.search(text)[0]
            if identity not in matrix_ids and not (
                (in_window(row) and (broad or identity in explicit)) or
                identity in SOURCE_EVENT_BACKFILL or (exact and identity in OFFICIAL)
            ):
                continue
            if identity in matrix_ids:
                # Existing matrix scopes may be supplemented by a later independently
                # captured revision and additional positive recall evidence.
                current=observed[identity]["rank"]
                if (row["revision"],row.get("updated","")) < current and not broad:
                    continue
                tracks=()
            else:
                tracks=(track_for(row),)
            observe(row,tracks,reference,broad_signals=broad)
            retained.add(identity)
        if retained:
            supplement_sources[reference]={"capture":reference,"sha256":sha256(path.read_bytes()).hexdigest(),
                "captured_rows":len(rows),"retained_identities":len(retained)}

    for path in sorted((ROOT/".cache").glob("nov*-latest/metadata-pool.json")):
        if path.parent.name[:5] >= "nov18":
            maybe_supplement(path,read(path).get("papers",[]))
    for path in sorted((ROOT/".cache/dec18-latest/captures").glob("atom-*.xml")):
        if path.name.startswith("atom-main-"):
            continue  # superseded capped query; use actual successful split and supplement
        maybe_supplement(path,[asdict(p) for p in parse_arxiv_feed(path.read_bytes())])
    exact_path=CACHE/"exact-official-metadata.json"
    maybe_supplement(exact_path,read(exact_path)["papers"],exact=True)
    extra_path=CACHE/"extra-official-exact.xml"
    if extra_path.exists():
        maybe_supplement(extra_path,[asdict(p) for p in parse_arxiv_feed(extra_path.read_bytes())],exact=True)
    late_titles=CACHE/"google-final-title.xml"
    if late_titles.exists():
        maybe_supplement(late_titles,[asdict(p) for p in parse_arxiv_feed(late_titles.read_bytes())],exact=True)

    results=[]
    for identity,value in sorted(observed.items()):
        row=value["metadata"]
        current_revision=row["revision"]
        signals=value["signals"]
        if (matches:=sorted(set(row["authors"])&names)) and in_window(row):
            signals["policy_protected_identity"]=signals.get("policy_protected_identity") or (
                "historically verified first-author name match (recall only): "+", ".join(matches))
        if identity in OFFICIAL:
            signals["policy_protected_identity"]=OFFICIAL[identity]
        state=repo.get(identity,{})
        exact=[r for r in version_evidence[identity] if r["revision"]==current_revision and
               (not r.get("metadata_sha256") or r["metadata_sha256"]==row["metadata_sha256"])]
        terminal_state=(state.get("repository_status")=="catalogued" or
                        state.get("repository_status")=="reviewed" and
                        (state.get("review_disposition_rank",0)>=3 or state.get("full_experiment_resolution")))
        baseline=baselines.get(identity,{})
        if value["digest_conflicts"]:
            signals["metadata_conflict"]="same-version digest differs in actual captures"
        if (row.get("revision_review_required") and not exact or
            baseline.get("revision",0) and current_revision>baseline["revision"] or
            terminal_state and not exact):
            signals["metadata_conflict"]="later or unresolved reviewed revision; check fixed primary source"
        if (baseline.get("revision")==current_revision and baseline.get("metadata_sha256") and
            baseline["metadata_sha256"]!=row["metadata_sha256"]):
            signals["metadata_conflict"]="observed metadata changed at recorded revision"
        if "recommendation" in value["tracks"] and INDUSTRIAL_TITLE.search(row["title"]):
            signals["frozen_industrial_route"]="industrial consumer-application title; inspect experiments"
        if state.get("repository_status")=="accepted-unimplemented":
            signals["policy_protected_identity"]="previous substantive low-cost acceptance requires disposition"
        is_current=in_window(row) or identity in SOURCE_EVENT_BACKFILL
        route=("outside_window_date_screen" if not is_current else
               "known" if terminal_state and exact and not value["digest_conflicts"]
               and "metadata_conflict" not in signals else
               "protected" if signals else "p2_pending_selection")
        results.append({"id":identity,"revision":current_revision,"tracks":sorted(value["tracks"]),
            "capture_refs":sorted(value["capture_refs"]),"metadata":row,"inherited_repository_record":state or None,
            "inherited_version_evidence":exact,"routing":route,"positive_signal_matches":signals,
            "conflicting_metadata_sha256":sorted(value["digest_conflicts"]),
            "source_event_backfill":identity in SOURCE_EVENT_BACKFILL})
    inventory={"schema_version":1,"window":WINDOW,"overlap_start":OVERLAP,
        "capture_receipts":refs,"supplemental_receipts":list(supplement_sources.values()),
        "counts":dict(Counter(r["routing"] for r in results)),"records":results,
        "matrix_unique_identities":len(matrix_ids),"supplemental_unique_identities":len(set(observed)-matrix_ids),
        "retrieval_ids":{f"{t}/{m}":sorted(ids) for (t,m),ids in receipt_ids.items()},
        "candidate_review_complete":False,"all_sources_exhaustive":False}
    write(CACHE/"frozen-inventory.json",inventory)
    protected=[r for r in results if r["routing"]=="protected"]
    write(CACHE/"protected.json",{"window":WINDOW,"records":protected})
    # The primary reader consumes only these exact metadata-bound records.
    write(CACHE/"primary-read-input.json",[
        [r["id"],r["metadata"]["title"],str(r["positive_signal_matches"]),
         (r["inherited_repository_record"] or {}).get("repository_status"),
         max((z["revision"] for z in version_evidence[r["id"]]),default=0),r["metadata"]]
        for r in protected])
    return inventory


if __name__=="__main__":
    report=prepare()
    print(json.dumps({"counts":report["counts"],"matrix":report["matrix_unique_identities"],
                      "supplemental":report["supplemental_unique_identities"]},ensure_ascii=False))
