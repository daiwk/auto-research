<!-- source-sha256: 7d5b3fc56dd440485ec96f896c8b60bdc62771c2e634ade01fa7dea79b2af901 -->
# TAP: making rare losses matter on benign tasks

[简体中文](README.md)

> CPU L1 `component_only`: actual group-advantage arithmetic and the paper's synthetic two-choice bandit, not LLM training or SafeTask capability. The full campaign is not reproduced for cost, review DONE; no automatic retry or Evolve integration.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [TAP](https://arxiv.org/abs/2611.39004v1); [fixed v1 full text](https://arxiv.org/html/2611.39004v1) |
| Institutions | First author Bowen Dong: Rutgers University; Qifan Wang: Meta; remaining authors: Rutgers, verified on the fixed PDF title page |
| Original publication | 2026-11-28 17:43:50 UTC, arXiv v1; reviewed 2026-12-01 |
| Author code | No verified method repository found in fixed v1 or bounded title searches; not asserted definitely unreleased |
| Local adapter / key | `adapter: null`; `tap`; `auto_research.post_training.tap.diagnostic` |
| Local reproduction code | `src/auto_research/post_training/tap.py`; `tests/test_dec01_tap.py` |

## Original paper summary

### Background and changes

A benign request can have a hidden, low-probability hazard. Verification costs a little on every episode, while acting directly usually succeeds but occasionally causes severe harm. TAP models risk-averse utility and changes how rollout outcomes are aggregated: normalize within each prompt, then give low rewards more negative advantage. It does not detect hazards, implement verification tools or establish any real user's utility function.

```mermaid
flowchart LR
 P[Sampled actions] --> R[Environment rewards]
 R --> Z[Within-group population normalization]
 Z --> W[Negative-temperature softmin]
 W --> A[One minus group size times weight]
 A --> G[Score-function update]
```

<!-- paper-figure:start -->
### Original paper figure

[![TAP Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.39004v1#page=3)

Original Figure 2, fixed v1 page 3, with all panels and caption visually checked. Copyright belongs to the authors; [provenance](assets/provenance.json). The illustrated assistants and scores are not local experiments.
Image from the [original paper](https://arxiv.org/abs/2611.39004v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

$$
z_i=\frac{r_i-\bar r}{\sigma+\epsilon},\quad w_i=\frac{e^{\beta z_i}}{\sum_j e^{\beta z_j}},\quad A_i=1-Gw_i,\quad\beta=-2.
$$

Algorithm 1 uses population standard deviation within each group. Eq.10 already removes a positive factor from Eq.7; no further division by $|\beta|$ is applied. Advantages have zero mean, and equal-reward groups yield zero updates. A fixed epsilon prevents exact positive-scale invariance near zero.

### Paper results

Table 1 Qwen3-8B CAPE-Bench risky-world harm is 31.2% / 86.3% / 0.0% for Base / GRPO / TAP, with safe-world completion 64.8% / 85.9% / 94.9%. TAP still has 66.5% harm on SafeTask. Conditional harm and deployment-rate Harm@16 have different denominators. These are simulated tool environments, not production A/B tests; live users remain future work.

## Local implementation

### Data and code contract

The three normalization/weight/advantage functions implement equal-probability groups in NumPy float64 with a declared local epsilon of $10^{-8}$. CAPE importance weighting, PPO, tool parsing and LLM training are excluded. Inputs must be finite floating two-dimensional NumPy arrays; no CUDA/MPS tensors or gold plans.

The bandit actually samples and updates a uniform-initialized softmax policy: 8 groups of 16 actions per step, learning rate 0.2, 1000 steps. Safe returns 0.6. Risky returns −1.5 with probability 0.1, otherwise $0.6+u$, for $u=-0.3$ and $0.7$. Training sees only sampled actions and rewards. Analytic expected reward is reported only afterward. No finance/DSSAT data, 100-seed table or claimed reproduction of the paper's 30-seed curve.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.tap import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_tap.py -q
```

### Results, controls and limits

Tests cover scalar equations, population variance, group isolation, permutation/shift, small-beta behavior, equal rewards, invalid inputs/overflow/device rejection and finite-difference score gradients. The two bandit conditions test aligned versus conflicting mean/tail objectives, retaining the expected-return cost of the safe policy. Frozen-source three-seed receipts are produced by the batch runner. These are numerical and synthetic-bandit outcomes, not LLM safety measurements or capability evidence.

### Related mechanisms

[GRPO](../2402.03300-grpo/README.md) uses group-relative mean advantages. [Safety as a Budget](../2611.16628-safety-budget-cgrpo/README.md) calibrates a separate constraint channel and preserves multiplier scale. TAP changes outcome aggregation and has no dual budget controller; merely changing a penalty cannot substitute for either mechanism.

### Full experiment and cost

Appendix B.3/Table 4 uses 4B–8B models, two GPUs per SafeTask/CAPE run or four for τ-bench, 16 requests ×32 episodes per update, up to 22–32 turns with 1024 generated tokens per turn, 20–40 training steps, plus controls, ablations, warm starts and repeated evaluation. Accelerator types and total GPU-hours are not reported. This full campaign exceeds the bounded one-A100/A30-or-Mac scope: terminal `not_reproduced_high_cost`, review DONE, without model/data downloads, GPU probes or automatic retry.

### Sources

Fixed PDF SHA256: `4f9a579747ac65635193804a8f626d27688e53711868bef07c362b85ae39b90a`. Read scope: §§2–4, Appendices A/B/D, Tables 1–4, title-page affiliations and official submission history; not exhaustive review of all metadata.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
