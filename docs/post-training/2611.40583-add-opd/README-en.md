<!-- source-sha256: 617129a45e5ef8c8f8381baf172e19cfabf3ec1eeedc1ec1c1e63145cc61f952 -->
# ADD: decoupling regional mass calibration from conditional distillation

[简体中文](README.md)

> `component_only`, L1 CPU logit-loss and gradient kernel. No vision encoder, crop teacher, EMA or on-policy generation. The full campaign is **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Decoupled Visual On-Policy Self-Distillation](https://arxiv.org/abs/2611.40583v1); [fixed v1](https://arxiv.org/html/2611.40583v1) |
| Authors / institutions | Baoquan Gong, Hexu Ren, Xinrui Jiang, Bing Cao; Tianjin University and University of Electronic Science and Technology of China |
| Original publication | **2026-11-30 07:07:17 UTC**, arXiv v1; collected 2026-12-01 |
| Author code | No author source repository found in inspected fixed-v1 text/appendices; not asserted definitely unreleased |
| Local adapter / key | `adapter: null`; `add-opd`; `auto_research.post_training.adaptive_decoupled_distillation.diagnostic` |
| Local code | `src/auto_research/post_training/adaptive_decoupled_distillation.py`; `tests/test_dec01_add_opd.py` |

## Original paper summary

### Background and changes

A crop-conditioned teacher supervises a full-image student. Reverse KL weights within-region conditional alignment by student regional mass. Small mass can mask useful discrepancies; gradients can also reduce the outer weight instead of correcting the conditional distribution.

ADD retains mass calibration, replaces conditional weights by the larger teacher/student mass and stops their gradients. It is neither a KL-direction switch nor a renormalized truncated vocabulary: student top-K retains an aggregate tail outcome.

```mermaid
flowchart LR
 S[Full-image student logits at its prefixes] --> K[Student topK plus tail]
 T[Crop teacher logits at identical prefixes] --> K
 K --> P[Partition by teacher minus student probability]
 P --> M[Three-region mass reverse KL]
 P --> C[Conditional regional reverse KL]
 W[Detached maximum regional mass] --> C
 M --> L[Mass plus lambda conditional loss]
 C --> L
```

<!-- paper-figure:start -->
### Original paper figure

[![ADD Figure 2](assets/paper-figure-01.png)](https://arxiv.org/html/2611.40583v1#S3.F2)

Image from the [original paper](https://arxiv.org/html/2611.40583v1#S3.F2); copyright remains with its authors. The official Figure 2 image is unchanged and visually reviewed; [provenance](assets/provenance.json). Caption summary: a crop teacher supervises student-generated trajectories; mass coupling can mask supervision and create a weight-reduction shortcut. Regional min–max and fixed outer weights address these effects while retaining mass calibration. PDF retrieval failed; no embedded PDF-caption preservation is claimed.
<!-- paper-figure:end -->

### Core equations

Within student-selected $\mathcal C_K$, $V^+=\{v:p_T(v)\ge p_S(v)\}$ includes ties, and $V^-=\{v:p_T(v)<p_S(v)\}$. Define regional masses $w_R^a$ and normalized conditional probabilities $p_a^R$. Remaining tokens form a tail with $\mathbf w^a=(w_+^a,w_-^a,w_{tail}^a)$.

$$
L_{ADD}=KL(\mathbf w^S\Vert\mathbf w^T)
+\lambda\sum_{R\in\{+,-\}}sg(\max(w_R^T,w_R^S))\,KL(p_S^R\Vert p_T^R).
$$

The original truncated RKL decomposition weights conditional terms by $w_R^S$; ADD is not merely that decomposition. The maximum solves a worst-case objective over the mass-calibration interval. Stop-gradient blocks direct outer-weight changes. Student top-K membership, sign partition and teacher are frozen; student mass calibration and conditional alignment retain gradients. Empty regions contribute zero without artificial epsilon changes.

### Paper results

Table 1 improves six-benchmark means for all three baselines at both 2B and 4B, including VAD-4B from 78.60% to 79.44%. Individual benchmarks can regress, including HR-Bench cases. Main settings use $K=100$, $\lambda=0.7$. No production A/B test is reported.

## Local reproduction and boundaries

### Data protocol and code mapping

`add_loss` accepts matching finite CPU logits and averages input positions uniformly. Candidate selection follows the student; the teacher uses identical candidates. Tail mass comes from logsumexp over unselected log probabilities. Log-domain normalization and finite empty-region branches avoid undefined all-negative-infinity backward paths. No baseline trajectory or position selector is implemented.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.adaptive_decoupled_distillation import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_add_opd.py -q
```

### Checks and limitations

Tests check independent top-K/tail arithmetic, RKL decomposition, identical-distribution zero loss with finite zero gradients, frozen teachers, shift invariance and unchanged values but changed gradients when weight detachment is removed. One-step fixed-logit descent is local objective evidence, not visual accuracy. The three selected components passed 57 targeted tests; unified frozen-source metrics come from the batch runner. No CUDA or Evolve path; three seeds are not independent vision training.

### Same-topic comparison

The reviewed peer [AbstentionOPSD](../2611.36016-abstention-opsd/README.md) uses a frozen abstention-prompted self-teacher, full-vocabulary reverse KL and completion-equal reduction. ADD changes within-position mass/conditional gradient structure using student top-K plus tail. Teacher information, vocabulary handling and reduction differ. Possible composition does not imply identical objectives or comparable capability metrics.

### Full-campaign cost decision

Section 4.1 and Appendix B train Qwen3.5-2B/4B for one epoch on 6241 synthetic visual QA pairs, with 8192/1024 prompt/response limits, three baseline/ADD pairs and additional math/code studies. Authors use RTX PRO 6000 GPU servers, EMA rate 0.05 or a frozen VAD teacher. Total one-A100/A30 time is not reported. Model size, long sequences, generation, teacher scoring and multiple arms establish excessive full-campaign cost for this bounded scope. It is **not reproduced for cost; review DONE**, without cost-proving probes, downloads or retries.

### Source review

Reviewed fixed-v1 §3, §§4.1–4.2, Appendix B.1–B.2 and the caption. Official HTML SHA256: `8db296736dba74486bebd21111403e202a3c27a424673d229c0d31fc450dd964`. Failed PDF transfers are recorded; no third-party summary substitutes for the method source. No all-appendix or exhaustive-watermark claim.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
