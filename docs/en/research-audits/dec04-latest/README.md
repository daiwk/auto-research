# December 4, 2026: recent papers and official release review

<!-- source-sha256: 03368c71290823624af79630a13e83b48e36fb597a998fcdb352c6007ebc7c74 -->

[简体中文](../../../research-audits/dec04-latest/README.md)

This intake contains **10 papers: seven CPU L1 mechanism components and three literature-only records**. Google/Meta official sources were prioritized; fixed author bylines, not work-ownership groups, determine affiliations. Two new Meta repositories remain unreleased candidates and are source observations, not invented papers. X-Harness is a November paper with a new code event, not a new December first publication.

## Delivered scope

| Paper | Local delivery | Limit |
| --- | --- | --- |
| [Unwrite](../../../foundation-models/2612.04321-unwrite/README-en.md) | Counterfactual recurrent-state tracking, low-rank compression and deletion using the same supplied forward | Small-array recurrent model, not checkpoint unlearning |
| [RankCert](../../../agent-research/2612.04061-rankcert/README-en.md) | Audit intervals, floors/ceilings, partial orders, fixed betting and e-BH | Does not authenticate audit, contamination or independence assumptions; no agent rerun |
| [Trait-selection decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README-en.md) | Independent-readout, true score-gradient single-SGD-step decomposition | Not AdamW/GRPO or a complete RL campaign |
| [CrossIRT](../../../agent-research/2612.04148-crossirt/README-en.md) | Target-masked LOMO/LOFO, fixed ridge and author-scored-panel reanalysis | Fixed 48×7 records; repeated seeds are not independent agent trials |
| [REAL](../../../recommendation-components/2612.03806-real-labeling/README-en.md) | Industry confusion-cell selection and validated-patch subset bookkeeping | No LLM/KB/rule generation; H→11H data-volume confounding retained |
| [Moira](../../../recommendation-components/2612.00834-moira/README-en.md) | Gating, per-token projections, prefixes/sampling and QPS capacity arithmetic | No complete PFFN, model training or tiered service |
| [RADA](../../../recommendation-components/2612.01571-rada/README-en.md) | Constraint coefficients, shadow scores, post-batch dual/AMSGrad and debt correction | Supplied predictions, not a production policy or causal OPE |
| [Gemini 4 Audio](../../../multimodal-models/google-deepmind-20261202-gemini-4-audio/README-en.md) | Formal model card and two evaluation-report reviews | Literature only; no invented generic scorer/API evaluation |
| [X-Harness](../../../agent-research/2611.34778-x-harness/README-en.md) | Fixed paper and new official code-event verification | Literature only; no robotics/VLM experiments |
| [51job multitask matching](../../../recommendation-components/2612.04106-job-person-multitask/README-en.md) | Multitask post-training and production-evidence review | Literature only; nonsignificant global effects and posthoc limitations retained |

Original figures retain their sources, complete captions and visual checks. Ten Chinese/English write-ups, 40 individually reviewed bilingual questions and ten same-topic bilingual deep updates are synchronized. **All high-cost full campaigns are terminally not reproduced, review DONE**; no automatic retry/implementation queue or Evolve promotion.

## Execution evidence

[Frozen sources and portable Git proof](../../../research-audits/dec04-latest/frozen-sources.json) bind 13 execution files at commit `0520159e2af04a547fd293ee403cb61e87bcb5a7`. [Actual CPU output](../../../research-audits/dec04-latest/raw-cpu.json) covers seven components×seeds42/43/44 in 1.6022357079 seconds. This is whole-batch small-operator diagnostic time, not per-method/model/production latency. Each component's `metrics/component-cpu-seeds42-44.json` retains per-seed output and source/raw fingerprints. Six components use synthetic controls; CrossIRT reanalyzes fixed author-scored artifacts, not synthetic benchmarks or fresh agent capability.

Only about 22,943 bytes of public scored CSVs and small primary-source materials were downloaded. There were no model-weight/training-data downloads, paid API calls, new CUDA paths, GPU runs or GPU receipts. CPU arithmetic is not advertised as A100/A30 validation. A symbolic `HEAD` argument was rejected before execution, as recorded in [attempts](../../../research-audits/dec04-latest/execution-attempts.json); it produced no experimental artifact.

## Recall coverage and unresolved scope

[Metadata index](../../../research-audits/dec04-latest/metadata-index.json), [announcement-source status](../../../research-audits/dec04-latest/announcement-index.json) and [coverage](../../../research-audits/dec04-latest/source-coverage.json) separate transport from method review. Successful official API pagination captured 3,839 identities, but the feed reports a submitted-date filter rather than the requested updated-date filter. **Older-paper revision coverage is not verified.** Nine category `/new` requests returned HTTP400: an unavailable source, not a successful empty inventory. Prior successful inventories and the December2 failed snapshot remain intact; prior identities are not reclassified as withdrawn, rejected or pending-delivery backlog.

3,839 counts recalled identities, not new publications, reviewed methods or work to implement. Only the ten selected items close here. The latest observed publication/update is December2, without inferring zero papers on December3–4. **The review watermark remains November15, with a November27 overlap floor for the next scan**; all-source exhaustiveness is not claimed.

Full-text production evidence and exclusion controls are in [industrial-primary-review.json](../../../research-audits/dec04-latest/industrial-primary-review.json). Google/Meta official-source observations and exceptions are in `google-primary-review.json` and `meta-primary-review.json`. Abstract A/B wording and keyword matches alone are insufficient. Nonsignificant 51job global results still constitute production evidence, not positive gains.

## Local verification

```bash
PYTHONPATH=src python scripts/curate_dec04_latest_evidence.py --check
PYTHONPATH=src python -m pytest tests/test_dec04_delivery.py
```

`integrate_dec04_learning.py` is an already-executed append-once integrator; do not rerun it. Existing execution receipts cannot certify modified frozen sources. Final CI status comes from actual PR checks; local success or pending-at-commit status is not remote success.
