<!-- source-sha256: 9f46e648968641472447497eabd22a9117b3501dcf766d900208413c0f11d572 -->
# December 26, 2026 paper intake

[简体中文](../../../research-audits/dec26-latest/README.md)

Five scheduled scans on December 22–26 yielded 40 captures over four tracks and two modes, exhausting 610 configured queries. The overlap includes publication, update or announcement since December 17 UTC. Keep the highest captured version per arXiv ID and union its tracks and announcement dates. Of 6,825 records, 4,282 have v1 dates on December 17–24 and 2,543 are older. The last observed announcement was December 25.

These are recall counts. The official queue spans 120 URLs, including possible duplicates and older titles. Direct access to the Meta directory was limited. Unselected candidates without a separate assessment retain their prior state. The [selection watermark](../../../paper-discovery-watermark.json) remains December 18 with overlap from December 17.

## Deliveries

| Paper | arXiv v1 | Decision |
| --- | --- | --- |
| [regional-sandbox](../../../recommendation-components/2612.30146-regional-sandbox/README-en.md) | 2026-12-18 | CPU L1 |
| [rolt-action](../../../agent-research/2612.30082-rolt-action/README-en.md) | 2026-12-18 | CPU L1 |
| [inferential-distance](../../../foundation-models/2612.33079-inferential-distance/README-en.md) | 2026-12-20 | CPU L1 |
| [ceos](../../../recommendation-components/2612.33820-ceos/README-en.md) | 2026-12-21 | CPU L1 |
| [cs-opd](../../../post-training/2612.36722-cs-opd/README-en.md) | 2026-12-21 | CPU L1 |
| [calibflow](../../../foundation-models/2612.38977-calibflow/README-en.md) | 2026-12-23 | CPU L1 |
| [loo-ridge](../../../foundation-models/2612.39656-loo-ridge/README-en.md) | 2026-12-23 | CPU L1 |
| [scalpel-edit](../../../recommendation-components/2612.40698-scalpel-edit/README-en.md) | 2026-12-24 | CPU L1 |
| [unimixer-v2](../../../recommendation-components/2612.34300-unimixer-v2/README-en.md) | 2026-12-21 | Review only |
| [s2t-po](../../../recommendation-components/2612.35210-s2t-po/README-en.md) | 2026-12-21 | Review only |
| [etsy-mint](../../../recommendation-components/2612.35836-etsy-mint/README-en.md) | 2026-12-21 | Review only |

Google Regional Sandbox and Meta RoLT appeared on December 18 and were announced on the 21st. The inferential distance paper lists a Bar-Ilan University first author and a Google collaborator. CATWILD retains its earlier cost decision. The institutional AutoHoney page predates its arXiv release. UniMixer-V2 first appeared on the 21st and was reviewed at v3 from the 24th. Six of the 13 selected recommendation PDFs report production controls. Meta DiffROS uses production ranks for offline construction without a quantified live comparison.

## Evidence boundaries

Eight CPU mechanisms ran on synthetic controls at seeds 42, 43 and 44, yielding 24 diagnostics in 3.44 seconds including imports. The results establish no production lift, capability improvement or Evolve eligibility. All 11 full campaigns are closed on cost grounds. No model weights, training data, paid APIs or CUDA were used. Three review-only entries have no automatic retry.

Replay from the repository root with an unused output path.

~~~bash
PYTHONPATH=src:scripts python scripts/run_dec26_latest_components.py --output dec26-replay.json
~~~

## Receipts

[source-coverage.json](../../../research-audits/dec26-latest/source-coverage.json) · [metadata-index.tsv](../../../research-audits/dec26-latest/metadata-index.tsv) · [official-queue.json](../../../research-audits/dec26-latest/official-queue.json) · [google-priority.json](../../../research-audits/dec26-latest/google-priority.json) · [meta-priority.json](../../../research-audits/dec26-latest/meta-priority.json) · [recommendation-screening.json](../../../research-audits/dec26-latest/recommendation-screening.json) · [primary-source-receipts.json](../../../research-audits/dec26-latest/primary-source-receipts.json) · [task-scope.json](../../../research-audits/dec26-latest/task-scope.json) · [review-only-decisions.json](../../../research-audits/dec26-latest/review-only-decisions.json) · [preflight.json](../../../research-audits/dec26-latest/preflight.json) · [frozen-sources.json](../../../research-audits/dec26-latest/frozen-sources.json) · [raw-cpu.json](../../../research-audits/dec26-latest/raw-cpu.json) · [verification.json](../../../research-audits/dec26-latest/verification.json)
