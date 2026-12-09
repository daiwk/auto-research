# OSCP: learning ordered state changes from successful rollouts

<!-- source-sha256: f2896c6ed63180d1d23b1962d287b842e7ade5e45e7a705efeea8a2503b85814 -->

[简体中文](README.md)

> **CPU L1 mechanism diagnostic.** The component builds ordered training labels from supplied changes and computes candidate-group weights and target-token loss. Full training and evaluation are too costly to reproduce. Review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents, fixed v1](https://arxiv.org/abs/2612.13675v1) · [Full text](https://arxiv.org/html/2612.13675v1) |
| Institutions | First author Yaoyin Zhang lists StepFun and Fudan University. The fixed-v1 byline also includes the University of Hong Kong. |
| Original publication | **2026-12-08 18:54:25 UTC**, arXiv v1 submission. The cs.AI announcement was December 9. |
| Author code | [Author repository](https://github.com/zyy182/OSCP/tree/41f29de0f003e095022b8517474f178acd2c5a65), Apache-2.0 for original OSCP code. Its README states that the Qwen2.5-7B ALFWorld and WebShop training and evaluation code is released. |
| Local adapter / key | `adapter: null`, stable key `oscp`, domain-qualified identity `agent-research:oscp`. |
| Local code | `src/auto_research/agent_research/oscp.py` and `tests/test_oscp.py`. |

## Original paper

### Background and main changes

A trajectory reward evaluates the outcome but rarely describes how the task progressed. The next raw observation can repeat a great deal of irrelevant text. OSCP reuses successful rollouts from the current policy. It projects task-relevant facts through the environment interface and encodes each observed prefix's remaining changes through successful termination. The same policy learns action generation and state-change prediction. Auxiliary queries contain only the observed prefix and prediction instruction. Structured states and future transitions are used to build training targets. Inference uses the normal action prompt.

~~~mermaid
flowchart LR
  R[Collect policy rollouts] --> G[All trajectories enter policy optimization]
  R --> S[Successful trajectories provide labels]
  S --> Y[Chronological nonempty state changes]
  S --> P[Observed prefix and prediction instruction]
  P --> L[Shared policy predicts label]
  Y --> L
  L --> J[Combine target-token and policy losses]
  G --> J
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 3: training pipelines for GRPO, PaW and OSCP](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.13675v1#page=5)

Figure 3 on page 5 of the [original paper](https://arxiv.org/pdf/2612.13675v1#page=5), visually checked with its complete caption. Copyright remains with the authors. [Provenance and crop](assets/provenance.json).
<!-- paper-figure:end -->

### Equations and information isolation

Let $\delta_t$ be the recorded task-relevant change between step $t$ and the next step. Equation (7) encodes the rest of the changes as a JSON list:

$$
Y_t^\tau=\operatorname{Serialize}\bigl(\operatorname{Events}(\delta_t,\dots,\delta_{T-1})\bigr).
$$

It drops no-change steps, keeps chronological order and retains changes that are later reversed. Facts within a step carry no order. Appendix H uses one `add` and `remove` record per ALFWorld/WebShop transition. ScienceWorld additionally represents public events acknowledged by the environment.

Let $m_{k(i)}$ count **successful trajectories contributing eligible prefixes** in candidate $i$'s group and $N$ count eligible prefixes. Equations (9)–(10) give the weight and per-batch loss:

$$
w_i=\frac{1/m_{k(i)}}{N^{-1}\sum_{j=1}^{N}1/m_{k(j)}},
\qquad
\ell_{\mathcal B}=-\frac{\sum_{i\in\mathcal B,\ell}w_i c_{i,\ell}\log p_{i,\ell}}
{\sum_{i\in\mathcal B,\ell}c_{i,\ell}}.
$$

Appendix A computes weights over the pool that passed the length budget, then samples at most $M$ rows uniformly without replacement. The mask $c$ selects only change labels and EOS. The denominator is the unweighted target-token count. Algorithm 1 sets the loss to zero for an empty auxiliary batch. Training combines the expected auxiliary batch objective with the base policy loss.

### Published evidence

Section 4 Table 1 reports 84.6% ALFWorld success for `GRPO + OSCP` with Qwen2.5-7B-Instruct, versus 75.1% for GRPO and 78.1% for PaW. WebShop success is 73.9%, versus 68.1% and 70.5%. ScienceWorld uses 40.6% fewer collected rollouts than GRPO to reach 40% training success. These are the authors' controlled-environment results. The paper reports no production A/B. [Sections 4.2–4.4 and Table 1](https://arxiv.org/html/2612.13675v1#S4)

## Local reproduction

### Data and code contract

`serialize_ordered_target` reads a success flag and already validated, extracted ALFWorld/WebShop-style deltas. It forms a JSON training label from a specified nonterminal position. `candidate_weights` uses candidate group and parent-trajectory IDs to compute Eq. (9). `auxiliary_batch_loss` uses scores aligned to target tokens and weights retained from the full pool to compute the per-batch term of Eq. (10). The caller supplies the eligible pool, its selected batch and the target and EOS mask. The component has no environment projection, ScienceWorld event adapter, sampler, trainer, model or policy entry point.

~~~bash
PYTHONPATH=src python -c 'from auto_research.agent_research.oscp import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_oscp.py
~~~

### Results, controls and limits

Twenty-two targeted tests cover within-step grouping, reversals, empty-step omission, exclusion of failed trajectories, unique trajectory counts despite repeated prefixes, no batch-weight renormalization, padding exclusion and empty-batch loss. [Structured CPU results for seeds 42/43/44](metrics/component-cpu-seeds42-44.json) use synthetic events and scores, and cover only offline label construction and arithmetic. No evaluated agent reads targets. No task success rate or training benefit was measured.

### Same-topic comparison

[State2State](../2608.04934-state2state/README-en.md) also belongs to `agent-policy-learning`. It derives initial and goal states from environment exploration and uses rule-based terminal-state matching for mid-training tasks. OSCP reuses successful rollouts from the current policy and supervises intermediate changes. Opening and then closing a door can leave the same terminal state while yielding two OSCP transitions. End-state verification and change supervision answer different questions.

### High-cost full experiments

**Too costly to reproduce (review DONE).** Section 4.1 and Appendix B span Qwen2.5-7B and Qwen3-8B, three environments and multiple training arms. The 7B configurations in Table S1 use 4–8 H100 GPUs, 128 rollouts per update and 150–160 updates. The released eight-GPU WebShop setup additionally recommends at least 768 GB of host RAM. This exceeds one A100/A30 or a local Mac. This batch ran only small array and JSON diagnostics without downloading models or task data, using a GPU, calling a model API or qualifying for Evolve.
