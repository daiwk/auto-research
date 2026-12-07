# GRID: select positions to unmask together using effective resistance

<!-- source-sha256: b2979f5608c9df488a678da2d174548429070a8105f750e685d92c8b312ac56a -->

[简体中文](README.md)

> CPU L1 mechanism diagnostic for the one-step graph denoising, effective-resistance coupling and position selection in fixed-v1 Section 4. Full model experiments are too costly and were not reproduced. Review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs, fixed v1](https://arxiv.org/abs/2612.06029v1) · [PDF](https://arxiv.org/pdf/2612.06029v1) |
| Institutions | Technion – Israel Institute of Technology and Amazon Web Services, AGI. First author Harel Mendelman lists Technion and the first-page footnote records work during an Amazon internship or employment. |
| Original publication | **2026-12-03 16:36:51 UTC**, arXiv v1 submission record. The arXiv cs.AI announcement was on December 4. |
| Author code | No public GRID implementation from the authors was found as of 2026-12-07. Baseline repositories such as DAWN are separate projects. |
| Local adapter / key | `adapter: null`, method key `grid-masked-decoding`, domain-qualified identity `foundation-models:grid-masked-decoding`. |
| Local code | `src/auto_research/foundation_models/grid_masked_decoding.py` and `tests/test_grid_masked_decoding.py`. |

## Original paper

### Motivation and changes

A masked diffusion LM can commit several positions in one step. Even without a direct attention edge, two positions can depend on each other through other uncommitted positions. GRID retains DAWN's attention aggregation over the last four layers and heads, attention-sink filtering and confidence-ordered greedy selection. It estimates multi-hop dependency through effective resistance on a denoised graph. Graph vertices are limited to currently masked positions. Prompt and committed tokens still influence the attention weights through the model forward pass.

~~~mermaid
flowchart LR
  A[Masked-position attention and confidence] --> B[Remove self-edges and symmetrize]
  B --> C[Subtract degree-based expected edge weight]
  C --> D[Compute multi-hop coupling via effective resistance]
  A --> E[Commit high-confidence positions directly]
  D --> F[Select remaining eligible positions greedily]
  E --> G[Combine committed positions for this step]
  F --> G
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 3: Dep-Bench dependency structures and one-hop versus multi-hop coupling maps](assets/paper-figure-03.png)](https://arxiv.org/pdf/2612.06029v1#page=7)

Figure 3 and its complete caption on page 7 of fixed v1, cropped from the PDF render and visually verified. [Provenance and SHA256](assets/provenance.json). Copyright remains with the authors. The paper is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- paper-figure:end -->

### Equations and selection rule

Start with the symmetrized attention adjacency $A$ with its diagonal removed. Let $d_i$ denote weighted degree and $V$ its sum across vertices. Equation (2) subtracts the expected edge weight given those degrees.

$$
\widehat A_{ij}=\max\left(A_{ij}-\frac{d_i d_j}{V},0\right).
$$

Equation (3) computes $R_{ij}$ using the graph Laplacian pseudoinverse within each connected component. Equation (4) normalizes inverse resistance by mean weighted degree $\bar d$ across the entire denoised graph. Appendix D assigns zero coupling across components.

$$
R_{ij}=L^\dagger_{ii}+L^\dagger_{jj}-2L^\dagger_{ij},\qquad
q_{ij}=\frac{1}{R_{ij}\bar d},\qquad
q_t^\star=q_0+\delta\left(1-\frac{|M|}{B}\right).
$$

Algorithm 1 commits all positions that reach the high confidence threshold. It considers remaining positions that reach the lower threshold in decreasing confidence order and skips any candidate whose $q_{ij}>q_t^\star$ against a position already selected in this stage. Directly committed positions are outside that conflict check. If both stages are empty, the algorithm commits the most confident position. As masks disappear, the scheduled threshold rises and the conflict rule relaxes.

### Published evidence

Figure 4 compares GRID and DAWN's direct-edge score on Dep-Bench with a shared confidence-ordered selector. On Banded Chain at roughly nine steps, their slot accuracies at depth six are 0.85 and 0.37, respectively. Table 1 reports the fewest steps at 95% of the category-level one-position-at-a-time Top-1 score on ParallelBench. The relative step speedups are 1.06× for Waiting Line, 2.02× for Text Writing and 1.31× for Puzzles. Table 2 reports code and mathematics throughput, which also accounts for additional model forwards. These are offline benchmarks. The paper reports no production A/B.

## Local reproduction

### Data and code contract

`grid_coupling` takes a real square matrix after the caller averages the last four layers and heads, filters sinks and restricts the graph to masked positions. It removes self-loops, symmetrizes and applies Eq. (2). A grounded graph Laplacian and Cholesky solve yield equivalent resistance in each component, with zero assigned across components and on an edgeless graph. `select_grid_positions` takes the maximum marginal probability at each position and implements Eq. (4) and Algorithm 1, returning row indices. Ties follow input row order. The entry point does not run a model forward or produce tokens or text.

~~~bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.grid_masked_decoding import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_grid_masked_decoding.py
~~~

### Controls and limits

Twenty-five targeted tests cover the analytic series path, equivalence with Eq. (3)'s pseudoinverse, zero inter-component coupling and global degree normalization, symmetrization and scale invariance, the two separate selection stages, threshold equality, relaxation and fallback. In a three-node equal-weight path, adjacent coupling is 0.75 and two-hop endpoint coupling is 0.375. A threshold of 0.3 excludes simultaneous selection of both endpoints in the lower-confidence stage. The fixtures contain no checkpoints, real model attention, training data or gold outputs. [Structured results for three CPU seeds](metrics/component-cpu-seeds42-44.json) record numerical checks and selection on synthetic graphs. They do not measure text quality or model inference speed.

### Same-topic comparison

[dQwen3.5](../2609.20751-dqwen35/README-en.md) belongs to the same `generation-paths` topic. It changes an attention/recurrent hybrid backbone to propagate bidirectionally and trains it with a masked objective. GRID consumes marginal predictions and attention from an existing masked model and uses multi-hop coupling to decide what to commit this step. One changes how predictions are made and the other changes when to commit them. Their respective L1 evidence does not establish combined gains.

### High-cost full experiments

**Too costly, not reproduced (review DONE)**, terminal `not_reproduced_high_cost`. Section 5 and Appendices D–E cover LLaDA-8B-Instruct, LLaDA 1.5, LLaDA 2 Mini (16B) and Dream-v0-Instruct-7B, multiple baselines, four code and mathematics datasets, Dep-Bench, 17 ParallelBench tasks and threshold sweeps. The authors used 24 GB A10Gs and ran the 16B model across two GPUs. This batch's single A100 or A30, or local Mac, budget is limited to the small-array diagnostic. No full-experiment timing, checkpoint or training data download, GPU run, model API call or Evolve integration was performed.
