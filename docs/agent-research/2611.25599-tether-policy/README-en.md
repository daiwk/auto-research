# Tether: state-aware abstract policy semantics

<!-- source-sha256: bc2b8b7e0b20077137f908c78b869cc8d8de27d3732b4348926cd9fcc91fad33 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.25599v1) · [PDF v1](https://arxiv.org/pdf/2611.25599v1) |
| Company or author institution | Meghana Aparna Sistla, Google DeepMind. Institutions: Google DeepMind, Google, University of Pennsylvania, University of Wisconsin-Madison |
| Original publication date | **2026-11-19 06:46:27 UTC** (arXiv v1), fixed reviewed v1 2026-11-19 06:46:27 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `tether-policy`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/tether_abstract_policy.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Agent actions accumulate information flow across files and network operations. Tether defines taint, resource labels and policy composition on a lattice.

~~~mermaid
flowchart LR
    A["Abstract action"] --> B["Rules and requirements"]
    B["Rules and requirements"] --> C["Lattice transition"]
    C["Lattice transition"] --> D["New labeled state"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2611.25599v1#page=6), PDF page 6, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\delta_{read}(\mathcal T,\sigma)=(\mathcal T\sqcup\sigma(r),\sigma),\quad\delta_{write}:\sigma'(r)=\sigma(r)\sqcup\mathcal T,\quad \hat\delta_\Pi(S,a)=S\ \text{if denied}.
$$

Section 3.4 gives matching denials priority, grants relax only a no-match fallback, and requires conjoin globally. A rejected action preserves the abstract state.

### Evaluation in the paper

Section 6 evaluates agent-control traces from two benchmarks, one with 88 Linux containers and another with 340+ tasks, alongside mechanized semantics.

## Local reproduction

### Input contract and code mapping

The CPU reference instantiates a finite product lattice for abstract content read/write/delete/copy and supplied policy outcomes. It runs no OS action and is not a deployed monitor or full formal DSL.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.tether_abstract_policy import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `output_label_sum` | 3 |

taint_join, attribute_join, deny_preserves_state, local_deny_overrides_grant, requires_nonbypassable, grant_only_fallback.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Full Lean-verified DSL, transactional OS sandbox, semantic inference and two coding-agent benchmarks spanning 88 Linux containers and 340+ tasks in ten production-like environments, compared with model monitors. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Compaction authorization preserves the original request and trusted entry counters; Tether evaluates abstract actions against accumulated labels. [Related paper](../2611.32194-compaction-authorization/README-en.md).
