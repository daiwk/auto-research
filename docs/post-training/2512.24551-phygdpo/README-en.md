<!-- source-sha256: d1b2a2cbf0bcdc5a70c57895a5d92a678426629c36f001f54d9d9a857052594d -->
# PhyGDPO: groupwise physical preferences with real-video winners

[简体中文](README.md)

> `review_only`, fixed v6 of a 2025 first publication. Full experiments are not reproduced for cost, review DONE. No video generation, VLM scoring, LoRA/loss fixture, metrics or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [PhyGDPO](https://arxiv.org/abs/2512.24551v6); [fixed v6](https://arxiv.org/html/2512.24551v6) |
| Institutions | First author Yuanhao Cai: Meta Superintelligence Labs / Johns Hopkins; coauthors include Meta BizAI, CUHK and Tencent Hunyuan. Title-page notes identify work done at Meta MSL |
| Original / revision | 2025-12-31 01:19:14 UTC; v6: 2026-11-29 05:46:29 UTC. README Jan 4 news and current revision are not original publication dates; no complete historical diff |
| Author code | [Open-PhyGDPO](https://github.com/caiyuanhao1998/Open-PhyGDPO), default `master`, contains PhyAugPipe/DiffSynth-Studio. Authors describe a public-data/public-code reimplementation, not the full internal Meta pipeline |
| Local adapter / key | `adapter: null`; `phygdpo`; no operator |
| Local reproduction code | None created; review only |

## Original paper summary

### Background and changes

PhyAugPipe filters physics-rich real videos with VLM reasoning and resamples action clusters by difficulty. PhyGDPO places one real-video winner against multiple generated losers, derives efficient upper bounds for a groupwise Plackett–Luce objective and weights difficulty with semantic/physical VLM scores. LoRA-SR shares a frozen backbone between reference and action modes; avoiding duplicate weights does not eliminate reference computation.

```mermaid
flowchart LR
 V[Real videos] --> F[VLM filtering and action resampling]
 F --> W[Real-video winner]
 P[Generated video group] --> L[Difficult negatives]
 W --> G[Groupwise preference bound]
 L --> G
 B[Frozen reference mode] --> G
 G --> A[Train LoRA action mode]
```

<!-- paper-figure:start -->
### Original paper figure

[![PhyGDPO Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2512.24551v6#page=3)

Fixed v6 page 3, original complete figure/caption, visually reviewed; author copyright, [provenance](assets/provenance.json). No local VLM/data pipeline execution.
Image from the [original paper](https://arxiv.org/abs/2512.24551v6); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

Eq.4 is $L=\log(1+\sum_j\exp[\beta(f_l^j-f_w)])$ with action/reference log-ratios. Eqs.6–8 apply Jensen over time and a second bound requiring $0<\alpha_j\le1$, $\gamma_j\ge1/\alpha_j$, permitting single-negative sampling. This is not the same exact objective as arbitrary independent pairwise DPO. Eq.13 uses flow-velocity error differences with physics-dependent weights. Eq.14 switches $Y=X(W+\mathbf1_{action}\alpha BA/r)^\top$. Real-video correctness is a data assumption, not independent certification of every clip's semantics or physics.

### Paper results

Table 1 VideoPhy2 overall rises 0.1288→0.1627; PhyGenBench average 0.40→0.55, without leading every material subscore. Human preference and an online demo are not production A/B tests. README adoption claims for MovieGen/Muse Video/Gemini Omni Flash are retained as author statements, not controlled-traffic evidence: fixed v6 provides no corresponding traffic/duration/lift.

## Local review

### Data and code contract

Public source inspection only. No weights, data, video generation or paid VLM calls; a generic sigmoid or matrix-switch fixture is not substituted for PhyGDPO.

### Related mechanisms

[DPO](../2305.18290-dpo/README.md) uses pairwise relative log-ratios. PhyGDPO adds group probabilities, two bounds, real-video supervision and flow errors. A binary loss alone establishes neither the data assumption nor physical generation.

### Full experiment and cost

§3 uses Wan2.1-14B, 8 H100 for six days, 10k steps, batch 8, 480×832 and LoRA rank/scale 48. One million pairs yield 135k filtered videos, then 17k prompts with multi-seed generation/VLM scoring, plus controls/ablations/I2V. Main training alone corresponds to 1152 GPU-hours by published configuration arithmetic, not local measurement. Terminal `not_reproduced_high_cost` under one A100/A30 or Mac; review DONE, no retry. The 1.3B ablation's 25.3GB figure does not establish affordable campaign cost.

### Sources

PDF SHA256: `940a98f602fa297e86b2231fd2f0ce4737315f2a05b67e88a5f21f46b37cdd7a`. Read §§2–3, Eqs.1–14, Tables 1–2, title-page affiliations and submission history. A `main` README 404 was resolved using the official default `master`, not treated as unavailable code.
