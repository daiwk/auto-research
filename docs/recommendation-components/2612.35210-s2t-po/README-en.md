<!-- source-sha256: a8fed6330066559edc1c67f858b50805f4e963a04f07bc0cfe3ef5c552162368 -->
# From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.35210v1) · [PDF v1](https://arxiv.org/pdf/2612.35210v1) |
| Institution | Kaifeng Guo (City University of Hong Kong) · Yu Rong (Kuaishou Technology) |
| Original publication date · first announcement · revision if applicable | 2026-12-21 16:57:39 UTC (arXiv v1) · 2026-12-22 |
| Author source code | [KDD2027-S2TPO](https://github.com/Applied-Machine-Learning-Lab/KDD2027-S2TPO) · [`7f8a378ac81e4dff6fa97ebbb8489d799f7d043c`](https://github.com/Applied-Machine-Learning-Lab/KDD2027-S2TPO/commit/7f8a378ac81e4dff6fa97ebbb8489d799f7d043c) |
| Local adapter / key | `adapter: null` · `s2t-po` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

A bootstrapped critic ensemble discounts disagreement before standardizing slate scores. Restore one semantic ID level at a time with other items fixed and distribute local credit across tokens. Serving omits the critics.

~~~mermaid
flowchart LR
    A["Slate value"] --> B["Restore ID"] --> C["Center increments"] --> D["Policy update"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 4 of the paper](https://arxiv.org/pdf/2612.35210v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 7–13 subtract a disagreement penalty from mean value. Adjacent prefix differences telescope. Add centered differences divided by a shared scale to equal shares of the slate advantage, preserving its sum. Training uses clipped ratios and KL.

### Offline and online results

Table 2 reports 2.38%, 2.82% and 3.94% higher total reward across KuaiSim settings. Table 5 compares seven days of randomized device traffic with production GRPO. Advertiser value rose 2.56% for mini-games and 9.36% for fiction readers. Both costs rose, by 0.54% and 0.62%.

## Local reproduction and limits

This source review includes no local training or inference path.

## Comparison

Sort-Gen predicts cumulative clicks and payments along generated prefixes. S2T-PO fixes other items and restores semantic ID levels to apportion slate advantage. The prefixes intervene on different objects.

## Full experiment

Table 1 and §4.2 use two 48 GB L20s, eight critics, over 322M KR-27K interactions and GPT-5.4 simulation. Full trajectories and private traffic exceed budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
