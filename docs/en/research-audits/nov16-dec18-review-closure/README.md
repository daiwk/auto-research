<!-- source-sha256: 189985aad3390dd2401244ebc604a611b01a7a8e6d34b702e7e5e7cd3f091f8b -->
# November 16–December 18, 2026 selection-review closeout

[简体中文](../../../research-audits/nov16-dec18-review-closure/README.md)

The unified [review watermark](../../../paper-discovery-watermark.json) advances from **November 15 to December 18, 2026**, using Shanghai calendar dates. The next overlapping scan starts on **December 17**.

The approved semantics are title/abstract selection plus protected original-source review. Each registered identity has a window disposition and all accepted affordable components have execution evidence. Method-wide and source-wide exhaustiveness remain bounded.

## Reconciliation

| Partition | Count |
| --- | ---: |
| Unique recalled arXiv identities | 11,824 |
| Outside-window date screening | 2,714 |
| Registered arXiv identities | 9,110 |
| Independent non-arXiv official manuscript | 1 |
| Total registered identities | **9,111** |
| Window-only P2 selection | 7,820 |
| Inherited terminal at the same observed version | 176 |
| Protected original-source selection closeouts | 891 |
| Review-only high-cost campaigns | 94 |
| Unavailable original/private resources | 37 |
| Production-gate or research-scope decisions | 58 |
| Accepted and implemented affordable components | **27** |
| Unavailable fixed-revision exceptions | 8 |

Of the 1,114 protected arXiv identities, 1,106 manuscripts were captured and parsed with source, section, byline, table and experimental-evidence indexes. There are 276 paper-specific directed review notes and 27 selected-component decisions. The remaining captured sources received bounded source-based selection screening. Eight genuinely unavailable fixed versions preserve retrieval attempts and reopen when new evidence becomes available. The Meta Universal Brain Model has an independently pinned author PDF; its original public release date is unverified and its reported training scale closes the campaign on cost grounds.

[Register](../../../research-audits/nov16-dec18-review-closure/paper-register.json) · [Metadata](../../../research-audits/nov16-dec18-review-closure/input-index.json) · [Outside-window dates](../../../research-audits/nov16-dec18-review-closure/outside-window.json) · [P2 evidence](../../../research-audits/nov16-dec18-review-closure/p2-selection-screen.json) · [Protected decisions](../../../research-audits/nov16-dec18-review-closure/protected-primary-reviews.json) · [Directed notes](../../../research-audits/nov16-dec18-review-closure/manual-source-decisions.json) · [Primary-source receipts](../../../research-audits/nov16-dec18-review-closure/protected-source-receipts.json) · [Independent official paper](../../../research-audits/nov16-dec18-review-closure/official-primary-review.json).

## Retrieval and official source coverage

