<!-- source-sha256: dc0cdd90e72fa33b9434c9c2e5ba696bfc880754ddd911b20846cdbf0d83aef2 -->

# 51job multitask post-training: usable small models do not imply aggregate online lift

[简体中文](README.md)

> **review_only / deferred_high_cost**: method/evidence review only, without an operator, training, scorer or local metrics. Full reproduction is **not reproduced for cost (review DONE)**. No Evolve or automatic retries.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2612.04106v1](https://arxiv.org/abs/2612.04106v1); [fixed v1](https://arxiv.org/html/2612.04106v1) |
| Authors / institution | First author Fuyuan Zhang; 51job, Inc., Shanghai, China |
| Original publication | **2026-12-02 16:24:56 UTC**, arXiv v1 |
| Author code | No repository for this industrial pipeline found in the inspected full paper/appendices; release not verified, not asserted never open-sourced |
| Local adapter / key | adapter: null; job-person-multitask; no executable operator |
| Local reproduction code | **Not implemented**; review documents only at docs/recommendation-components/2612.04106-job-person-multitask/, no model/algorithm code or local metrics |

## Original paper summary

### Background and defining changes

Resume screening must finish within one minute; near-line invitation ranking processes all pairs in roughly ten minutes. Long CoT cannot satisfy throughput. One Qwen3-4B plus shared LoRA handles JD extraction, dimension-level matching and overall matching through SFT cold-start then GSPO RL. Training samples are independent across tasks. Offline dimension matching uses validated-correct extraction inputs, not end-to-end evaluation. Extraction and dimension matching are cascaded online, but upstream error propagation is not quantified; offline scores do not measure that cascade.

Training labels use **six teachers**, voting and partial human/HR verification. The **four independent closed-model baselines** in Table10 are not the full label source. Beating one baseline does not beat six-teacher consensus supervision. Teacher CoT constructs labels/SFT variants; RL, evaluation and deployment are no-CoT.

<!-- paper-figure:start -->
### Original paper figure

![Original 51job Figure 1](assets/paper-figure-01.png)

Image from the [original paper](https://arxiv.org/pdf/2612.04106v1#page=3), fixed-v1 PDF page 3, preserving the complete figure and caption, surrounding text cropped, no scientific edits. Copyright remains with the original authors. [Provenance](assets/provenance.json). Four H20 GPUs are author training hardware, not locally available/executed resources.
<!-- paper-figure:end -->

### Core equations and training protocol

GSPO uses a length-normalized sequence ratio shared across tokens:

$$
s_i(\theta)=\left(\frac{\pi_\theta(y_i\mid x)}{\pi_{\rm old}(y_i\mid x)}\right)^{1/|y_i|},\qquad
J(\theta)=\mathbb E\frac1G\sum_i\min(s_i\widehat A_i,\operatorname{clip}(s_i,1-\epsilon,1+\epsilon)\widehat A_i).
$$

Each optimization step contains one task. Epoch consumption remains 1:1:1 with at most three consecutive same-task steps. G=16, ε=3×10⁻⁴. RL1–3 share one sample multiset and change only order. From epoch two, RL4 recalibrates difficulty using the new checkpoint and resamples the pool, not merely reorders. Thirty-two difficulty samples and sixteen training rollouts serve different purposes.

### Paper findings and production evidence

Expanded evaluation sizes are 4,388/3,587/4,093. SFT→RL4 exact match is approximately 72.4→88.4% on extraction and 59.8→64.1% on dimension matching. Overall matching stays near 0.64 without clear RL gain. The 32B control has no consistent significant gain; each curriculum has one complete training trajectory, not repeated-seed stability.

§5.4 diagnoses 38,254 paired production samples. Production weights only within pCVR [0.01,0.5], without cross-band ordering changes. Two months of layered-randomized A/B use a fixed model, original reranker control versus LLM+reranker treatment. Global HR positive-handling differences are **+0.19pp (p=.28) in August**, **−0.23pp (p=.39) in September**, DID **−0.42pp (p=.19)**: **no significant aggregate lift**.

Soft-semantic families gain 7%–28% relative; hard-skill families lose 8%–24%, with cancellation globally. After excluding both types, about one further month's remaining traffic shows +9.6% positive handling, −3.0% negative handling and +2.4% invitation-to-application, all relative. This is a **post-hoc subset without multiplicity correction**, directional evidence only, not a preregistered global gain. Online effects also include ranking-weight intervention and cannot be converted into offline pass@1 or attributed wholly to classification.

## Local reproduction

### Data contract and code mapping

Review only: no execution entry point, synthetic scorer, API, private JD/resume data or local results. Fixed labels/gold fixtures do not stand in for task competence; GSPO formula checks would not reproduce industrial post-training.

### Checks and limits

No experiment ran; no fake zero metrics. Preserve task-dependent gains, 32B null/negative results, no significant global A/B lift, post-hoc bias and single-trajectory limits. Missing job-family fields prevent checking online family effects on offline samples.

### Same-topic comparison

The reviewed peer [MMoE](../../reproductions/kdd2018-mmoe-mmoe/README.md) changes sharing architecture through task gates over shared experts. This work organizes one language model's post-training through independent samples, single-task steps, rewards and curricula; it does not implement MMoE gates. Avoiding mixed-task reward batches does not eliminate all gradient conflicts or guarantee positive transfer. Overall matching's null RL gain remains important.

### Full-campaign cost decision

Table5 uses 4B rank32 LoRA, length12,288, batch32 and1,250 full-group steps on four NVIDIA H20 96GB GPUs, plus32B controls. Four RL arms each use four epochs of6,000 prompts×16 rollouts plus difficulty recalibration. Six cloud teachers with up to5,000-token CoT, private JD/resumes/HR labels and two-month A/B exceed one A100/A30-or-Mac full-reproduction budget. **Not reproduced for cost (review DONE)**, without large downloads, paid calls, probes or retries.

### Source review

Complete fixed abs/HTML/PDF/TXT are available. PDF SHA256: 2f5c1aaa1c3eb40cee3500f09af8ae9a0b00ce6b55f0fa982555fbb523310394. Reviewed §4.1.2, Table5, §4.5, §5.4–5.5 and §6, with Figure1 visually checked. No claim of locally validating all author outputs.
