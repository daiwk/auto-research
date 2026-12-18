# ArtRL: rewriting tasks online using training signals

<!-- source-sha256: 7541af05d1f81d015d5d80535b3adbab3696b040e5193727b2653da1031d52e5 -->

[简体中文](README.md)

> CPU L1: binary-group rewrite direction, current-revision signal selection and dual admission verdicts. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.21970v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.21970v1) · [HTML full text](https://arxiv.org/html/2612.21970v1) |
| Company / institution | First author Yichuan Wang, UC Berkeley / Meta Superintelligence Labs. Institutions: UC Berkeley; Meta Superintelligence Labs; Princeton University |
| First public date | **2026-12-14 10:56:54 UTC**, arXiv v1; bulletin 2026-12-15 |
| Author source code | [Public author repository](https://github.com/facebookresearch/ArtRL/tree/3c65dcabdcdcffff224c5289b4354e20254a817d). Public repository created 2026-12-11T01:39:15Z; source paths and README verified at the pinned commit. |
| Local adapter / key | `adapter: null`, `artrl-online`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/artrl_online.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

With a fixed task set, an improving policy produces all-pass or all-fail rollout groups with zero group-relative advantage. ArtRL edits task difficulty using actual success and failure traces, keeping lineage and mixed peer groups for calibration. An independent author writes the verifier; a known solution must pass and a pristine workspace must fail before the background worker publishes a new task version.

~~~mermaid
flowchart LR
    A["Current task revision and binary reward group"] --> B["All-pass harder, all-fail easier"]
    B["All-pass harder, all-fail easier"] --> C["Trace-guided editing with two-level memory"]
    C["Trace-guided editing with two-level memory"] --> D["Independent verifier admission"]
    D["Independent verifier admission"] --> E["Hot-swap for later training draws"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.21970v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\widehat A_i=\frac{R_i-\overline R}{\operatorname{std}(R)+\epsilon},\qquad
P(\text{mixed})=1-p^k-(1-p)^k.
$$

Sections 4–5 issue a signal after an all-pass or all-fail group. Under independent binary success probability p, the chance of a mixed group peaks at p=1/2. Appendix B.1 closes stale revision signals, allows one rewrite in flight per task and prioritizes the latest extreme group for the current revision. A later mixed group closes pending signals. Admission requires reference-solution and untouched-workspace verdicts from fresh containers.

### Evaluation in the paper

Section 6 and Figure 4 report Terminal-Bench 2.1 9B avg@5 of 22.2% for the base, 31.0% for fixed-task RL and 40.2% for ArtRL. The authors also evaluate 35B-A3B and 122B-A10B and transfer across domains/harnesses. Section 5.4 reports median rewrite time of 13 minutes, allowing asynchronous refresh before later draws. No user-production A/B is reported.

## Local reproduction

### Input contract and code mapping

`rewrite_direction` and `mixed_group_probability` operate on explicit binary groups. Given a single task's completed-observation order, current revision and in-flight flag, `select_refresh` implements the three signal-selection rules. `revision_admissible` receives two external Boolean verdicts, with no solution-content input. Editing, persistent concurrent queues, policy training, container builds and runtime rollback belong to the full protocol.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.artrl_online import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

For seeds 42/43/44 the controls construct current and stale revision observations and verify mixed cancellation, newest selection, in-flight blocking and positive/negative admission checks. For k=4 and p=0.5 the mixed probability is 0.875. The diagnostics compute selection and acceptance over supplied events. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Section 6 and Appendix N report 1,235 seed tasks and 9B/35B-A3B/122B-A10B policies. The 9B run uses 128 H100s for 35 hours (4,480 GPU-hours), with an author estimate of USD 37,300 including sandboxes and coding agents. The full setup exceeds the available budget. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

T1 organizes long-horizon terminal tasks and rollout feedback for policy learning. ArtRL changes task revisions online when mixed gradients disappear, with independent verification constraining environment edits. Both training loops require actual task execution. [Related paper](../2609.11042-t1-terminal-rl/README-en.md).
