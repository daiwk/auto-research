# Recover, Then Reinforce and dual-horizon DAVPO credit

<!-- source-sha256: c044e42154f7a2011167f070ef634c39bf53b6d6b450ab4bff63d03d7e75ccd0 -->
[简体中文](README.md)

> This CPU L1 component calculates dual-horizon credit from supplied rewards. The full recovery, reinforcement and video-evaluation campaign exceeds the local budget. Cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Recover, Then Reinforce, fixed v1](https://arxiv.org/abs/2612.09450v1) · [Full text](https://arxiv.org/html/2612.09450v1) |
| Institutions | First author Chuyang Ke lists Decart.ai. Other fixed-v1 affiliations include Massachusetts Institute of Technology, the INSIGHT Lab at Ben-Gurion University of the Negev, and Google DeepMind |
| Original publication | **2026-12-06 06:39:36 UTC**, arXiv v1. The cs.CV announcement was December 8 |
| Author code | No public RTR/DAVPO implementation was found in the fixed paper or [author project page](https://chuyangke.github.io/recover-then-reinforce/), which provides demonstrations |
| Local adapter / key | `adapter: null`, key `rtr-davpo`, CPU L1 |
| Local code | `src/auto_research/post_training/davpo_credit.py` · `tests/test_davpo_credit.py` |

## Original paper

### Motivation and changes

RTR fine-tunes the undistilled teacher and transfers the parameter change as a task vector to the few-step student. Its second stage uses DAVPO. A group of video continuations shares a prefix, uses independent noise inside the training window, and uses matched noise thereafter. Generated histories can still differ. Rewards are scored through the end of each continuation. Each training chunk receives credit for the whole continuation and for the discounted suffix from that chunk. The paper then uses the credit in a flow-matching objective.

```mermaid
flowchart LR
  T[Fine-tune the undistilled teacher] --> D[Transfer the task vector]
  D --> R[Sample grouped continuations]
  R --> U[Chunk rewards and reliability]
  U --> L[Long-horizon return over the continuation]
  U --> S[Short-horizon return from this window chunk]
  L --> A[Apply gated normalization per component]
  S --> A
  A --> F[Mix and clip window advantages]
  F --> M[Flow-matching update in the paper]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 4: training window and two credit horizons](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.09450v1#page=7)

Crop from page 7 of the original paper, retaining Figure 4 and the full caption. Copyright remains with the authors. [Provenance and fingerprint](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

For rollout $j$ and component $k$, the long return uses the reliability-weighted mean from the window start $i_0$ through the continuation endpoint $N$. The short return discounts the suffix from window chunk $i$ by $\gamma$. Equations (6) and (7) give

$$
R_j^{(k)}=\frac{\sum_{t=i_0}^{N} w_t^{(k)}r_{jt}^{(k)}}{\sum_{t=i_0}^{N} w_t^{(k)}},\qquad
U_{ji}^{(k)}=\frac{\sum_{t=i}^{N}\gamma^{t-i}w_t^{(k)}r_{jt}^{(k)}}{\sum_{t=i}^{N}\gamma^{t-i}w_t^{(k)}}.
$$

Equation (8) uses population standard deviation $s(u)$ within the rollout group to normalize each component and horizon with a noise gate. Equations (9) and (10) mix these terms and then clip:

$$
z_j^{(k)}(u)=\frac{s(u)}{s(u)+\delta_k}\frac{u_j-\mu(u)}{s(u)+\eta},\qquad
A_{ji}=\operatorname{clip}\left(\sum_k \lambda_k [z_j^{(k)}(R)+\omega z_j^{(k)}(U_i)],-A_{\max},A_{\max}\right).
$$

### Published evidence

The ball-interaction experiment in Table 1 generated complete videos for 50 held-out clips with 10 seeds each. Trajectory error was 0.421 for the baseline, 0.146 for recovery alone, and 0.111 for full RTR. Table 2 distinguishes shared and independent noise. Comparing different horizon combinations can also change noise coupling. Section 5.4 and Appendix F provide qualitative live demonstrations. No production A/B test is reported.

## Local reproduction

### Data and code mapping

`dual_horizon_advantages` receives caller-computed rollout-by-chunk-by-component rewards and chunk-by-component reliability weights shared over rollouts. The first chunk is the start of the window, and the input includes chunks after the window through the end of the continuation. It returns advantages for the window only. The implementation follows Equations (6)–(10) without a model or reward extractor. It rejects undefined returns with zero denominator and gives tied returns zero gated credit. Log weights prevent extreme discounting from rounding all reliability to zero prematurely.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.davpo_credit import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and limits

The [three-seed metrics](metrics/component-cpu-seeds42-44.json) compare synthetic rewards with direct summation and check discounting after the window, population standard deviation and clipping, tied rewards and zero reliability. Local runs omit task-vector transfer, coupled video generation, reward detectors, flow-matching loss, LoRA training and Evolve. Appendix A.2 reports full-parameter recovery and rank-256 LoRA reinforcement. The ball configuration uses 600 steps, 16 rollouts per group, eight chunks per window, and SAM 3 for evaluation. The full suite of training arms exceeds the single A100/A30 or Mac budget.

### Related approaches and limits

[T2SPO](../2610.00388-t2spo/README-en.md) uses predicted changes in distance to successful termination, with separate termination and truncation rules. DAVPO uses scored video continuations, comparing group returns for the whole continuation and each discounted suffix. Both add within-trajectory credit, with different input signals and group normalization.
