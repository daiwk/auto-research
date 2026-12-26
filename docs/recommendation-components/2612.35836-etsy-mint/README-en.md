<!-- source-sha256: 2ae5a5aea8d7cb26b4edb64abe4d9c4655a5356c9f96f910440224d40d9714cd -->
# Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.35836v1) · [PDF v1](https://arxiv.org/pdf/2612.35836v1) |
| Institution | Hao Xu · Etsy Inc. |
| Original publication date · first announcement · revision if applicable | 2026-12-21 20:49:32 UTC (arXiv v1) · 2026-12-23 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `etsy-mint` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

MINT distinguishes active from new missions using category interactions in the past three months. Five behavior towers combine candidate and history categories with time gaps. Only the matching click loss is active for each impression.

~~~mermaid
flowchart LR
    A["History and time"] --> B["Weight events"] --> C["Gate click loss"] --> D["Multi-task ranking"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 3 of the paper](https://arxiv.org/pdf/2612.35836v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 1–3 use independent sigmoid weights per history event and sum weighted category and time embeddings. The active-category flag selects the click loss. Favorite, cart and purchase losses remain active.

### Offline and online results

Table 1 reports overall NDCG@10 up 2.75% on the next day. In Table 2, a seven-day user-randomized mobile HomeFeed test against production raised the shares of users with engaged clicks on active and new missions by 3.95% and 4.16%. Mean HomeFeed purchase rate rose 0.57% with a 95% interval of −4.5% to +5.6%, inconclusive.

## Local reproduction and limits

This source review includes no local training or inference path.

## Comparison

MMoE gates shared experts. The MINT category flag decides which click loss contributes. Changing a loss mask does not by itself reroute experts.

## Full experiment

Section 4.1 uses 28 days of private mobile logs, pretrained item and activity embeddings, five towers with three heads each, model selection and live traffic. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
