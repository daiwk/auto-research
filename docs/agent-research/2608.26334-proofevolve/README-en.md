# ProofEvolve: partial proof closure and persistent symbolic knowledge

<!-- source-sha256: 8195688c2f5aab7394be0c0f0e6efb884d737d9b55a46c84992d037705bac169 -->

[简体中文](README.md)

> CPU L1: closure and counterfactual frontier gain on supplied kernel-accepted AND-OR DAGs. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2608.26334v1) · [Fixed full PDF](https://arxiv.org/pdf/2608.26334v1) · [HTML full text](https://arxiv.org/html/2608.26334v1) |
| Company / institution | First author Wenqian Ye, University of Virginia / Meta AI. Institutions: University of Virginia; Meta AI |
| First public date | **2026-08-26 19:15:27 UTC**, arXiv v1; original bulletin date not re-established in this batch |
| Author source code | [Public author repository](https://github.com/facebookresearch/proofevolve/tree/f684acd849771dc3a56d160d44017461aac984d6). Public repository created 2026-12-17T02:46:29Z; source paths and README verified at the pinned commit. |
| Local adapter / key | `adapter: null`, `proofevolve`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/proofevolve_closure.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Binary whole-proof success gives little feedback for unfinished proofs. ProofEvolve represents Lean-kernel-accepted constructors and child obligations as an AND-OR DAG. The LLM proposes decomposition, repair and schema recombination, while a descriptor-indexed archive preserves different strategies. Closed subgraphs can become reusable schemas across targets.

~~~mermaid
flowchart LR
    A["Target and accepted DAG"] --> B["LLM proposal and Lean admission"]
    B["LLM proposal and Lean admission"] --> C["AND-OR closure and frontier gain"]
    C["AND-OR closure and frontier gain"] --> D["Strategy archive"]
    D["Strategy archive"] --> E["Cross-target schema library"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2608.26334v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\rho(e)=\frac{1}{|ch(e)|}\sum_{u\in ch(e)}\rho(u),\qquad
\rho(s)=\begin{cases}1&\text{closed}\\0&\text{open leaf}\\\max_{e\in out(s)}\rho(e)&\text{otherwise}\end{cases},
$$

$$
\rho(D)=\rho(r),\qquad \Delta_D(s)=\rho_D^{[s\mapsto1]}(r)-\rho_D(r).
$$

Section 4.2, Eqs. (8)–(13) average conjunctive child obligations uniformly and take the maximum over alternative edges. Closed states score one and open leaves score zero. Positive weights and DAG induction make root score one equivalent to closure. Counterfactually setting an open frontier state to one and recomputing the root yields its scheduling gain. The archive uses strict within-cell improvement and closure-softmax parent sampling.

### Evaluation in the paper

Section 5.1, Table 1 matches Claude Opus 4.8 and budgets. ProofEvolve solve rates are 71.2%, 53.3% and 49.0% on PutnamBench, IMO-LeanProofBench and CombiBench, averaging 57.8%. LEAP averages 50.5%, with 50.0% on CombiBench. Successful proofs receive independent Lean-kernel verification. These are offline theorem-proving results.

## Local reproduction

### Input contract and code mapping

`verified_closure` receives a finite, externally accepted graph. A zero-child edge represents a checked closure; no outgoing edge represents an open leaf. Undeclared children, duplicate conjunctive children and cycles are rejected. Exact Fraction means avoid rounding almost-complete states up to one. `frontier_gains` recomputes counterfactual root gain for reachable open leaves. The component emits no Lean proofs and does not read author-supplied solved targets.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.proofevolve_closure import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

A constructed half-closed conjunctive edge and open alternative give root closure 0.5. Either unresolved leaf has counterfactual root gain 0.5; score one is reached after an externally declared closing edge. Unit tests cover shared subgraphs, cycles and missing nodes. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Section 5.1 uses Claude Opus 4.8 API, Lean/Mathlib and matched parallel attempts over three full mathematical benchmarks. The authors report up to 224 B200s for open-model hosting. The paper first appeared in August; the official Meta repo was created on December 17 with source and verified proofs. The full search campaign is closed for cost. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

AlphaEvolve evolves candidate programs scored by executable evaluation. ProofEvolve keeps a Lean-kernel-accepted obligation graph for a formal target, deriving partial scores from its structure. External program scores and local rational closure have different semantics. [Related paper](../2506.13131-alphaevolve/README-en.md).
