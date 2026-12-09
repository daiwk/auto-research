# Sample-efficient self-training: measuring difficulty per generated token

<!-- source-sha256: 6b144378fa5339aa4c4a225714911493e0a4a771cd8f4d0d3b67e138509660bb -->
[简体中文](README.md)

> CPU L1 offline statistics. Implements the paper's 8/8 split-half variance per token and the IID Bernoulli mixed-group probability. The full sampling and judging campaign was too costly to reproduce. Cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Sample-Efficient Self-Training and Self-Play for Large Language Models, fixed v1](https://arxiv.org/abs/2612.10086v1) · [Full text](https://arxiv.org/html/2612.10086v1) · [PDF](https://arxiv.org/pdf/2612.10086v1) |
| Institutions | First author Deep Shah and coauthor Nehal Kathrotia both list Google, Mountain View |
| Original publication | **2026-12-06 23:01:15 UTC**, arXiv v1. The arXiv bulletin date was December 8. |
| Author code | No public author implementation found in fixed v1 or targeted title and author searches. Section VIII-D promises the full rollout bank, audit logs and evaluation pool, which were unavailable in this review. |
| Local adapter / key | `adapter: null`, method key `self-training-efficiency`, full identity `post-training:self-training-efficiency` |
| Local code | `src/auto_research/post_training/self_training_efficiency.py` and `tests/test_dec09_self_training_efficiency.py` |

## Original paper

### Motivation and changes

Skipping one problem's rollouts saves a number of tokens that depends on difficulty and output length. The paper analyzes the signal and cost of self-training stages per generated token and tests two assumptions on a fixed rollout bank. The first test measures how reward variance per token changes across pass-rate bins using separate rollout halves. The second measures whether judges make correlated mistakes. The local component implements the first test's single-split calculation.

```mermaid
flowchart LR
 R[Sixteen offline records per problem] --> A[Bin with Half A pass counts]
 R --> B[Measure reward variance and output length on Half B]
 A --> S[Summarize Half B in each Half A bin]
 B --> S
 S --> T[Divide mean variance by mean output tokens]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 1 with variance per thousand tokens and output-length ratios](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.10086v1#page=8)

Figure 1 and its full caption were cropped from page 8 of the fixed-v1 PDF. Copyright belongs to the original authors. The paper is licensed CC BY 4.0. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Section VIII-B randomly assigns each problem's 16 rollouts to two disjoint halves of $h=8$ each. Half A's pass rate $p_A$ assigns the bin. Within each bin, the estimator uses Half B's pass rates $p_B$ and mean output lengths $L_B$ to score reward variance per thousand tokens:

$$
\text{score}(p_A)=1000\frac{\operatorname{mean}\left[\frac{h}{h-1}p_B(1-p_B)\right]}{\operatorname{mean}[L_B]}.
$$

The estimator divides two means. Dividing by length before averaging would give short problems different weights. Reusing Half A would make the same rollouts determine the bin and measure variance. Sections II-C and VIII-B also discuss $1-p^8-(1-p)^8$, the probability of seeing both outcomes in eight IID Bernoulli draws. The component computes it separately from the variance proxy in Figure 1a.

### Published evidence

In fixed-v1 Figure 1 and Table III, mixed groups use 1.50–2.63 times the average output tokens per rollout of all-pass groups. No pass-rate bin above 0.50 was detectably better than 0.50 on the primary split-half outcome for any of the three generators. Gemini 3.5 Flash's point estimate peaked at 0.625. The offline study also measured within-problem correlation between judge errors. It did not test online RLVR gains, repeated self-training, or production A/B outcomes.

## Local reproduction

### Data and code contract

`split_half_frontier` takes 16 Boolean or binary integer outcomes per problem, aligned nonnegative integer output-token counts, and a Boolean 8/8 partition. The caller supplies fixed historical records and chooses the split independently before scoring. Empty bins are omitted. A populated bin with zero mean Half B output length is rejected. `mixed_group_probability` directly evaluates the probability of mixed outcomes in eight IID Bernoulli rollouts. The component extracts no answers and runs no models or evaluation tasks.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.self_training_efficiency import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec09_self_training_efficiency.py -q
```

### Controls and limits

Twenty-one focused tests cover the ratio of means, isolation of Half A token lengths, joint permutation of the records, constant rewards, near-zero mixed-group probabilities and input validation. The [three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) use four synthetic problems with fixed half-group counts and lengths. Seeds vary only the column order. Local runs omit the paper's 500 problem-bootstrap replicates, training stages, model sampling, judge protocols, and validation selection. These proxy calculations verify the numeric contract without measuring capability gains, GPU throughput or Evolve.

### Same-topic comparison

[DAPO](../2503.14476-dapo/README-en.md) collects online training rollouts, dynamically discards zero-variance groups, and updates the policy on retained tokens. This paper uses Half A to assign difficulty and Half B to measure available reward variance per generated token. The proxy reveals differences between budgets counted in prompts and tokens. It neither implements the policy loss nor establishes better final capability.

### High-cost full experiments

The static study in Sections VIII-A and VIII-D uses 592 cleaned problems, 22,605 valid rollouts, three generators and three judges. Generators run with thinking disabled and an 8,192-output-token cap. The judge study uses 704 frozen records and includes preview or internal API endpoints. The promised artifacts were unavailable in this review. One A100/A30 or a Mac does not cover the original model and sampling setup. **Too costly to reproduce (review DONE).** No models, tasks or rollout data were downloaded and no paid APIs were called.
