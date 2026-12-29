<!-- source-sha256: afdf12206cfb160845851995385117bb1b183e013727dfcaff597c8c8524de16 -->
# The Company You Keep: Modeling Product Context for Search Advertising Image Generation

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44931v1) · [PDF v1](https://arxiv.org/pdf/2612.44931v1) |
| Institution | Wenhong Huang · Sun Yat-sen University / JD.COM / Guangdong Provincial Key Laboratory of Information Security Technology |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 14:38:06 UTC (arXiv v1) · — |
| Author source code | [Context_Aware_Gen](https://github.com/JD-GenX/Context_Aware_Gen) · [`180b137842a0f40869e19ddcf08e151e18418c65`](https://github.com/JD-GenX/Context_Aware_Gen/commit/180b137842a0f40869e19ddcf08e151e18418c65) |
| Local adapter / key | `adapter: null` · `product-context` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

Which feature makes a product stand out depends on the surrounding offers. Historical co-displays provide product-level context for both generating ad images and comparing candidates.

~~~mermaid
flowchart LR
    A["Aggregate historical co-displays"] --> B["Extract competitive features"] --> C["Plan and render candidates"] --> D["Update planner from ranking"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 3 of the paper](https://arxiv.org/pdf/2612.44931v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

In Figure 2, CMM uses the product and four learned queries to extract competitive features. Planning CCS samples four plans. A frozen diffusion model renders them and frozen ranking CCS orders them. Equations 12–13 update the planner from standardized rank rewards.

### Offline and online results

Table 5 reports seven days of randomized JD.COM search traffic for the same 10,000 products and over one million total impressions. CTR was 9.04% versus 8.41% for CAIG, a relative lift of 7.49%. It was 8.84% without CCS-guided GRPO and 8.86% without generation-side CMM.

## Local reproduction and limits

Local review covered the fixed paper, author repository and experimental costs. No model was downloaded, context module trained, ad rendered or traffic experiment run. A rank conversion alone cannot validate the use of competitive context.

## Comparison

MAPS uses a person’s history and feedback to revise video scripts. Here the model aggregates products previously shown alongside the target to guide planning and ranking. One image can serve many requests.

## Full experiment

Page 5 lists four B200 GPUs and about 12, 10, 24 and 22 hours for the training stages, including diffusion rendering and GRPO. Context construction uses 14 days of JD.COM search logs and live validation requires search-ad traffic. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
