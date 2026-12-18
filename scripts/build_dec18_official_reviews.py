"""Reconcile actual official publication pages and repository events against the reviewed window."""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from hashlib import sha256
import re

from bs4 import BeautifulSoup

from close_nov15_review import write
from auto_research.papers import parse_arxiv_feed
from prepare_dec18_review_closure import AUDIT, CACHE, ROOT, WINDOW, read
from prepare_nov18_priority_sources import html_bytes, parsed_capture_fields

P = CACHE / "priority"
DAY = WINDOW["end"]
START = WINDOW["start"]
DATE = re.compile(r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+20\d\d")
ARXIV = re.compile(r"\b(?:2[0-6]\d\d)\.\d{4,5}(?=v\d+\b|\b)")
ORG_NAMES = {"google-research": "Google", "google-deepmind": "Google DeepMind", "facebookresearch": "Meta"}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def receipt(row):
    result = {k: v for k, v in row.items() if k != "links"}
    if "capture" in row:
        target = P / row["capture"]
        if digest(target) != row["sha256"]:
            raise ValueError("official response hash differs: " + row["url"])
        result["observed_link_count"] = len(row["links"])
    return result


def parse_detail(row):
    if not row.get("parse_complete"):
        return row["url"], "", [], None
    soup = BeautifulSoup(html_bytes((P / row["capture"]).read_bytes()), "html.parser")
    main = soup.select_one("main") or soup
    text = " ".join(main.get_text(" ", strip=True).split())
    heading = soup.select_one("h1")
    title = " ".join(heading.get_text(" ", strip=True).split()) if heading else soup.title.get_text(" ", strip=True)
    dates = DATE.findall(text)
    if "engineering.fb.com/" in row["url"]:
        date = "/".join(row["url"].split("/")[3:6]).replace("/", "-")
    else:
        date = datetime.strptime(dates[0], "%B %d, %Y").date().isoformat() if dates else None
    ids = sorted(set(ARXIV.findall(" ".join(row.get("links", [])) + " " + text)))
    return title, text, ids, date


def base_record(org, row, title):
    return {"organization": org, "url": row["url"], "title": title, "scope_triage_completed": True,
            "counts_as_accepted": False, "automatic_retry": False, "automatic_implementation_queue": False,
            "source_receipt": receipt(row)}


def exception(base, reason, attempts, kind="date_or_identity_unresolved"):
    return base | {"review_status": "explicit_exception", "exception_type": kind, "reason": reason,
                   "attempts": attempts, "reopen_when": "new fixed manuscript, authoritative date/identity or accessible pagination",
                   "fulltext_review_completed": False}


def out(base, reason):
    return base | {"review_status": "out_of_scope", "reason": reason, "fulltext_review_completed": False}


def historic(base, reason, *, ids=(), date=None, source=None):
    row = base | {"review_status": "historical", "reason": reason, "arxiv_ids": list(ids),
                  "fulltext_review_completed": False}
    if date:
        row["date_evidence"] = [{"date": date, "url": source or base["url"],
                                 "kind": "dated official source or fixed arXiv metadata"}]
    if not date and not ids:
        raise ValueError("historical without date evidence")
    return row


def known(base, reason, ids=(), record=None):
    return base | {"review_status": "known", "reason": reason, "arxiv_ids": list(ids),
                   "catalog_or_prior_reference": record, "fulltext_review_completed": False}


def primary_record(base, identity, register):
    paper = register[identity]
    if paper["status"] == "known":
        return known(base, "固定论文身份与同 revision 目录/已审终态对账；此次目录或仓库事件不重复实现。", [identity])
    if not any(r.get("fulltext_review_completed") and r.get("review_done") for r in paper.get("reviews", [])):
        raise ValueError("official priority evidence lacks primary decision: " + identity)
    return base | {"review_status": "reviewed", "id": identity,
                   "arxiv_ids": [identity] if ARXIV.fullmatch(identity) else [],
                   "reason": paper["reason"], "fulltext_review_completed": True,
                   "primary_review_artifact": "research-audits/nov16-dec18-review-closure/paper-register.json"}


# Resolve titles that have no explicit arXiv link in their official detail.
GOOGLE_EXACT = {
    "auditing-evidence-use-in-llm-judges-an-evidence-contract-pilot": "2612.15729",
    "dream-folding-bench-can-coding-agents-fold-proteins-on-their-own": "2612.05675",
    "frames-the-prompt-cache-as-a-third-category-of-agent-context-beside-memory-and-skills": "2612.25352",
    "global-fidelity-hides-queue-churn-evaluating-compressed-tree-ensembles-for-retrospective-fraud-review": "2612.23208",
    "iar-impact-aware-recovery-scheduling-for-resource-constrained-ml-feature-pipelines": "2612.10057",
    "freshdebt-freshness-aware-scheduling-for-shared-feature-pipelines": "2612.14343",
    "lepallas-lean-assisted-formal-verification-of-tpu-pallas-kernels": "2612.14168",
    "skewguard-lineage-guided-localization-of-silent-feature-inconsistencies-in-forecasting-pipelines": "2612.13786",
    "source-exclusion-and-datamarking-in-scientific-claim-verification-under-prompt-injection": "2612.00409",
    "bayesian-preference-learning-for-test-time-steerable-reward-models": "2602.08819",
    "searchinject-retrieval-exposure-control-for-indirect-prompt-injection-in-language-model-search": "2611.02643",
    "generalized-adaptive-boosting-and-the-geometry-of-mistakes": "2611.12696",
    "near-optimal-stochastic-linear-bandits-with-delay": "2606.16656",
    "online-set-learning-from-precision-and-recall-feedback": "2605.09565",
    "scale-sensitive-shattering-learnability-and-evaluability-at-optimal-scale": "2605.13684",
    "the-hidden-cost-of-approximation-in-online-mirror-descent": "2511.22283",
    "the-horizon-threshold-in-cooperative-multi-agent-reward-free-exploration-2": "2602.01453",
}
# Official publication pages for theory, hardware, product reports and domain
# applications. Their scope decisions do not claim whole-paper method review.
DISPLAY_SCOPE = {
    "a-multi-environment-formal-verification-methodology-for-catching-latency-induced-rtl-hangs": "RTL 挂起检测的硬件验证方法。",
    "a-weighted-hierarchical-approach-to-testpoint-configuration-driving-efficient-dft-convergence": "IC DFT 测试点配置。",
    "beyond-the-structural-filter-ai-assisted-inductive-refinement-for-scalable-formal-sign-off-of-multi-stage-arbitration-logic": "仲裁逻辑硬件 sign-off 的专域形式验证。",
    "covering-a-polyomino-shaped-stain-with-non-overlapping-stickers-of-the-same-shape": "组合几何覆盖问题。",
    "denoising-the-us-census-succinct-block-hierarchical-regression": "人口普查去噪的统计专题。",
    "detecting-crosstalk-induced-static-noise-defects-with-a-custom-test-flow": "芯片静态串扰检测。",
    "hadwigers-covering-conjecture-in-three-dimensions": "三维凸体覆盖数学证明。",
    "i-want-to-be-pushed-i-want-to-grow-enabling-social-workers-to-design-evaluations-of-llm-augmentation-in-their-work": "社会工作者参与构建评判的 HCI 扩展摘要，非新增算法实验。",
    "multi-tiered-physical-aware-formal-ensuring-latency-robustness-in-power-management-architecture-and-design": "功耗架构时延形式验证专题。",
    "navigating-the-cutting-edge-a-collaborative-approach-to-ufs-50-pre-silicon-maturity": "UFS 预硅验证。",
    "optimizing-ppa-with-atpg-qor-a-custom-testpoints-reclustering-approach-for-reduced-congestion-and-leakage-with-improved-test-qor": "电路 PPA/ATPG DFT 测试点。",
    "safe-coding-rigorous-modular-reasoning-about-software-safety-2": "常规软件安全模块化逻辑专题。",
    "scalable-bayesian-inference-for-time-series-via-divide-and-conquer": "经典时间序列统计推断专题。",
    "vclp-dft-dashboard-for-efficient-extraction-of-dft-related-electrical-violations-in-multi-power-domain-scan-stitching": "芯片 DFT 跨电源域电气检查。",
    "experimentally-certifiable-quantum-advantage-for-oscillator-model-verification": "量子振子模型验证实验。",
    "exponential-parallel-repetition-for-all-multiplayer-games-an-exposition": "多人博弈的复杂性理论推导。",
    "monotonicity-of-expected-face-numbers-of-random-polytopes-in-r3": "随机多面体的几何理论。",
    "programmable-frustrated-xy-magnets-on-a-superconducting-quantum-processor": "超导量子硬件物理研究。",
    "quantum-attacks-on-elliptic-curve-cryptography-within-the-block-times-of-most-cryptocurrencies": "量子密码分析专域，未作攻击实现。",
    "how-confidential-agents-can-help-you-achieve-continuous-compliance-2": "Google Cloud 的 TEE/合规产品介绍，未建立一个独立新模型算法实验身份。",
    "scaling-large-frontier-model-training-using-deepspeed": "DeepSpeed 训练扩展会议报告，非独立新论文。",
    "targeted-review-for-ai-assisted-biodiversity-surveys-active-continuous-score-occupancy-modeling": "生态调查与物种占据率统计专题。",
    "why-agentic-coding-feels-more-draining-than-manual-coding": "原文是作者工作体验与认知研究的讨论（PDF 标注 Dec3），未给出待验证的新模型或 Agent 学习算法。",
    "building-resilient-machine-learning-based-systems-through-uncertainty-quantification": "MLSys 原文三项 server provisioning/cluster management 等经典系统预测与 OOD fallback，非本窗口新基础模型、Agent 或生产推荐算法。",
}
DIRECT = {
    "bayesian-preference-learning-for-test-time-steerable-reward-models": ("https://openreview.net/pdf?id=hjMgNSnHgL", None),
    "lepallas-lean-assisted-formal-verification-of-tpu-pallas-kernels": ("https://storage.googleapis.com/gweb-research2023-media/pubtools/1051813.pdf", "official-lepallas.pdf"),
    "gemini-robotics-2-safety-evaluations": ("https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-2-Safety.pdf", "official-robotics-safety.pdf"),
    "steering-reasoning-and-tool-use-in-black-box-llms-with-learned-prompting-policies": ("https://aclanthology.org/2026.realm-1.77.pdf", "official-compass.pdf"),
    "rlboost-harvesting-preemptible-resources-for-cost-efficient-reinforcement-learning-on-llms": ("https://www.usenix.org/system/files/nsdi26-wu-yongji.pdf", "official-rlboost.pdf"),
    "why-agentic-coding-feels-more-draining-than-manual-coding": ("https://storage.googleapis.com/gweb-research2023-media/pubtools/1051914.pdf", "official-draining.pdf"),
    "building-resilient-machine-learning-based-systems-through-uncertainty-quantification": ("https://proceedings.mlsys.org/paper_files/paper/2026/file/96aca14d6c4dcd3adf54bc2c5ad7f138-Paper-Conference.pdf", "official-mlsys-resilient.pdf"),
}
BLOG_SCOPE = {
    "a-game-you-cannot-win-unless-you-have-a-quantum-computer": "量子计算物理主题。",
    "asking-bold-questions-accelerating-breakthroughs": "年度研究回顾，相关论文链接仅作历史/已有题名召回。",
    "bringing-climate-risk-into-focus-with-genfocal": "气候风险建模的专题产品报告。",
    "building-planetary-resilience-against-disease-outbreaks": "公共健康疾病预警专题。",
    "global-models-local-rivers-our-flood-forecasting-pilot-with-the-wmo": "WMO 洪水预测应用试点。",
    "how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini": "Duplex/Gemini 产品调用能力介绍，未附独立新原始算法实验。",
    "introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers": "MedGemma 医疗专域模型发布，非本次一般模型/Agent 选题。",
    "interpreting-mass-spectra-with-google-antigravity": "质谱分子解析 skill 产品工作流，化学专域。",
    "exploring-ai-assisted-privacy-vulnerability-discovery": "Meta 工程安全发现流程博客；没有新的固定论文声明。",
    "a-framework-for-anonymizing-unstructured-data": "Meta 隐私去身份工程流程；链接的参考论文与新算法实证分开。",
}
BLOG_KNOWN = {
    "advancing-science-engineering-with-antigravitys-teamwork-feature": (["2609.15983", "2606.03303"], "Stellar Colosseum / LEAP 的已有记录"),
    "finding-faster-quantum-algorithms-with-agents-and-formal-verification": (["2611.09822"], "verified-quantum-wiki"),
    "scientific-data-curation-citation-verification-with-google-antigravity": ([], "agent-research:scientific-dataset-curation / citation-antigravity"),
    "commitment-tuning-training-reasoning-models-without-annotated-rationales": (["2604.25907"], "post-training:commitment-tuning"),
    "supercharging-transformer-residual-connections": (["2502.06785"], "foundation-models:deep-cross-attention"),
    "verifiable-social-reasoning-for-llm-assistants": (["2609.17496"], "已有原始社交推理研究"),
}
REPO_EXACT = {
    "facebookresearch/ArtRL": "2612.21970", "facebookresearch/DeFormer": "2612.27220",
    "facebookresearch/FLEx": "2612.21487", "facebookresearch/GazeWAM": "2612.06653",
    "facebookresearch/JEP-AV": "2611.37579", "facebookresearch/Mini-Frontier-Lab": "2612.17333",
    "facebookresearch/fuxi": "2612.09674", "facebookresearch/grog3d": "2612.16782",
    "facebookresearch/hace": "2610.16078", "facebookresearch/laxe": "2612.17745",
    "facebookresearch/leanified-hoare-logic": "2612.19763", "facebookresearch/loopmap": "2612.10865",
    "facebookresearch/r2r": "2612.25124", "facebookresearch/surround": "2612.22924",
    "facebookresearch/universal-brain": "official:meta-universal-brain-model",
    "facebookresearch/sixthview_benchmark": "2611.23891",
    "google-deepmind/MultiVerse": "2611.37957", "google-deepmind/arrow": "2612.01686",
    "google-deepmind/disco": "2611.27104", "google-deepmind/efficient_evals": "2603.02029",
    "google-deepmind/formal-quantum-computation": "2611.09822", "google-deepmind/seese3": "2607.14228",
    "google-research/dream-folding-bench": "2612.05675",
    "google-research/in-context-data-valuation": "2607.22766",
    "google-research/symmetric-q-stability-lean": "2612.11578",
    "google-research/x-as-policies": "2611.34778",
}
REPO_KNOWN = {
    "facebookresearch/agentbox": ("2603.26499", "AIRA 2 旧文的部分基础设施，README 仍处施工状态。"),
    "facebookresearch/proofevolve": ("2608.26334", "已有 ProofEvolve 历史补录。"),
    "facebookresearch/rlr_scale4d": ("2611.35119", "已有 Scale4D 原始报告与成本终态；README 明示权重/代码发布仍在法务审核。"),
}
REPO_EXCEPTIONS = {
    "facebookresearch/Omnistream": "OmniStream 的 README 指向 Learning Transferable Interaction Capabilities in Omni-modal LLMs，当前题名 arXiv 检索未解析固定论文。",
    "facebookresearch/biollm": "BioLLM README 是公开数据 reference implementation，未附固定原始论文身份/首次公开日期。",
    "facebookresearch/compression_bench": "真实压缩程序 Agent benchmark README 可取，但未附固定研究论文/初次发表日期。",
    "facebookresearch/sara": "SARA/Lenz 优化代理 README 可取，未附精确论文身份/首发表。",
    "google-deepmind/liveav_bench": "LiveAV-Bench README 描述实时视频语音评测，固定文稿身份/首次公开日期未解析。",
    "google-research/wocr": "WOCR 63语种 OCR benchmark，README citation 明示 arXiv link to be added；WMT24++ 是另一个数据集引用。",
}
REPO_SPECIAL_SCOPE = {
    "facebookresearch/brain-perception-decoder": "脑 fMRI 解码的神经科学专题，README 介绍重建视频/声音/语言；未作为新通用 Agent/基础模型论文登记。",
    "facebookresearch/ProvenChance": "Lean 概率算法/数值误差证明库，非模型训练论文。",
    "facebookresearch/code-proof": "Lean C 程序正确性证明工具源。",
    "facebookresearch/lean-compcert": "CompCert 形式语义与编译器证明移植。",
    "facebookresearch/proofcert": "C/Lean 证明工具。",
    "facebookresearch/prism": "POSIX 文件系统基准与旧参考研究，非新模型论文。",
    "google-deepmind/extract_frag_trees": "SIRIUS 质谱碎片树导出工具。",
    "google-deepmind/formal-papers": "Lean 数学/CS 论文形式化集合基础设施。",
    "google-deepmind/robotics-antigravity-plugin": "Antigravity 机器人开发 skill/plugin 工具，未附独立新论文。",
}


def captures():
    original = read(CACHE / "priority-audit/priority-source-captures.json")
    extra = read(P / "supplement.json")
    pages = original["pages"] + extra["pages"] + read(P / "late-pagination.json") + read(P / "deepmind-pagination.json")
    details = (original["added_details"] + read(P / "official-delta-details.json") + read(P / "google-late-details.json")
               + read(P / "meta-extra-details.json") + read(P / "deepmind-extra-details.json"))
    events = original["repository_events"] + extra["repository_events"]
    return pages, details, events


def main():
    register = {r["id"]: r for r in read(AUDIT / "paper-register.json")["papers"]}
    meta = {r["id"]: r for r in read(CACHE / "frozen-inventory.json")["records"]}
    manifest = read(ROOT / "docs/research-manifest.json")["papers"]
    catalog_ids = {i for m in manifest for i in ARXIV.findall(m.get("paper_url", ""))}
    pages, details, events = captures()
    grouped = {org: {"pages": [], "records": [], "directory_exceptions": [], "repository_queries": []}
               for org in ORG_NAMES.values()}
    searched = P.parent / "google-final-title.xml"
    older_searched = P.parent / "older-directory-title.xml"
    exact_title_metadata = {a.arxiv_id.split("v")[0]: a for f in (searched, older_searched) for a in parse_arxiv_feed(f.read_bytes())}
    resolution_search = digest(searched)
    late_title_queries = {
        "disinfoinject-a-paired-diagnostic-study-of-evidence-poisoning-and-indirect-prompt-injection-in-fact-verification",
        "a-framework-for-product-detection-and-context-aware-generative-ad-creation-in-broadcast-and-ott",
    }
    for row in pages:
        url = row["url"]
        org = "Google DeepMind" if "deepmind.google" in url else "Meta" if "meta.com" in url or "facebook.com" in url else "Google"
        grouped[org]["pages"].append(receipt(row))
        if not row.get("parse_complete"):
            base = base_record(org, row, "Official publication entry")
            grouped[org]["directory_exceptions"].append(exception(base, "官网入口未返回可解析目录；替代目录已单独读取。",
                [receipt(row)], "document_unavailable"))
    # Two Meta additional pages were read, but next page remains exposed and
    # the results are relevance-mixed with old material rather than date-filtered.
    meta_pages = [r for r in pages if "ai.meta.com/results/?" in r["url"]]
    last_meta = next(r for r in meta_pages if r["url"].endswith("page=8"))
    grouped["Meta"]["directory_exceptions"].append(exception(
        base_record("Meta", last_meta, "Meta alternate publication directory beyond page eight"),
        "实际八页共192条不同目录链接，扩展两页详情均为历史记录；仍可见下一页且结果无可靠日期筛选，无法证明全 Meta 当期目录穷尽。",
        [receipt(last_meta) | {"visible_next_link": "https://ai.meta.com/results/?page=9&content_types%5B0%5D=publication"}],
        "pagination_unproven"))
    direct_alt = next(r for r in pages if r["url"] == "https://research.facebook.com/publications/")
    grouped["Meta"]["directory_exceptions"].append(exception(base_record("Meta", direct_alt, "Meta research archive year filter"),
        "替代归档首页可读取，但默认旧年份，不能证明 2026 年完整过滤。", [receipt(direct_alt)], "pagination_unproven"))
    seen_details = set()
    for row in details:
        url = row["url"]
        if url in seen_details:
            continue
        seen_details.add(url)
        org = "Google DeepMind" if "deepmind.google" in url else "Meta" if "meta.com" in url or "facebook.com" in url or "engineering.fb.com" in url else "Google"
        slug = url.rstrip("/").rsplit("/", 1)[-1]
        title, text, ids, day = parse_detail(row)
        base = base_record(org, row, title or slug)
        if slug in DIRECT:
            direct, name = DIRECT[slug]
            base["direct_source_receipt"] = {"url": direct, "status": "captured", "sha256": digest(P/name),
                "bytes": (P/name).stat().st_size} if name and (P/name).exists() else {"url": direct, "status": "unavailable", "http_status": 403}
        if not row.get("parse_complete"):
            value = exception(base, "固定官方年份入口/详情未取得可读内容。", [receipt(row)], "document_unavailable")
        elif slug in GOOGLE_EXACT and GOOGLE_EXACT[slug] in register:
            value = primary_record(base | {"identity_evidence": "official title matched fixed arXiv identity"}, GOOGLE_EXACT[slug], register)
        elif slug in BLOG_KNOWN:
            linked, record = BLOG_KNOWN[slug]
            value = known(base, "已对照正式目录或历史终态，官方博客不重复计新论文。", linked, record)
        elif slug in BLOG_SCOPE:
            value = out(base, BLOG_SCOPE[slug])
        elif slug in DISPLAY_SCOPE:
            value = out(base, DISPLAY_SCOPE[slug])
        elif slug == "gemini-robotics-2-brings-whole-body-intelligence-to-robots":
            blog = read(P / "robotics-blog.json")
            _, _, _, actual_day = parse_detail(blog)
            value = historic(base | {"linked_product_receipt": receipt(blog)}, "官方产品公告的时间在本窗口前。", date=actual_day, source=blog["url"]) if actual_day and actual_day < START else out(base, "产品公告而非独立新论文。")
        elif slug in {"gemini-robotics-2-safety-evaluations", "steering-reasoning-and-tool-use-in-black-box-llms-with-learned-prompting-policies", "rlboost-harvesting-preemptible-resources-for-cost-efficient-reinforcement-learning-on-llms"}:
            actual_day = {"gemini-robotics-2-safety-evaluations": "2026-07-29",
                          "steering-reasoning-and-tool-use-in-black-box-llms-with-learned-prompting-policies": "2026-10-29",
                          "rlboost-harvesting-preemptible-resources-for-cost-efficient-reinforcement-learning-on-llms": "2026-05-04"}[slug]
            value = historic(base, "原始官方 PDF 首页的报告日期/会议出版期早于窗口；目录出现不代表新的首发。",
                             date=actual_day, source=DIRECT[slug][0])
        elif "/pubs/" in url and slug in GOOGLE_EXACT:
            identity = GOOGLE_EXACT[slug]
            if identity in catalog_ids:
                value = known(base, "固定题名对应既有目录条目。", [identity])
            elif identity in exact_title_metadata and exact_title_metadata[identity].updated[:10] < START:
                exact = exact_title_metadata[identity]
                value = historic(base, "官方题名精确 arXiv 查询为窗口前原稿及已观察更新。",
                                 ids=[identity], date=exact.updated[:10], source=exact.url)
                value["exact_title_metadata_search"] = {"sha256": digest(searched if identity == "2602.08819" else older_searched)}
            elif identity[:4] < "2611":
                value = historic(base, "官方题名精确 arXiv 查询为窗口前原稿。", ids=[identity])
            else:
                value = exception(base, "原始文稿身份需要进一步核对。", [receipt(row)])
        elif "/pubs/" in url and slug == "beyond-grpo-and-on-policy-distillation-an-empirical-sparse-to-dense-reward-principle-for-language-model-post-training":
            value = known(base, "官方 ACL 论文链接与已有 sparse-to-dense-reward-principle 的原始题名吻合。", ["2605.12483"], "post-training:sparse-to-dense-reward-principle")
        elif day and day < START and not any(i in register and register[i]["status"] != "known" and
                                             any(r.get("fulltext_review_completed") for r in register[i].get("reviews", [])) for i in ids):
            value = historic(base, "官网详情明示窗口前日期；仅关闭本窗口身份/日期范围。", ids=ids, date=day)
        elif ids and ("/pubs/" in url or re.search(r"/research/publications/\d+/?$", url)):
            current = [i for i in ids if i in register]
            if current:
                value = primary_record(base, current[0], register)
            elif any(i in catalog_ids for i in ids):
                value = known(base, "官方链接对应既有目录方法/资料。", ids)
            elif all(i[:4] < "2611" for i in ids):
                value = historic(base, "官方链接精确 arXiv 编号在窗口前，目录发现日与首次公开日期分开。", ids=ids)
            elif all(i in meta and meta[i]["routing"] == "outside_window_date_screen" for i in ids):
                latest = max(meta[i]["metadata"]["updated"][:10] for i in ids)
                if latest >= START:
                    value = exception(base, "固定元数据窗口边界有差异，保留具体身份日期。", [receipt(row)])
                else:
                    value = historic(base, "已有精确原始元数据表明日期在窗口前。", ids=ids, date=latest)
            elif slug == "camera3r-feed-forward-3d-reconstruction-from-heterogeneous-camera-models":
                exact = next(i for i in read(CACHE / "exact-official-metadata.json")["papers"] if i["arxiv_id"].split("v")[0] == "2611.13453")
                value = historic(base, "原始 arXiv 版本早于 11 月16日；官网刊载年不当作当期首发。",
                                 ids=ids, date=exact["published"][:10], source=exact["url"])
            else:
                value = exception(base, "原始论文身份/当期日期尚未可靠对齐。", [receipt(row)])
        elif day and day < START:
            value = historic(base, "官方发布时间在窗口前。", ids=ids, date=day)
        elif slug == "unbundling-multimodal-vision-encoding":
            value = known(base, "既有 unbundling-vision 论文与作者材料。", ["2611.17334"], "foundation-models:unbundling-vision")
        else:
            # In the official details, a year alone and a title/abstract without
            # a stable primary document do not establish a release date or method.
            attempts = [receipt(row)]
            if slug in late_title_queries:
                attempts.append({"type": "bounded_title_resolution", "artifact_sha256": resolution_search, "result": "no exact matching paper in returned feed"})
            elif slug == "from-prompt-to-probe-left-shifting-soc-debug-with-generative-ai":
                attempts.append({"type": "bounded_title_resolution", "artifact_sha256": digest(older_searched), "result": "no exact matching paper in returned feed"})
            value = exception(base, "可读官网详情，但缺可核的精确当期发表日期/完整文稿身份；保留来源例外。", attempts)
        if value["review_status"] == "historical" and not value.get("date_evidence") and not value.get("arxiv_ids"):
            raise ValueError("missing historical evidence")
        if day:
            value["observed_source_published"] = day
        grouped[org]["records"].append(value)

    repo_details = {r["repository"]: r for r in read(P / "repository-details.json")["rows"]}
    repositories = {}
    for event in events:
        org = ORG_NAMES[event["organization"]]
        grouped[org]["repository_queries"].append({k: v for k, v in event.items() if k != "items"} |
                                                   {"page_items": len(event["items"])})
        for item in event["items"]:
            key = item["full_name"]
            record = repositories.setdefault(key, item | {"events": []})
            record["events"].append(event["event"])
    if len(repositories) != 312 or any(e["incomplete_results"] for e in events):
        raise ValueError("repository event reconciliation incomplete")
    title_searches = {k: {"sha256": digest(P.parent / f"extra-title-{k}.xml"), "result": "title search captured",
                           "returned_entries": len(parse_arxiv_feed((P.parent / f"extra-title-{k}.xml").read_bytes()))}
        for k in ("omnistream", "biollm", "liveav", "compression", "sara", "wocr", "universalbrain")}
    for name, row in sorted(repositories.items()):
        org = ORG_NAMES[name.split("/")[0]]
        detail = repo_details.get(name)
        base = {"organization": org, "url": row["html_url"], "title": name,
                "scope_triage_completed": True, "counts_as_accepted": False, "automatic_retry": False,
                "automatic_implementation_queue": False, "repository_event": {k: row[k] for k in (
                    "full_name", "description", "created_at", "pushed_at", "events")},
                "repository_readme_receipt": detail}
        if detail and detail.get("capture") and digest(ROOT / detail["capture"]) != detail["sha256"]:
            raise ValueError("author README changed: " + name)
        if name in REPO_EXACT:
            identity = REPO_EXACT[name]
            value = primary_record(base, identity, register)
            if name == "facebookresearch/JEP-AV":
                value["reason"] += " 仓库 README 仍为 Coming Soon，未宣称公开方法源码已释出。"
        elif name in REPO_KNOWN:
            identity, reason = REPO_KNOWN[name]
            value = known(base, reason, [identity])
        elif name in REPO_EXCEPTIONS:
            reason = REPO_EXCEPTIONS[name]
            key = {"Omnistream": "omnistream", "compression_bench": "compression", "liveav_bench": "liveav"}.get(name.split("/")[1], name.split("/")[1])
            attempts = [detail or row]
            if key in title_searches:
                attempts.append(title_searches[key])
            value = exception(base, reason, attempts)
        elif name.endswith("-replay") or name in {"facebookresearch/agent-write-then-execute", "facebookresearch/mcp-tool-authorization"}:
            value = out(base, "固定 README 描述记录产物/汇总重放或防御回归，未声明新的可独立验收论文算法或完整实验。")
        elif "formal-papers-" in name:
            value = out(base, "按年份聚合的历史数学/CS形式化材料，不把新建集合或 push 当成新论文。")
        elif name in REPO_SPECIAL_SCOPE:
            value = out(base, REPO_SPECIAL_SCOPE[name])
        elif "created" in row["events"]:
            # Unknown relevant new repositories must survive the triage as exceptions.
            value = exception(base, "新建作者组织仓库的说明未对齐到可核的精确新研究论文身份/日期。",
                              [detail or row])
        else:
            value = out(base, "观察到既有仓库 push。已保留事件及相关 README 检索范围；本条未建立新增论文或独立机制释放依据。")
        grouped[org]["records"].append(value)
    delta = read(P / "full-directory-deltas.json")
    meta_current = {l for r in meta_pages for l in r["links"] if re.fullmatch(r"/research/publications/[^/?]+/", l)}
    meta_previous = {l for file in (ROOT / ".cache/nov15-closure/meta").glob("publications-page-*.html")
                     for l in parsed_capture_fields(file.read_bytes())["links"] if re.fullmatch(r"/research/publications/[^/?]+/", l)}
    delta["meta"] = {"baseline": sorted(meta_previous), "current": sorted(meta_current),
                     "added": sorted(meta_current-meta_previous), "unobserved": sorted(meta_previous-meta_current)}
    for slug, org in (("google", "Google"), ("deepmind", "Google DeepMind"), ("meta", "Meta")):
        group = grouped[org]
        records = group["records"]
        if len({r["url"] for r in records}) != len(records):
            raise ValueError("duplicate source record: " + org)
        source = {"schema_version": 1, "organization": org, "window": WINDOW, "checked_on": DAY,
          "scope": "Actual finite official publication-page comparison and repository events; unchanged directory identities retain earlier scope, while new detail pages and selected README sources have explicit decisions.",
          "all_sources_exhaustive": False, "expected_records": len(records), "expected_pages": len(group["pages"]),
          "directory_inventory": delta[slug], **group,
          "counts": dict(Counter(r["review_status"] for r in records)),
          "limitations": ["Old URLs absent from the observed set do not establish withdrawal.",
                          "Directory or repository event dates are distinct from original paper publication.",
                          "Repository title, citation and provider comparisons do not by themselves establish paper identity or authorship.",
                          "Only explicit fixed primary-source or existing records support reviewed/known methods."]}
        filename = "google-deepmind" if slug == "deepmind" else slug
        write(AUDIT / f"{filename}-source-review.json", source)
        print(org, len(records), len(group["pages"]), source["counts"], len(group["directory_exceptions"]))


if __name__ == "__main__":
    main()
