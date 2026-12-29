<!-- source-sha256: e74f7c30ad01f2227a01269d638633975d8f1514bd1f79baaa2e78dfdf6ba590 -->
# When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44930v1) · [PDF v1](https://arxiv.org/pdf/2612.44930v1) |
| Institution | Wenhong Huang · Sun Yat-sen University / JD.COM / Guangdong Provincial Key Laboratory of Information Security Technology |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 14:37:28 UTC (arXiv v1) · — |
| Author source code | [CoDiA](https://github.com/JD-GenX/CoDiA) · [`fb2974427a866a58658ecaa7d720f4332c95c5ba`](https://github.com/JD-GenX/CoDiA/commit/fb2974427a866a58658ecaa7d720f4332c95c5ba) |
| Local adapter / key | `adapter: null` · `codia` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

Separately optimized titles and images can repeat a selling point or send conflicting messages. CoDiA plans both and adapts the two generators using predicted click preferences over complete pairs.

~~~mermaid
flowchart LR
    A["Plan title and visual prior"] --> B["Render image by diffusion"] --> C["Rank pairs per product"] --> D["Update both policies"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 4 of the paper](https://arxiv.org/pdf/2612.44930v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Figure 2 shows the autoregressive planner producing a title and visual prior for diffusion rendering. A reward model ranks four pairs for one product. Equation 2 shares their group advantages across text and denoising steps with separate clipped updates.

### Offline and online results

Figure 4b reports a one-week trial on a randomly sampled 5% JD.COM traffic slice with over 8,500 products and 10 million impressions. CTR reached 1.441% versus 1.378% without MGRPO, a 4.6% relative lift. CTOP plus AutoPP achieved 1.376%. The paper does not specify the unit of assignment across arms.

## Local reproduction and limits

The review checked the paper and author repository revision. No joint training or live delivery ran locally. Reward normalization alone cannot validate the shared gradient path or click gains.

## Comparison

MAPS uses interactions to decide whether to revise the profile or video script. In CoDiA the reward covers a complete title and image, and the same advantage updates both policies.

## Full experiment

Page 5 reports about 2 hours for planning, 72 and 36 for the two rendering stages, 72 for the reward model and 50 for MGRPO on a B200. Joint training and JD.COM ad serving exceed the local budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
