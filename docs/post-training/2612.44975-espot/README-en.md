<!-- source-sha256: c197d1daa56d239667a52f96aa1a8dcbd1efc74b4f74b479e07123b74c021072 -->
# Aligning LLMs with Human Response Distributions via Energy Score Post-Training

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44975v1) · [PDF v1](https://arxiv.org/pdf/2612.44975v1) |
| Institution | Yu-Shiou Willy Lin · Columbia University / New York University |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 15:02:17 UTC (arXiv v1) · — |
| Author source code | [espot](https://github.com/yushiouwillylin/espot) · [`0cd76d0bf49ae9221c37d7c2885836ecc3cab65e`](https://github.com/yushiouwillylin/espot/commit/0cd76d0bf49ae9221c37d7c2885836ecc3cab65e) |
| Local adapter / key | `adapter: null` · `espot` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/espot.py` · `tests/test_dec29_energy_live.py` |

## Paper summary

ESPOT targets the distribution of repeated answers to the same prompt. In the book experiment, rating-only records and complete reviews inform different components.

~~~mermaid
flowchart LR
    A["Group by book"] --> B["Rating and text panels"] --> C["Leave-one-out scores"] --> D["Normalize"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 2 of the paper](https://arxiv.org/pdf/2612.44975v1#page=2). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equation 3.4 subtracts mean distance to human responses from mean distance to other generations. Appendix B.2 uses human rating frequency minus the other same-rating count divided by G−1. Text uses Euclidean distance within each rating on unit vectors. Standardize each defined subset, mix at 0.2 and 0.8, penalize invalid responses by −10, then normalize the entire group.

### Offline and online results

Table 2 uses 64 complete reviews per training book. Continuing SFT with ESPOT lowers Qwen energy distance from 0.0368 to 0.0327 and BGE-M3 from 0.0288 to 0.0264. Human-text perplexity goes from 14.672 to 14.700. No online comparison is reported.

## Local reproduction and limits

CPU inputs are parsed ratings, normalized vectors and human panels. Population standard deviations give constant groups zero contribution. No review sampling, text encoder or GRPO training runs.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.espot import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `first_text` | 1.30734 | 1.42013 | 1.42203 |
| `rating_gap` | 0.133333 | 0.133333 | 0.133333 |
| `invalid_advantage` | -2.21647 | -2.21647 | -2.21647 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

GRPO normalizes supplied rewards against the group. ESPOT first constructs them from peers and human references, so changing a peer changes an answer’s advantage. Matching one representation cannot establish writing quality.

## Full experiment

Appendix B.2 lists 9–20 GPU-hours per run on a 48 GB A6000 or L40S, around 1,240 GPU-hours for training and 150 for evaluation. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
