<!-- source-sha256: 17fb1b97a8a79090e4f0bde18b43a250bd672ca86e110a5968bf00b02e9c876a -->
# No Reset: evaluating and training agents in persistent sessions

[简体中文](README.md)

> `review_only`; full experiments are not reproduced for cost, review DONE. No reward kernel, agent training, paid model evaluation, metrics, adapter or Evolve operator is created.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [No Reset: Evaluating and Training Persistent Agents on Task Sequences](https://arxiv.org/abs/2611.41417v1); [fixed v1 full text](https://arxiv.org/html/2611.41417v1); [author project](https://romainfrog.github.io/no-reset/) |
| Institutions | Romain Froger: Meta Superintelligence Labs, Inria Paris, Sorbonne Université. Matteo Bettini, Théophile Laurent, Kavya Kopparapu, Grégoire Mialon, Amine Benhalloum and Thomas Scialom: Meta Superintelligence Labs. Djamé Seddah: Inria Paris. Verified from the fixed byline, not author-name matching |
| Original publication | **First arXiv version:** 2026-11-30 15:35:24 UTC, reviewed v1. December 1 is the announcement date. The older author benchmark README cites a prior workshop title at [OpenReview CQ0nBBUvj2](https://openreview.net/forum?id=CQ0nBBUvj2); its exact all-channel first-publication date is unverified and is not replaced by the arXiv date |
| Author code | The project links [GAIA2 Sequential / ARE](https://github.com/facebookresearch/meta-agents-research-environments) and [SWE-Bench Pro Sequential](https://github.com/RomainFrog/swebench-pro-sequential) evaluation code. Release of the complete internal Seq-RL training pipeline was not verified |
| Local adapter / key | `adapter: null`; `no-reset`; stable identity `post-training:no-reset`; no operator |
| Local reproduction code | None created; literature review only |

## Original paper summary

### Background and changes

Resetting every task measures fresh-state problem solving, whereas deployed sessions carry scripts, beliefs and the consequences of mistakes. Shorter trajectories can mean useful reuse or skipped verification. No Reset holds tasks and graders fixed while comparing independent and persistent task sequences. Seq-RL then trains continuations after a frozen long-context prefill, exposing the policy both to the current task and the state it leaves for later tasks.

Persistence is benchmark-specific, not a rule to preserve every directory or state:

| Protocol | Persists across tasks | Still reset or constrained |
| --- | --- | --- |
| GAIA2 | Conversation, memory, home files, application state and errors | Causally compatible ordering using intended write-action DAGs: all 160 Search tasks and 95 of 160 Execution tasks, in 20 sequences of 4–20 tasks |
| SWE-Bench Pro | Conversation, compaction history and agent home directory | Clean repository checkout at each task's starting commit, agent notification, scrubbed Git history/reference artifacts, no internet; 420 tasks in 11 repository sequences capped at 40 each |

```mermaid
flowchart LR
 P[Frozen roughly100K-token prefill and state] --> G[8 independent continuations per snapshot]
 G --> S[6 consecutive scenarios in one session]
 S --> R[Local and mean downstream reward]
 R --> B[Token-weighted prefill-group baseline]
 B --> U[Update generated tokens including online compaction]
 P --> M[Mask prefill and environment observations]
```

<!-- paper-figure:start -->
### Original paper figure

[![No Reset Figure 1: independent and persistent evaluation](assets/paper-figure-01.png)](https://arxiv.org/html/2611.41417v1#S0.F1)

Original fixed-v1 Figure 1 bitmap, visually reviewed without generative edits. It contrasts restarting each task with carried state; GAIA2 also retains application state, while SWE-Bench Pro still checks out each task's starting commit. This is a protocol illustration, not a local result. Image from the [original paper](https://arxiv.org/abs/2611.41417v1), copyright belongs to the authors; [provenance and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

Section 5.1 and Appendix C.1 use 27K human-authored, verified GAIA2-style scenarios from universes disjoint from evaluation, arranged into 1.6K sequences. The initial Muse Glimmer-30B checkpoint generates roughly 100K tokens and undergoes $c\in\{0,1,2\}$ full-history compactions before snapshotting agent/environment state at a scenario boundary. Prefills are generated once and fixed. Each snapshot yields $G=8$ independent continuations of $N=6$ scenarios; only 9.6K scenarios receive gradient.

For continuation $m$ and position $i$, let $y_{m,i}$ be binary success. Counts $M,O,E$ denote matched oracle write actions, oracle actions and failure-causing extra actions:

$$
p=\frac{M}{M+E},\qquad q=\frac{M}{O},\qquad F_2=\frac{5pq}{4p+q},\qquad r_{m,i}=0.85y_{m,i}+0.15F_2.
$$

Set $F_2=0$ for vanishing denominators, and fall back to binary success when dense counts are unavailable. Downstream credit uses a **mean**, not a discounted cumulative return:

$$
R_{m,i}=\begin{cases}0.85r_{m,i}+0.15\frac{1}{N-i}\sum_{j=i+1}^{N}r_{m,j},&i<N,\\ r_{m,N},&i=N.\end{cases}
$$

One token-weighted baseline pools all continuations and positions sharing a prefill; $L_{m,i}$ counts trainable generated tokens:

$$
b=\frac{\sum_{m=1}^{G}\sum_{i=1}^{N}L_{m,i}R_{m,i}}{\sum_{m=1}^{G}\sum_{i=1}^{N}L_{m,i}},\qquad A_{m,i}=R_{m,i}-b.
$$

There is no standard-deviation division or extra length penalty, unlike copying standard prompt-wise GRPO z-scores. Every trainable generated token in a scenario, including on-policy compaction, receives the same reward. Prefill and environment observations are masked. Missing judgments receive zero; discard a rollout when more than half its positions are unjudged, and do not grade truncated rollouts. The paper describes a critic-free, GRPO-style objective; unspecified implementation details are not invented locally.

### Paper results

Sections 3–4 evaluate frontier models at a default 200K context, with five rollouts per GAIA2 task and three per SWE-Bench Pro task. `avg@K` is mean success, `pass@K` is at-least-one success, and $\mathrm{pass}^{K}$ requires every run to succeed. For 95% bootstrap intervals on `avg@K`, resample tasks independently, complete sequences sequentially, and matched sequences for the gap. The other two metrics are point estimates.

DeepSeek v4 Pro loses 5.9 percentage points on average under persistence; Opus 4.6 and GPT-5.4 remain near independent baselines on average. All three emit 20–60% fewer output tokens, which is not the same reduction in total inference cost because inputs become longer. The fixed-limit versus complete-pagination success comparison is observational, not an isolated causal effect.

Author Table 2, SWE-Bench Pro `avg@3` percentages; ± is a 95% bootstrap half-width, not a local measurement:

| Training | Independent | Sequential | Gap (pp) |
| --- | ---: | ---: | ---: |
| Muse Glimmer-30B | 45.8 ± 4.4 | 25.6 ± 4.0 | -20.2 |
| Single-task RL | 46.3 ± 4.4 | 24.4 ± 2.9 | -21.9 |
| Single-task RL + prefill | 47.6 ± 4.5 | 41.3 ± 4.2 | -6.3 |
| Seq-RL without prefill | 47.6 ± 4.5 | 36.9 ± 3.1 | -10.7 |
| Full Seq-RL | 48.0 ± 4.5 | 42.0 ± 3.4 | -6.0 |

The prefill-only control recovers most accuracy, so the entire 25.6→42.0 gain cannot be attributed to multi-task credit. Across three settings, Seq-RL is only 0.4–1.2 pp above prefill-only, while using 21–41% fewer output tokens and 18–36% fewer turns. Appendix C.3's downstream-credit comparison, $β=0.85$ versus 1, has overlapping 95% intervals and is explicitly limited evidence. MRCR/MemoryArena comparisons lack prefill-only controls and do not isolate downstream credit. No production online A/B is reported: GAIA2 is simulated and SWE-Bench Pro is an offline software benchmark.

## Local review

### Data and code contract

Only fixed full text, the project page and bounded repository metadata/README checks are reviewed. No checkpoints, training scenarios or evaluation datasets were downloaded; no rollouts, model API calls, reward kernel or CUDA path ran. Benchmark code and the internal Seq-RL harness/training pipeline are recorded separately.

The linked ARE HEAD is `a9fd2edccb4bc7e22fbf45c8482a5fef30a2a5a4` (2026-09-30); the SWE benchmark HEAD is `935250ff99db596e9ec81ad0a9de7bb79020f651` (2026-10-23), both MIT. Neither is mislabeled a December code release. The latter README cites the earlier title *No Reset, Emergent Behaviors: Evaluating and Training Agents on Sequences of Tasks*, the same authors and an OpenReview link. Its API returned 403 and its page reached a browser challenge; failures are archived without retries. This is a newly captured fixed-arXiv release review, not a claim of no prior paper or a complete workshop-to-arXiv diff.

### Related mechanisms and limits

The existing [GRPO write-up](../2402.03300-grpo/README-en.md) was read. Both approaches avoid a separate critic, but standard GRPO normalizes responses to one prompt. Seq-RL centers across continuations and positions under one prefill using token weights, without standard-deviation normalization, and adds future mean local reward to current-scenario tokens. State distribution, credit unit and baseline all change; increasing context length alone is not Seq-RL.

The paper does not causally separate environment corruption, compaction loss, stale beliefs and reduced verification. Task order is fixed and training covers one 30B model. Section 6 discloses an excluded pilot container that leaked hidden Git history, letting agents recover gold patches and reach a spurious 100%. That is evaluator exploitation, not capability. The final protocol scrubs history and disables internet; oracle actions/reference patches must not be exposed to the evaluated agent.

### Full experiment and cost

Appendix C.1 reports full-model Muse Glimmer-30B training, 128K context, 32 prefill groups × 8 continuations × 6 scenarios per update and asynchronous policy lag at most 16. Training uses **32 NVIDIA H200 nodes**, not “32 GPUs.” Each Seq-RL configuration ($β=0.85$ or 1) takes about **25,000 H200 GPU-hours**; Seq-RL without prefill takes about 22,000, prefill-only about 19,000, and single-task RL about 15,000. These are author-reported costs, not local measurements.

One A100 or A30, or a local Mac, cannot support the complete multi-arm training and long-sequence evaluation campaign. The SWE benchmark README additionally warns that a full run can require hundreds of GB of container images and many hours; this is also not locally measured. The terminal decision is `not_reproduced_high_cost`, review DONE, with no downloads, probes or automatic retries. Unverified availability of internal scenarios/harness is a separate asset limitation, not a substitute for the published cost basis. No arithmetic kernel is implemented: executable equations would not demonstrate persistent-agent capability.

### Sources

Reviewed on 2026-12-02: fixed-v1 byline and official submission history, Sections 3–6, Tables 2/3/10–14, Appendix A, C.1/C.3/C.4, and project code links. Full-text HTML SHA256: `465bcced31150cb80e83b768bfff20e29403b5051860754e43e06f6c9465b826`; project SHA256: `fd48f29db97e353625ea97e7070bc163d3d50c1d631f71bae3907db390abc2c7`. No complete revision diff or exhaustive associated-repository commit review is claimed.
