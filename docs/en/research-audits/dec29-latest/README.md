<!-- source-sha256: 0b192cc56ca774d9bc284f8ce0704de04dc087124ae178fbdfee01723c781c58 -->
# December 29, 2026 paper intake

[简体中文](../../../research-audits/dec29-latest/README.md)

Fourteen versioned papers were selected. Eleven include CPU mechanism checks and three have reviews only. Full experiments were closed on cost grounds. The linked pages explain the assumptions for each decision.

| Paper | First arXiv submission (UTC) | Local work |
| --- | --- | --- |
| [engram-sql](../../../agent-research/2612.41935-engram-sql/README-en.md) | 2026-12-25 | Review only |
| [solar-ma](../../../agent-research/2612.41797-solar-ma/README-en.md) | 2026-12-25 | CPU L1 |
| [speedcua](../../../agent-research/2612.41976-speedcua/README-en.md) | 2026-12-25 | CPU L1 |
| [opd-signs](../../../post-training/2612.44503-opd-signs/README-en.md) | 2026-12-28 | CPU L1 |
| [sourcekv](../../../foundation-models/2612.41824-sourcekv/README-en.md) | 2026-12-25 | CPU L1 |
| [codia](../../../recommendation-components/2612.44930-codia/README-en.md) | 2026-12-28 | Review only |
| [product-context](../../../recommendation-components/2612.44931-product-context/README-en.md) | 2026-12-28 | Review only |
| [rank1-first](../../../foundation-models/2612.41879-rank1-first/README-en.md) | 2026-12-25 | CPU L1 |
| [sgbc](../../../recommendation-components/2612.44833-sgbc/README-en.md) | 2026-12-28 | CPU L1 |
| [burst-push](../../../recommendation-components/2612.44087-burst-push/README-en.md) | 2026-12-28 | CPU L1 |
| [dga](../../../post-training/2612.45238-dga/README-en.md) | 2026-12-28 | CPU L1 |
| [espot](../../../post-training/2612.44975-espot/README-en.md) | 2026-12-28 | CPU L1 |
| [kpop-combined](../../../post-training/2612.42394-kpop-combined/README-en.md) | 2026-12-25 | CPU L1 |
| [live-opd](../../../post-training/2612.42984-live-opd/README-en.md) | 2026-12-26 | CPU L1 |

## Coverage

- Three scheduled scans on December 27–29 exhausted 366 queries in 24 captures across four tracks and two modes. Publication, revision or announcement since December 17 yielded 2,618 IDs. Of these, 2,611 overlap the December 26 index. Five of seven additions appear above. Solar forecasting and cardiac MRI segmentation are outside scope. No common ID had a higher revision. One lower revision and three changed same-version hashes do not supersede earlier records.
- Four direct submission-date queries for December 25–29 UTC spanned cs.LG, cs.AI, cs.IR and cs.CL. Fourteen pages yielded 857 IDs, including seven also in scheduled data. The union contains 3,468 IDs, 857 absent from the previous index. Observed submissions extend through December 28 and scheduled announcements through December 25. Missing announcement dates are left unset. This does not establish that December 29 had no submissions.
- The official queue contains 121 distinct URLs. Its only new Google disclosure dates to October 8 and the publisher PDF was inaccessible. The 100 most recently updated repositories in each of three official organizations were checked. Meta Brain Perception Decoder retains its earlier out-of-scope decision. The public Meta directory was unavailable.
- Twenty recommendation and advertising PDFs include five overlap checks. Five report production comparisons and four specify randomized assignment. Meta measured 60% recovery below one minute in a randomized holdout. The 44% reduction in click loss is offline. CoDiA documents sampling without establishing randomized assignment. TENANT remains a high-cost overlap review.
- This targeted sample leaves protected candidates and institutional sources unverified. Unresolved entries retain prior status without an automatic implementation queue. The [global selection watermark](../../../paper-discovery-watermark.json) remains December 18 with overlap from December 17.

## Local checks

Frozen code ran 33 synthetic diagnostics across seeds 42, 43 and 44 in 5.69 seconds including imports. No model or training data downloads, paid services or CUDA were required. These checks establish no live lift, model capability or Evolve eligibility. Replay from the repository root using a fresh output path.

~~~bash
PYTHONPATH=src:scripts python scripts/run_dec29_latest_components.py --output dec29-replay.json
~~~

## Receipts

[source-coverage.json](../../../research-audits/dec29-latest/source-coverage.json) · [metadata-index.tsv](../../../research-audits/dec29-latest/metadata-index.tsv) · [arxiv-supplement.json](../../../research-audits/dec29-latest/arxiv-supplement.json) · [index-comparison.json](../../../research-audits/dec29-latest/index-comparison.json) · [official-queue.json](../../../research-audits/dec29-latest/official-queue.json) · [priority-screening.json](../../../research-audits/dec29-latest/priority-screening.json) · [recommendation-screening.json](../../../research-audits/dec29-latest/recommendation-screening.json) · [agent-screening.json](../../../research-audits/dec29-latest/agent-screening.json) · [primary-source-receipts.json](../../../research-audits/dec29-latest/primary-source-receipts.json) · [task-scope.json](../../../research-audits/dec29-latest/task-scope.json) · [review-only-decisions.json](../../../research-audits/dec29-latest/review-only-decisions.json) · [preflight.json](../../../research-audits/dec29-latest/preflight.json) · [frozen-sources.json](../../../research-audits/dec29-latest/frozen-sources.json) · [raw-cpu.json](../../../research-audits/dec29-latest/raw-cpu.json) · [verification.json](../../../research-audits/dec29-latest/verification.json)
