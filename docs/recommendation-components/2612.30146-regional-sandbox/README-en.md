<!-- source-sha256: f32023202eed1520c1faf27321cbd27f70d8a6f13b769e86301e9c43c959d04f -->
# Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.30146v1) · [PDF v1](https://arxiv.org/pdf/2612.30146v1) |
| Institution | Yi Wu (Google) · Klemen Kloboves (Google DeepMind) |
| Original publication date · first announcement · revision if applicable | 2026-12-18 06:38:07 UTC (arXiv v1) · 2026-12-21 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `regional-sandbox` · CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/regional_sandbox.py` · `tests/test_dec26_regional.py` |

## Paper summary

Keeping all views in one relatively isolated region preserves co-viewers of the same videos. The production architecture and features stay fixed. Online training uses the stream and offline runs reuse a materialized snapshot.

~~~mermaid
flowchart LR
    A["Watch stream"] --> B["Region and random sample"] --> C["Paired deltas"] --> D["Signs and noise"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 3 of the paper](https://arxiv.org/pdf/2612.30146v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Sections 3 and 6 compare a complete regional slice with a global sample of equal size. Directional agreement counts paired changes with matching signs of the final 12-hour AUC deltas. Pool A/A variance after centering within each window.

### Offline and online results

Figure 2 reports 24 versus 19 matching directions out of 29. Table 4 gives 0.95 versus 1.60 bps of noise. In the three-arm regional live test in §4, satisfied engagement fell about 5% for random sampling relative to production. The regional arm was described as neutral without a numerical lift.

## Local reproduction and limits

sample_streams keeps chronological order across 25 local catalogs. A local shared-view statistic counts distinct viewers. Known window offsets test pooled noise. No ranking model or scheduling agent runs.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.regional_sandbox import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `regional_share` | 0.04 | 0.04 | 0.04 |
| `regional_shared_fraction` | 1 | 1 | 1 |
| `sampled_shared_fraction` | 0.166667 | 0.0833333 | 0.0833333 |
| `aa_noise_bps` | 1 | 1 | 1 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

Effective Training Time accounts for time lost in the training pipeline. The regional sandbox also asks whether a smaller graph predicts production changes. Cross-region viewing can remove co-viewers even when every local row is kept.

## Full experiment

Sections 4–6 require private traffic, half the production accelerator fleet, six A/A runs in each of four windows and 29 paired changes. A local machine lacks the logs and live control. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
