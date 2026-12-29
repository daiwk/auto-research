<!-- source-sha256: 1d75769c5e083fbd8a353e2ba8c1dc8ead73933c0d0300fab8fd11b2bb7cdecc -->
# SourceKV: Efficient KV Retrieval for Long-Context LLM Inference via Head-Level Index Sharing

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.41824v1) · [PDF v1](https://arxiv.org/pdf/2612.41824v1) |
| Institution | Chengwu Long · Xiamen University / Huawei Technologies Ltd. / LingQiong AI Lab, Shanghai Smart Logic Technology |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 06:17:58 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `sourcekv` · CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/sourcekv.py` · `tests/test_dec29_sourcekv.py` |

## Paper summary

Many KV heads retrieve similar positions during long-context decoding. SourceKV scores the entire history for a few source heads. Each target reuses their indices and reads its own keys and values.

~~~mermaid
flowchart LR
    A["Average visible probabilities"] --> B["Measure target output error"] --> C["Solve segmented routes"] --> D["Reuse indices and fetch missing pairs"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 4 of the paper](https://arxiv.org/pdf/2612.41824v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 2 and 9–10 average attention probabilities across grouped queries and then over visible observation queries per position. Equation 5 measures output MSE relative to each target’s own selection. Algorithm 1 minimizes the worst error by segmenting layers with exactly K sources and at most U sources per layer.

### Offline and online results

In Table 7, the authors report 45.26 ms per token for FreeKV and 37.26 for SourceKV on an A800 with 128K input and 512 output tokens. Table 9 gives RULER scores of 87.70 for SourceKV and 59.45 for random sources. No online A/B experiment is reported.

## Local reproduction and limits

The NumPy reference implements causal calibration, optimal route reconstruction and incremental retention and fetching from Algorithms 1–2. Small tensors check incremental retrieval against a fresh gather. No model benchmark or GPU kernel was run.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.sourcekv import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `source_heads` | 3 | 3 | 3 |
| `calibration_worst_mse` | 0.428883 | 0.452456 | 0.392444 |
| `retained_pairs` | 16 | 18 | 3 |
| `fetched_pairs` | 44 | 42 | 57 |
| `max_cold_gather_error` | 0 | 0 | 0 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

GQA shares keys and values among query heads. SourceKV shares retrieval indices across KV heads with separate histories. Both can operate together. The count of source heads alone cannot determine persistent cache size.

## Full experiment

Page 5 calibrates each model and budget on 100 RULER prompts of length 32K, then uses FlashInfer and custom CUDA kernels on an A800 80GB. The six-model, four-benchmark study and 128K latency tests exceed the local CPU budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
