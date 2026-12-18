# CURE: cross-domain reward calibration within one user group

<!-- source-sha256: 16a61fd45c3f2322c4558319135ad3cb28e88746cff0228fb3c04593d0cc4b13 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.04785v1) · [PDF v1](https://arxiv.org/pdf/2612.04785v1) |
| Company or author institution | Hyeongjun Yun, SK Telecom / KAIST. Institutions: SK Telecom, KAIST |
| Original publication date | **2026-12-03 01:08:22 UTC** (arXiv v1), fixed reviewed v1 2026-12-03 01:08:22 UTC |
| Author source code | [Public author source](https://github.com/cpark88/CURE/tree/5f2359ba4d18f13940f4c527003f5472470b9365); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `cure-coupled`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/cure_coupled_rewards.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Non-overlapping domains make cross-domain pseudo rewards noisier than observed in-domain rewards. CURE shares a user-history anchor across prompts, calibrates reward moments and pools their advantages.

~~~mermaid
flowchart LR
    A["Two prompts for one user"] --> B["Cross-domain moment match"]
    B["Cross-domain moment match"] --> C["Pooled group"]
    C["Pooled group"] --> D["Shared relative advantages"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.04785v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
a=\sigma_{in}/(\sigma_{cr}+\epsilon),\quad b=\mu_{in}-a\mu_{cr},\quad\hat r_{cr}=ar_{cr}+b,\quad A=(\hat r-\bar{\hat r})/(\mathrm{Std}(\hat r)+\epsilon).
$$

Section 3.2.1 leaves in-domain rewards untouched, calibrates the cross-domain mean/scale, then pools equal-size groups. A constant cross-domain group maps to the in-domain mean and still participates.

### Evaluation in the paper

Appendix I reports a user-randomized four-arm pilot, CTR 14.07% versus ML 9.04% (+55.7% relative), and +1.18 percentage points versus the GRPO arm that also displayed rationales.

## Local reproduction

### Input contract and code mapping

CPU code calibrates two supplied reward groups for one user. It does not create pseudo users, train a recommender or attribute online gains to this arithmetic alone.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cure_coupled_rewards import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `joint_advantage_std` | 0.999998775 |
| `flat_cross_advantage` | 0 |

calibrates_mean, calibrates_scale, joint_zero_mean, constant_cross_changes_shared_scale.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Cross-domain pseudo-sample generation, LLM SFT/GRPO over multiple domains, and an August–December 2025 private pilot with four randomized arms. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

KL-MOPD fixes teacher mixture weights using initial student KL; CURE dynamically calibrates cross-domain rewards within the current user's rollout group. [Related paper](../2610.36973-kl-mopd/README-en.md).
