# Shared memory: external valid-world coordination scoring

<!-- source-sha256: 85ace519f1d3bb7814c64f6bc51a2b099b3330d51249aebd70a0c140dae85872 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.12412v1) · [PDF v2](https://arxiv.org/pdf/2611.12412v2) |
| Company or author institution | Pekka Abrahamsson, Tampere University. Institutions: Tampere University |
| Original publication date | **2026-11-09 13:43:52 UTC** (arXiv v1), fixed reviewed v2 2026-11-16 08:28:31 UTC |
| Author source code | [Public author source](https://github.com/GPT-Laboratory/emergent-echoes/tree/410cd32d337c453eaf3375f2998f0074fd23abf6); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `shared-memory-world`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/shared_memory_world_metrics.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

A four-agent shared-store experiment distinguishes cross-agent reads of another agent's current value from joint correctness of the two dependent agents.

~~~mermaid
flowchart LR
    A["External validity verdict"] --> B["Cross-read observation"]
    B["Cross-read observation"] --> C["Joint correctness"]
    C["Joint correctness"] --> D["Wilson and attrition bounds"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2611.12412v2#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\hat p=\#\{valid\land cross\}/n_{valid},\quad [\#cross_{valid}/n_{launched},(\#cross_{valid}+n_{excluded})/n_{launched}].
$$

The valid-world denominator follows the two dependent agents; invalid self-contained agents do not automatically exclude a world. All-launched cross-access is separate, as are Wilson intervals and attrition bounds.

### Evaluation in the paper

Both implementations find joint success disappears with private stores. Removing the workspace-check sentence changed one model's coordination from 50/50 to 1/50; a cross-read does not by itself identify intent.

## Local reproduction

### Input contract and code mapping

The CPU external evaluator receives Boolean validity/correctness for two dependent agents and a recorded cross-read. It computes denominators and intervals; no evaluated agent receives answer content.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.shared_memory_world_metrics import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `valid_worlds` | 2 |
| `joint_success` | 1 |

valid_world_denominator, joint_not_read, all_launched_read_distinct, attrition_bounds.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Nine models from three providers in two independently built implementations; protocol reports 6,910 Phase A calls and 3,301 amendment calls, with locked live reruns. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

MemFolder concerns retrieval/folding fidelity; this shared-store experiment concerns outcomes under cross-agent visibility. Their evaluators cover different phenomena. [Related paper](../2611.26427-memfolder/README-en.md).
