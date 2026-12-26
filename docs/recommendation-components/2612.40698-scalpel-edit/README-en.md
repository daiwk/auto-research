<!-- source-sha256: ba66c7dc10dbce5212cb9639caeb78507d5b8922cab3514efee4ae21111af28d -->
# The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.40698v1) · [PDF v1](https://arxiv.org/pdf/2612.40698v1) |
| Institution | Ganglin Bao · Tencent Yuanbao Team |
| Original publication date · first announcement · revision if applicable | 2026-12-24 09:59:17 UTC (arXiv v1) · 2026-12-25 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `scalpel-edit` · CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/scalpel_edit.py` · `tests/test_dec26_scalpel.py` |

## Paper summary

Vertical search needs wider score gaps between differently graded documents while preserving relative scores on general queries. With final features fixed, a scoring-head edit is a linear fit.

~~~mermaid
flowchart LR
    A["Target gaps"] --> B["Centered references"] --> C["Ridge system"] --> D["Head update"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from [page 4 of the paper](https://arxiv.org/pdf/2612.40698v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 2 and 4 and Appendix A use a shortfall of max(0, min(grade gap, 2) − base gap). Scale by feature RMS and weight the two source means 4 to 1. Center references per query and penalize their drift in the ridge system.

### Offline and online results

Table 1 reports Vertical 1 PNR moving from 3.3069 to 3.4690 on random target queries and from 4.3980 to 4.3820 on general ones. In the separate two-week 5% versus 5% live test in Table 3, expert GSB rose 14.4% and bad cases fell 18.2% relative to control. This does not isolate the head.

## Local reproduction and limits

fit_head_edit returns the standalone Vertical 1 head update. Two target pairs and seven references check protection and invariance to query-specific shifts. Final-block FFN and attention edits and checkpoint export are excluded.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.scalpel_edit import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `base_gap` | -0.4 | -0.4 | -0.4 |
| `edited_gap` | 0.794258 | 0.473102 | 0.764497 |
| `protected_squared_distortion` | 1.4462 | 2.08194 | 1.53753 |
| `unprotected_squared_distortion` | 2.36134 | 6.51681 | 2.63611 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

AgreRank expands a single query using sparse and dense agreement. Scalpel Edit changes shared weights, so other queries can move. Test anchor drift for the former and general-query score gaps for the latter.

## Full experiment

Sections 3–5 depend on a private 1.32B ranker, 8,570 target records, reference queries, final-block edits and live traffic. The authors estimate 1.90 GPU-hours per edit. Private weights and logs are unavailable. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
