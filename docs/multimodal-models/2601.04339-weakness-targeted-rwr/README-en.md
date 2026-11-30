<!-- source-sha256: 4d3565a5e477886e82dbe3b9e480436e8312bfeca4cbd82febca0060d43a4400 -->
# Unified Text-Image Generation with Weakness-Targeted Post-Training

[简体中文](README.md)

> **Review only, not reproduced.** Full experiments are not reproduced for excessive cost; review DONE. No local loss fixture, model, metric or executable operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Original v1 date](https://arxiv.org/abs/2601.04339v1) / [Reviewed fixed v4](https://arxiv.org/pdf/2601.04339v4) |
| Organizations | FAIR at Meta SuperIntelligence Labs / University of Texas, Austin / University of Washington / UCLA; Jiahui Chen has Meta and UT Austin affiliations; work done at Meta |
| First publication | **2026-01-07 19:19:44 UTC (v1)**; the captured API reports v4 updated 2026-11-25 23:29:13 UTC, not a new first publication |
| Date discrepancy | The fixed-v4 title page says November 30, 2026; the generic abstract webpage still serves a v3 snapshot. Neither replaces the original date. Announcement date unverified. |
| Author code | No independently verified method repository found in fixed v4, the official abstract or bounded title search. BAGEL/reward-model sources are not this method's code; not found does not establish unreleased. |
| Local key / Adapter | `weakness-targeted-rwr` / `adapter: null` |
| Local reproduction-code directory | None: review-only; no reproduction-code directory or generic weighted-loss substitute created |
| Source fingerprint | v4 PDF SHA256 `306d394489697303a6851cd5c3ec0c8ad8291021a5e55bab8193fdd08e66bd76` |

## Original paper

### Motivation and changes

Fixed v4 studies offline reward-weighted regression (RWR) for BAGEL-14B. The model generates reasoning, then emits a learned `<|vision_start|>` token to trigger image generation. The prompt is not reinserted: it affects images through reasoning. Learning the switch does not change its position after `</think>`, nor generate language at every image-denoising step.

MMGW targets five failure categories: relative position, orientation, text, cardinality and structure. About 3,500 prompts each produce 100 reasoning/image samples, totaling 357,300 training samples. QwenVQAScore uses Qwen2.5-VL-7B to label prompt-image alignment. The paper executes one generation/labeling/training round, not online RL.

```mermaid
flowchart LR
 A["Manual failure examples; 70B prompt expansion"] --> B["BAGEL reasoning/image samples"]
 B --> C["7B visual reward; independent validation"]
 C --> D["Global z-score; exponential weight"]
 D --> E["Text CE and image flow loss; learned switch"]
 E --> F["Held-out benchmarks; modality/data ablations"]
```

### Original figure

[![Fixed-v4 Figure 2: MMGW failure categories](assets/paper-figure-01.png)](https://arxiv.org/pdf/2601.04339v4#page=4)

> All five examples, prompts and the complete caption are preserved. 图片来自[原论文](https://arxiv.org/pdf/2601.04339v4)，版权归原作者所有. These illustrate author data construction, not local generation. [Provenance](assets/provenance.json).

### Core equations

Section 3.1 uses global reward statistics, not per-prompt normalization or clipped weights:

$$
z_i=(r_i-\mu_r)/\sigma_r,\quad w_i=\exp(5z_i),\quad
\mathcal L=\mathcal L_{CE}+0.1\mathcal L_{MSE}.
$$

The denominators differ: text uses $\sum_iw_i\ell^{CE}_i/\sum_iw_i$, while image flow uses $\sum_iw_i\ell^{MSE}_i/N$, averaged over image tokens. On MMGW the mean weight is 73.9 and the maximum is 262, so image-weighted configurations also change the effective image-loss scale; gradient-norm clipping is 1.0. Ablations cannot be attributed solely to assigning rewards to the right modality, and changing both denominators to the same normalization is not faithful reproduction.

QwenVQAScore is $\sigma(\log p(\text{Yes.})-\log p(\text{No.}))$, an imperfect reward. A bimodal distribution alone does not establish correctness discrimination; within-prompt pairwise accuracy and independent detector/human references are needed.

### Reported results

Fixed v4 reports approximately +5 GenEval percentage points and a ninefold OneIG-Bench text-rendering improvement over the multimodal baseline, with dense-prompt and knowledge-intensive generation broadly comparable. Image-only RWR remains stronger for text rendering and dense prompts; reasoning helps knowledge-intensive prompts.

Table 1 gives QwenVQAScore about 0.75 within-prompt pairwise accuracy versus 0.944 human leave-one-out agreement; threshold 0.5 still misses over half the detector-incorrect images. The modality-switch comparison in Section 3.1/Appendix D is statistically indistinguishable and uses a surviving OCR-reward checkpoint, not the main-table checkpoint. Prompt-set comparisons also differ in reward learnability, semantic overlap and weight distributions, so gains are not attributed to weakness targeting alone. No production online A/B is reported. None of these values were locally replicated.

## Local review and limits

### Review scope and code mapping

Reviewed fixed-v4 title-page affiliations, Section 3 methods, Sections 4–5 modality/data controls, Table 1 reward validation and Appendix D/F/Table 14 resource settings; verified the official v1 date. Metadata arrival and the PDF self-date are not first publication. No encoder, generated dataset, reward labeling, BAGEL update, image decoder or benchmark was implemented. No local metrics or Evolve integration.

### Same-topic comparison

[CV-OPD](../../reproductions/2610.13264-cv-opd/README.md) compares positive/negative crop teachers at a shared student prefix using JSD and a margin to teach visual evidence dependence. This paper scalar-reweights text/image objectives using a generated image's reward. Distributional evidence constraints and reward-based sample preference are different: high reward does not establish correct visual attribution, and a JSD check does not establish image-generation quality.

### Full experiment and cost decision

**Not reproduced for excessive cost; review DONE**: `full_experiment_status=not_reproduced_high_cost`, `full_experiment_review_done=true`, no automatic retry. Sections 3.2–3.3 and Appendix F Table 14 specify BAGEL-14B, 357,300 generated pairs, Llama-3-70B prompt expansion, Qwen2.5-VL-7B reward labeling, multiple multimodal/image-only/data-ablation arms, 5,500 steps per arm and 50,000-token sequences per rank plus generative evaluation. GPU count and total GPU-hours are unreported and not invented. The full chain exceeds the bounded single-A100/A30 or Mac budget. No large model/data download or costly probe; a generic exponentiated-loss fixture is not substituted for the method.
