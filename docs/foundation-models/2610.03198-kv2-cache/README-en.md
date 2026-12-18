# KV²: sparse reconstruction probes and local eviction scores

<!-- source-sha256: 7c4a522330c48cd0132f515d50692bcd28f88fec46d4fd997c535eb9db2932e7 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2610.03198v1) · [PDF v3](https://arxiv.org/pdf/2610.03198v3) |
| Company or author institution | Johannes Wesch, Karlsruhe Institute of Technology. Institutions: Karlsruhe Institute of Technology |
| Original publication date | **2026-10-02 12:11:35 UTC** (arXiv v1), fixed reviewed v3 2026-12-03 17:05:18 UTC |
| Author source code | [Public author source](https://github.com/JohannesWesch/KVsquared/tree/1d7d5bd724ec7b3babebcbbe4019001e8fdd5935); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `kv2-cache`, CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/kv2_reconstruction.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Using every cached token as a reconstruction query is expensive. KV² selects sparse chunk probes using KeyDiff, then obtains scores from causally reconstructed full-cache attention.

~~~mermaid
flowchart LR
    A["Mean KeyDiff"] --> B["Chunk top probes"]
    B["Chunk top probes"] --> C["Local attention maxima"]
    C["Local attention maxima"] --> D["Global head masks"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2610.03198v3#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
p_i=(LH)^{-1}\sum_{l,h}d_{i,l,h},\quad n_q=\max(\lfloor\rho|C_r|\rfloor,1),\quad s_{ilh}=\max_j a_{ji}^{lh}.
$$

Section 3 appends probes after the prefilled cache, extracts locally normalized attention and takes maxima across grouped query heads. Scores merge globally per layer/KV head with pinned sinks.

### Evaluation in the paper

For RULER 4K at 2% budget, the paper reports 53.36/49.05 for Llama/Qwen KV² versus 23.22/10.37 for KeyDiff.

## Local reproduction

### Input contract and code mapping

CPU routines consume KeyDiff and already measured chunk reconstruction attention, testing probe selection, maxima and global head masks. Real causal reconstruction and memory measurements are outside the scope.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.kv2_reconstruction import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `selected_queries` | 2 |
| `kept` | 2 |

ordered_query_selection, max_not_average, sink_and_global_best.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Llama-3.1-8B and Qwen3-8B, additional Qwen2.5-7B-1M experiments, long-context prefilled-cache causal reconstruction, multiple RULER/NIAH/LongBench settings. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

LoopCache controls stale draft tokens and loop KV paths; KV² chooses which prefetched cache entries to keep. [Related paper](../2611.24301-loopcache-interface/README-en.md).
