<!-- source-sha256: fe0b4086d7150b9e09df9eb5ea30f7d06f87f89ef76dd65adce9b681bf806412 -->
# UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v3](https://arxiv.org/abs/2612.34300v3) · [PDF v3](https://arxiv.org/pdf/2612.34300v3) |
| Institution | Mingming Ha · Kuaishou Technology |
| Original publication date · first announcement · revision if applicable | 2026-12-21 08:40:20 UTC (arXiv v1) · 2026-12-22 · v3 2026-12-24T07:40:04Z |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `unimixer-v2` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

UniMixer-V2 alternates token-specific channel mixing and channel-specific token mixing. The sequence variant reads raw history at each layer. The UI variant reuses user computation by preventing user states from reading candidates.

~~~mermaid
flowchart LR
    A["Feature tokens"] --> B["Local mixing"] --> C["Global and history"] --> D["Score"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 1 of the paper](https://arxiv.org/pdf/2612.34300v3#page=1). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 7–8 use one local matrix per token and a global matrix per channel. BallNorm divides each vector by the larger of one and its norm. Equation 17 normalizes concatenated mixing and attention weights before applying them to hidden and history values.

### Offline and online results

Table 3 gives retention AUC of 0.751121 for UniMixer and 0.754199 for four-layer nUniMixer. Section 7.5 reports 4.775% more D1–D30 cumulative active days over UniMixer in a nine-day experiment and 0.063% higher DAU over TokenMixer-Large in ten days. Push inference cost grew 9%. Both variants reached full traffic.

## Local reproduction and limits

This source review includes no local training or inference path.

## Comparison

HSTU uses causal pointwise aggregation. UniMixer-V2 ties local matrices to tokens and global ones to channels, then reads history in its sequence variant. User-side reuse also requires checking information flow.

## Full experiment

Sections 7.1–7.5 use 16 GPUs on public datasets and 40 for industry training. The private ad and push logs exceed 700M and 800M rows respectively. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
