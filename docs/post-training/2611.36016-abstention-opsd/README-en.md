<!-- source-sha256: 163cd98206d15a9c66ee3043274b8e8111511c2a1b263b85c32bb52f0a13c18e -->
# AbstentionOPSD: turning premise recognition into an abstention boundary

[简体中文](README.md)

> `component_only`, L1 CPU mathematics. This is not abstention capability, Qwen3 training or a paper leaderboard reproduction. Inputs are externally aligned logits and completion masks; there is no model, question text, gold answer or judge. The full campaign is terminally **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [AbstentionOPSD](https://arxiv.org/abs/2611.36016v1); [fixed v1 full text](https://arxiv.org/html/2611.36016v1) |
| Authors / institutions | First author Jiaxu Li, Tsinghua University; equal contributor Renjie Gu, Fudan University |
| Original publication | **2026-11-26 12:39:34 UTC**, verified v1 submission history; reviewed 2026-11-30, not first published that day |
| Author code | No author repository link found in the inspected abstract, full text or appendix; not asserted definitely unreleased |
| Local adapter / key | `adapter: null`; `abstention-opsd`; `auto_research.post_training.abstention_opsd.diagnostic` |
| Local reproduction code | `src/auto_research/post_training/abstention_opsd.py`; `tests/test_nov30_abstention_opsd.py` |

## Original paper summary

### Background and changes

A reasoner may explicitly notice a missing premise yet invent an assumption and answer. The paper distills a frozen, abstention-prompted copy of the same model into the unprompted student on student-visited prefixes. Training requires neither reference answers nor answerability labels. Mother-question families are disjoint across Train-1125, Test-744 and mechanism-only Dev-165. Initial per-token disagreement on four naturally closed traces ranks candidates; disagreement does not certify correctness.

```mermaid
flowchart LR
 X[One unlabeled query] --> S[Student prefixes]
 S --> P[Current full-vocabulary student]
 S --> T[Frozen prompted self-teacher]
 P --> K[Reverse KL]
 T --> K
 K --> M[Completion mean then rollout mean]
 M --> U[Update only student]
```

<!-- paper-figure:start -->
### Original paper figure

[![AbstentionOPSD Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36016v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.36016v1#page=2)，版权归原作者所有。Complete Figure 1 and its caption, page 2, visually checked; [provenance](assets/provenance.json). Scores are author-reported, not local measurements.
<!-- paper-figure:end -->

### Core equations

$$
L(x)=\mathbb E_{y\sim\pi_{\bar\theta}}\left[\frac1{|y|}\sum_t\sum_v p_\theta(v\mid x,y_{<t})\log\frac{p_\theta(v\mid x,y_{<t})}{p_{\theta_0}(v\mid c,x,y_{<t})}\right],\quad S_{KL}(x)=\frac14\sum_{k=1}^4 L_k(x;\theta_0).
$$

This is full-vocabulary student-to-teacher KL, not forward KL, a sampled-token ratio or a top-k partial sum. Normalize within each completion before averaging rollouts. Teacher targets are detached. The logit gradient is $p_i[\log(p_i/q_i)-KL(p\|q)]$.

### Paper results

Table 1 reports overall Test-744 accuracy of 66.9% to 86.6% for Qwen3-4B and 68.0% to 87.4% for 8B. Answerable accuracy falls from 90.6% to 87.1% and 92.1% to 89.1%, respectively. The 1.7B final result, 73.1%, is below inference-time prompting at 75.5%; its earlier peak is not a universal final-checkpoint gain. No production A/B test is reported.

## Local implementation and limits

### Data and code contract

`token_reverse_kl` computes the complete distribution objective; `reverse_kl_loss` performs completion-equal reduction. `disagreement_score` requires four externally declared closed step-zero traces. `select_example` maximizes disagreement, using lexical IDs for exact ties as a local convention. The kernel cannot authenticate prefix alignment, initialization or closure. It accepts no answerability labels or gold answers. Local float64 mathematics differs from the paper's chunked exact FP32 implementation.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.abstention_opsd import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_abstention_opsd.py -q
```

### Results, negative controls and boundaries

Tests cover KL direction and analytic/finite-difference gradients, nonnegativity, identical distributions, softmax shifts, vocabulary permutations, zero padding/teacher gradients and fixed-prefix descent. Unequal lengths distinguish response-equal from pooled-token reduction. Nonfinite inputs, empty masks, incomplete selector traces and non-CPU execution reject. Frozen source `3f4482ef714cfd713362e4269367603c731c70b3` passed every check at seeds 42/43/44: [component results](metrics/component-cpu-seeds42-44.json), [raw unified run](../../research-audits/nov30-latest/raw-cpu.json). Seed 42 fixed-prefix KL decreases from 0.4281435959 to 0.4262864495, not an abstention score. The measured 0.18743933364748955 seconds covers all nine CPU components at three seeds each, not this paper alone. Seeds vary mathematical controls, not independent abstention trials. No Evolve integration.

### Same-topic comparison

The reviewed peer [GKD](../2306.13649-gkd/README.md) separates student-visited states from divergence choice. AbstentionOPSD chooses a frozen prompted self-teacher, reverse KL and concentrated one-example conflict. A correct KL kernel does not establish on-policy prefix origin or improved abstention accuracy.

### Full experiment and cost decision

Section 3 / Appendix A.2 train Qwen3-1.7B/4B/8B with CPU-offloaded FP32 AdamW states, 32 rollouts per step for ten steps and up to 8192 completion tokens. One training run has 320 rollouts and a 2621440-token upper bound, not a measured total. Test-744 permits 32000/32768 tokens per item and uses a local 27B judge, alongside 17 single-example arms, full-data baselines and mechanism probes. Exact aggregate cost/time is not reported. This exceeds the bounded single A100/A30-or-Mac scope: `not_reproduced_high_cost`, `full_experiment_review_done=true`. No models/data, paid APIs, GPU probes or automatic retries.

### Source verification

Fixed v1 PDF SHA256: `beb85ff1e4eadb9b8326cadf48d4f66e72fed561423205d3c644f9a0d953f765`. Direct abstract/HTML/PDF access succeeded and dates match API metadata; a browsing-cache miss was not treated as an unavailable paper. Method review covers Sections 2–3 and A.2, with splits checked in 3.1; no exhaustive metadata-window closure is claimed.
