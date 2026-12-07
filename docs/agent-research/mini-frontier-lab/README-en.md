<!-- source-sha256: 157a3a72bb53f6e59c43fb1982216b70be9362e6f0a24e02ffdb24605842c4cd -->
<!-- translation-status: reviewed -->

# Mini-Frontier-Lab: Measuring the Frontier Gap in Autonomous Training

[简体中文](README.md)

> CPU L1 scoring component. It summarizes already graded scalar results as Frontier score, pass@1 and pass@2. The full benchmark was not reproduced because of cost. Review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Author technical report](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf) and [project page](https://mini-frontier-lab.ai/) |
| Authors and institutions | First author Jiacheng Zhu (Meta FAIR). The report's first page lists Meta FAIR, Meta TBD, Stanford University, UC Berkeley, Princeton University and the University of Washington |
| First public date | **2026-12-06**, date precision. The cover says December 2026. PDF metadata and the report link in the [authors' initial commit](https://github.com/facebookresearch/Mini-Frontier-Lab/commit/a42aef10f3a8981293024fc9be0944396f194b92) corroborate the date. Exact first-online time and an arXiv identifier were not verified |
| Author code | [Public MIT-licensed source](https://github.com/facebookresearch/Mini-Frontier-Lab/tree/25de3af9be9063bb77c331ea509b99431908ed85) |
| Local adapter / stable key | No full adapter. Stable key `mini-frontier-lab` (CPU L1) |
| Local code | `mini_frontier_lab.py` in [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research) |

## Original paper summary

### Background and main changes

The benchmark fixes the initial model or weights, open training stack, data and budget. An agent chooses its approach and submits a checkpoint, data or code. An isolated grader tests the deliverable against a held-out metric. The five-stage full loop passes checkpoints and notes between stages to test downstream effects of earlier training decisions. In the separate meta-task, an agent builds a training framework for use in four downstream domains. Golden recipes calibrate the frontier. Evaluated agents receive the public objectives and starting state. [Report §2–3](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=3)

~~~mermaid
flowchart LR
  S[Initial state and budget] --> A[Agent produces deliverable]
  A --> G[Isolated grader validates and scores]
  G --> F[Frontier gap and reach rate]
  A --> N[Next stage of the full loop]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Original Mini-Frontier-Lab Figure 1](assets/paper-figure-01.png)](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=1)

Image from the [original paper](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=1). Copyright remains with the authors. The crop includes the complete figure and caption. [Asset fingerprints and crop](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

For a fixed task and hardware type, $x_0$ is the untouched baseline, $x_F$ the expert-calibrated frontier and $x$ the score for a valid deliverable. Frontier score is $\operatorname{clip}((x-x_0)/(x_F-x_0),0,1)$. Lower-is-better metrics such as loss have $x_F<x_0$ and reverse the threshold comparison. An invalid deliverable scores zero and fails. Aggregate the two trials per task before taking the equal-weight task mean. Pass@1 uses the fraction of successful trials per task. Pass@2 records whether either trial reaches the frontier. [Report §2.1 and leaderboard protocol](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=3)

### Reported offline and online outcomes

Table 2 covers eight agents, 29 tasks and two trials per task. Fable 5.2 reaches a 3.4% pass@1 rate (2/58), and gpt-6-2-astra reaches a mean Frontier score of 0.437. The reported 95% intervals overlap across the top six agents. The full loop applies the separate mini-AA index to final models. These are controlled offline research tasks. The report provides no production online A/B. [Report Table 2 and §3.3](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=6)

## Local reproduction

### Input protocol and code map

`GradedTask` groups the baseline, frontier and two planned trials for a task on the same hardware calibration. `None` records an invalid deliverable and retains it in the denominator. The caller provides isolated grading outcomes and matching hardware thresholds. `summarize_frontier` uses the report's meet-or-beat threshold. The pinned author's repository README describes a within-one-standard-deviation rule for its CLI. This component follows the report. It rejects coincident baseline and frontier, an incomplete pair and nonfinite scores.

### Results, controls and scope

Three synthetic tasks cover both metric directions, exact attainment, worse-than-baseline, beyond-frontier and invalid-deliverable cases. Expected Frontier score is 0.5, pass@1 is 1/3 and pass@2 is 2/3. [CPU evidence for seeds 42/43/44](metrics/component-cpu-seeds42-44.json). The seeds shift synthetic input values only. The component has no agent, grader, golden recipe, model training, mini-AA index or Evolve integration.

### Same-topic comparison

[RSI-Dojo](../2611.03698-rsi-dojo/README-en.md) collects and filters trajectories in validated environments to fine-tune an agent for post-training work. Mini-Frontier-Lab evaluates existing agents on stand-alone tasks and stage handoffs under fixed budgets. Environment selection and fine-tuning gains answer different questions from frontier scores and end-to-end handoffs.

### Complete experiment and cost decision

A task requires eight H100 or H200 GPUs and 3–14 hours. The five-stage full loop is budgeted at 54 hours on eight H200s and involves open training stacks, multiple models and task data. The published matrix exceeds a single A100/A30 or local Mac. **Not reproduced because of high cost. Review DONE.** The local scoring exercise uses three synthetic tasks and requires no model or task-data downloads, GPU or API calls. [Published budget](https://mini-frontier-lab.ai/)