- The actual [November 25](https://github.com/daiwk/auto-research/actions/runs/45589174432), [December 5](https://github.com/daiwk/auto-research/actions/runs/47460583484) and [December 18](https://github.com/daiwk/auto-research/actions/runs/50200302487) captures cover four research tracks and two recall modes, comprising 24 exhausted captures without capped, failed or cache-fallback queries. Their union contains 11,670 arXiv identities, and bounded independent sources add 154. Coverage includes the November 14 overlap. The last date means the observed December 18 announcement, metadata and official-source captures. Later announcements, new revisions and the Atom feed's older-update limitation require continued overlap.
- Google Research had 48 actual directory pages and 709 distinct detail URLs, with 62 observations newly present against 663 prior URLs and 16 prior URLs unobserved. All 34 additional links from the last three pages were read. Six arXiv identities were added and two P2 candidates reopened through original-source review. [Google source review](../../../research-audits/nov16-dec18-review-closure/google-source-review.json).
- Google's DeepMind selected directory had 10 actual pages and 271 distinct detail URLs; seven were newly observed against the earlier 266, and two prior URLs were unobserved. DeepMind’s author repository also resolved the in-window 4RROW paper. [DeepMind source review](../../../research-audits/nov16-dec18-review-closure/google-deepmind-source-review.json).
- Eight Meta alternative-result pages exposed 192 distinct URLs. All 48 additional detail pages from the extended review had pre-window dates. The unavailable entry points, year filtering and continuing pagination remain explicit source limitations. Meta’s author repository separately resolved Grog3D. Eight actual repository-event response pages for the three official GitHub organizations contain 312 unique repositories; 119 relevant READMEs were captured.
- The [22 archived exceptions](../../../research-audits/nov16-dec18-review-closure/exception-archive.json) include eight unavailable arXiv revisions and fourteen official document, date/identity or pagination cases. BioLLM, OmniStream, LiveAV-Bench and WOCR retain source limitations. Unobserved old directory URLs provide no evidence of withdrawal.

## Affordable implementations

The 27 independent CPU L1 mechanisms include seven previously accepted but unimplemented opportunities observed at a new revision in this window. Task Operators, KV², DRIC, Selective RL, passive Shibboleth statistics, the external Shared Memory evaluator and S1-SHAP now have bounded implementations.

| Domain | Implementations |
| --- | --- |
| Recommendation and advertising (10) | ARI, BAD, RLEF, RoLGaL, GameHook, RecFormer, CURE, FiGen, GCR, DCDN |
| Post-training (4) | FLEx, First-Order In-Context Shapley, CFA, Selective RL Transfer |
| Agents (8) | StageGate-RSI, Tether, Bounded Judge CMLE, DRIC, Shibboleth, Shared Memory World, S1-SHAP, Frames |
| Foundation models (3) | Cap-and-Track, Task Operators, KV² |
| Multimodal models (2) | Fuxi, LoopMap |

[First 25 implementation scopes](../../../research-audits/nov16-dec18-review-closure/task-scope.json) · [Raw results](../../../research-audits/nov16-dec18-review-closure/raw-cpu.json) · [Frozen Git sources](../../../research-audits/nov16-dec18-review-closure/frozen-sources.json). [DCDN and Frames supplement](../../../research-audits/nov16-dec18-review-closure/supplement/task-scope.json) · [Raw results](../../../research-audits/nov16-dec18-review-closure/supplement/raw-cpu.json) · [Frozen Git sources](../../../research-audits/nov16-dec18-review-closure/supplement/frozen-sources.json).

Both execution batches use seeds 42, 43 and 44. All controls passed in 81 mechanism diagnostics; actual run time totals approximately 0.245 seconds, excluding retrieval, documentation and environment setup. There were no model or training-data downloads, real model calls, paid APIs or CUDA paths. Each paper has reviewed adjacent Chinese/English pages, an original figure or results table with provenance, CPU metrics, and four-level learning material. There are 108 bilingual questions and 27 topic deep-dive updates.

The 27 full experimental campaigns have separate cost dispositions. Full training, proprietary model matrices and private production tests exceeding the one-device or Mac budget are closed without automatic retries. RecFormer, RLEF and DCDN have original production comparisons; local results concern only the bounded mechanisms. No full model, production lift, GPU capability or Evolve promotion has been validated by these diagnostics. Classical feature-pipeline, fraud-review and unrelated application studies were assessed on their observed source scope, without inventing excessive-cost conclusions.

The [implementation reconciliation](implementation-status.md) shows 27 out of 27 accepted candidates in the catalog and zero undelivered accepted components in this window.

## History and continuation

The [prior immutable watermark](../../../research-audits/nov15-review-closure/closed-watermark-proposal.json) remains linked by SHA256 in the [new frozen state](../../../research-audits/nov16-dec18-review-closure/closed-watermark-proposal.json). Changes in version, institutional evidence, production results or user priority can reopen a selection. Source exceptions are nonblocking and date screening closes only this window's scope.
