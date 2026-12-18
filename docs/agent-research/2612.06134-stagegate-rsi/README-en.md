# StageGate-RSI: six promotion gates for paired evaluation

<!-- source-sha256: 28e54b8e6bb2808b645ff4a6edf0393c9fbfcc5ad4d2e716795bfcbdf3f71f9c -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.06134v1) · [PDF v1](https://arxiv.org/pdf/2612.06134v1) |
| Company or author institution | Jingyang Lu, Google. Institutions: Google |
| Original publication date | **2026-12-03 17:36:07 UTC** (arXiv v1), fixed reviewed v1 2026-12-03 17:36:07 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `stagegate-rsi`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/stagegate_rsi.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Threshold shifts can trade pre-fix recall for post-fix specificity, while stochastic runs cause selection noise. StageGate preregisters symmetric constraints and independently confirms a selected candidate.

~~~mermaid
flowchart LR
    A["Replicated parent"] --> B["Disjoint mining/scoring"]
    B["Disjoint mining/scoring"] --> C["G1–G5"]
    C["G1–G5"] --> D["Independent G6"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.06134v1#page=10), PDF page 10, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
MDE=\frac{1.645+.842}{1.96}W,\quad\Delta_{min}=\max(W/1.96,MDE/2),\quad (b-c)_{crit}=\lceil1.96\sqrt{2N(1-\mu_{Agr})}\rceil.
$$

Algorithm 1 gates failures, parse rate, token budget, symmetric recall/specificity floor and effect floor, then requires the independent-confirmation mean to satisfy the last two.

### Evaluation in the paper

The paper reports 65+ campaigns and about 350M tokens; stage attribution gives +32.36pp specificity with fixed hypotheses. An exploratory L1 specificity gain is blocked when recall and cost deteriorate.

## Local reproduction

### Input contract and code mapping

The CPU component reads externally measured statistics and fixed thresholds to check budget, Pareto floors and confirmation. It does not run a vulnerability-discovery agent or expose gold labels to one.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.stagegate_rsi import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `effect_floor` | 0.0126887755 |
| `critical_net_wins` | 13 |

symmetric_floor, token_gate, confirmation_required, confirmed.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

65+ live evaluation campaigns, approximately 350M tokens and 2,888 internal issue-derived paired code snapshots, with revision-jailed agents and independent replication. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

ProofEvolve operates on an externally verified proof DAG; StageGate governs candidate promotion with replicated effects and two class-specific rates. [Related paper](../2608.26334-proofevolve/README-en.md).
