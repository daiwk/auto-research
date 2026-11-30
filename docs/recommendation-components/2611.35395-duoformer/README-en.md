<!-- source-sha256: a212a2b43fe58d91a1142501068cb37b904363726c684347ca8bf53da435f538 -->
# DuoFormer: parallel shared learning and task-specific interpretation

[简体中文](README.md)

> `component_only`, CPU L1: role masks, explicit low-rank increments and CDGR operators. Not a full recommender, training result or reproduction of production gains. The complete experiment is **not reproduced because of high cost (review DONE)**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](https://arxiv.org/abs/2611.35395v1), fixed v1 |
| Company / institution | First author Xiangming Li, equal-contribution attribution with Shijie Zhu; all authors list Alibaba Group in the fixed paper |
| First publication | **2026-11-26 01:31:31 UTC**; captured here on November 30, not inferred from conference year or discovery date |
| Author code | No dedicated author repository in fixed v1; no independently verified method implementation found in this review. This does not imply it will never be released |
| Local adapter / stable key | `adapter: null`; `duoformer`; `auto_research.reproductions.duoformer_components.diagnostic` |
| Local implementation | `src/auto_research/reproductions/duoformer_components.py`; `tests/test_nov30_industrial_components.py` |

## Original method

### Motivation and changes

Sharing an encoder before specializing tasks makes early interactions task-agnostic. DuoFormer develops shared features and task-specific hub/facet tokens in parallel from early layers. Facets retrieve features; hubs consolidate and communicate across tasks. Low-rank key/value increments reinterpret a shared feature for each task. CDGR uses previous gradient disagreement to attenuate shared updates and amplify adaptation updates without altering forward values.

```mermaid
flowchart LR
 A[Heterogeneous features and sequences] --> B[Shared feature tokens]
 C[Task hubs and facets] --> D[Role-masked interaction]
 B --> D
 B --> E[Task-gated low-rank K/V increments]
 E --> D
 D --> F[Task predictions]
 F --> G[Gradient signatures and EMA]
 G --> H[Next-step CDGR routing]
 H --> D
```

<!-- paper-figure:start -->
### Original figure

[![DuoFormer Figure 2: parallel channels, role masking and gradient routing](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35395v1#page=4)

Original **Figure 2**, PDF page 4. The entire diagram, legend and caption were visually checked; only unrelated text was cropped. Attribution remains with the authors under the paper's CC BY 4.0 license. [Source, crop coordinates and hashes](assets/provenance.json).
<!-- paper-figure:end -->

### Equations

Eq.11 uses queries as rows and keys/values as columns. Shared features S read only S; hubs H read all H and their own facets F, **not S directly**; facets read S and their own H/F, never foreign facets directly. Optional causal hubs additionally follow task dependency order.

Eq.13 applies an explicitly learned gate:

$$
\Delta k_{t,i}=\frac{\alpha}{r}[(s_iA_K)\odot\gamma^K_{t,i}]B_K.
$$

The V path is analogous. Increments apply only to facet-to-feature retrieval. Gradient signatures concatenate task-loss gradients with respect to shared K/V. Eq.21 normalizes before EMA. **Current routing uses the previous EMA; new gradients update the next step's state.** With equal other-task weights:

$$
d_{t,i}=\max(0,-\cos(\bar g_{t,i},\sum_{u\ne t}\bar g_{u,i})),\quad a_{t,i}=e^{-d_{t,i}/\tau}.
$$

Eq.25, $R(x,a)=\operatorname{sg}(x)+a(x-\operatorname{sg}(x))$, leaves the forward value unchanged but scales its gradient by a. Eq.26 uses a for shared paths and $1+\rho(1-a)$ for adaptation paths. The published defaults are $\tau=.25,\rho=1$; this is not one common multiplier on task losses.

### Reported results

Table 1 reports mean AUC 0.8755, 48.84M dense parameters and 2.42 TFLOPs; UniFormer reports 0.8718. These are private-data paper results, not local measurements. Section 4.6 describes a seven-day, 5%-traffic A/B in Taobao sponsored-search ranking: CVR **+1.40%**, GMV **+1.41%**, favorite rate +2.62% and cart rate +1.87%. Relative business lifts are not AUC differences. No confidence intervals are supplied; none are invented here.

## Local implementation and limits

### Protocol and code

`role_mask` constructs Eq.11. `low_rank_increment` executes Eq.13 with caller-supplied factors and gates; it does not pretend to learn Eq.12's gating network. `ema_signatures` and `routing_coefficients` implement Eqs.21–24. `cdgr_step` computes old-state routing before returning new state without mutation. `gradient_route` builds an actual PyTorch **CPU** stop-gradient graph, enabling a real backward check.

Missing components include tokenizers, complete masked attention/FFN, learned gates, task heads, end-to-end training and dataset loading. There is no CUDA path, capability claim or Evolve integration. V1 supplies no default beta/epsilon, so callers must specify them. Zero-norm signatures or other-task consensus make cosine undefined; this boundary rejects them rather than guessing agreement. Diagnostic beta=.5 and epsilon=1e-8 are local teaching settings.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.duoformer_components import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov30_industrial_components.py -q
```

### Results and negative controls

Opposing unit gradients give shared factor $e^{-4}\approx0.0183156$ and adaptation factor approximately 1.9816844. Shared value 2 plus increment .5 still produces 2.5, while actual backward gradients receive their respective factors. This is a mechanism control, not CVR improvement. [Three-seed component evidence](metrics/component-cpu-seeds42-44.json) and [raw execution](../../research-audits/nov30-latest/raw-cpu.json) bind the executed source. Seeds vary small controls, not three independent recommendation experiments.

Tests enumerate mask directions, prohibited cross-task edges and optional hub order; check low-rank products, leave-one-out consensus, EMA timing and actual autograd; and reject invalid dimensions, nonfinite values, invalid gates, undefined cosine, boolean numbers and non-CPU calls. Identical forward values do not imply identical optimization dynamics; forward finite differences cannot replace the stop-gradient backward check.

### Full-experiment cost decision

Section 4.1 uses roughly **17 billion private examples** from one month and **32 H20 GPUs**, batch 4,096 per GPU, plus ten baselines, ablations, scaling and production A/B. One A100/A30 or a Mac cannot replace this data and compute. The 48.84M dense count alone does not establish affordability. Total GPU-hours are undisclosed. The complete experiment is **not reproduced because of high cost (review DONE)**: no downloads, probes or automatic retries. CPU operators do not reopen full training.
