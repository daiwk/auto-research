# Memryoshka: progressively coarsen video evidence instead of deleting it at once

<!-- source-sha256: e53018bd611538ee6d79c530826820fec961151d171763c9fb11b4f0c59d7546 -->



[简体中文](README.md)

> **CPU L1 mechanism diagnostic.** Numerical progressive coding and price allocation only; no vision encoder, video QA or model-capability results.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Memryoshka: Adaptive-Fidelity Video Memory for Streaming VLMs](https://arxiv.org/abs/2611.35456v1) |
| Institutions | First author Ahmadreza Jeddi: University of Toronto / Vector Institute / University Health Network; collaborators include UBC, Stanford, Waterloo, Samsung AI Center Toronto, York and NVIDIA |
| Original publication | 2026-11-26 03:06:29 UTC, v1; newly captured on November30, not first published then |
| Author source code | No verifiable method repository found in fixed v1 or the [project page](https://armenjeddi.github.io/memryoshka/) as of2026-11-30; the demo does not establish a complete source release |
| Local key | `memryoshka`; no registered Adapter or Evolve integration |
| Local code directory | [`src/auto_research/foundation_models/`](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models/), module `memryoshka.py` |

## Original paper

### Motivation and mechanism

Streaming memories are written before future questions are known. Storage and readout have separate budgets. Memryoshka projects visual tokens onto a fixed PCA basis and stores nested bit codes. A shared bit price selects frames, tokens and precision. Increasing the price only truncates or removes old codes, without revisiting past frames. Query-conditioned retrieval later selects retained evidence.

```mermaid
flowchart LR
    V[Encoded visual tokens] --> P[PCA and 8bit quantization]
    P --> N[Variance-gain ordered nested codes]
    N --> W[Shared-price writer]
    W --> M[Budgeted frame and token prefixes]
    Q[Question embedding] --> R[Read-only retrieval]
    M --> R --> D[Decode saved prefixes]
    D --> L[Frozen VLM answer]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Figure 2: coding, writing and reading](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35456v1#page=4)

> Fixed-v1 Figure2, page4; not local results. Copyright remains with the authors. [Provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Equations

Standardize $z=W^\top(v-\mu)/\sigma$ and quantize $j=\operatorname{clip}(\lfloor256(z+3)/6\rfloor,0,255)$. Order bits by descending $\sigma_k^2\gamma(p)$, breaking ties by component then bit index. Decode with Gaussian interval **conditional means**, with infinite outer tails, not interval midpoints. The first bit recovers$2/\pi$ of standardized variance. Prefix value$e(r)$ is recovered in-basis variance, not QA correctness.

Choose the token option maximizing$\alpha_i\nu_t(e(r)-e_0)-\theta(r+b_{tok})$. Nonpositive surplus discards; equal positive surplus chooses the shorter code. Keep a frame only if total token surplus strictly exceeds$\theta\beta$. Existing codes only admit shorter prefixes. On overflow, AppendixA.2 brackets and bisects log-price60 times, retaining the feasible end and10%headroom.

### Paper results

Table1 reports a six-benchmark average59.7 at7.2MB/1000readout positions, versus59.4 for Full-Memory at the same readout budget. Adding four recent frames gives62.0, a different configuration. The roughly1000x storage comparison uses6.6GB of one-hour visual tokens, not total GPU memory or end-to-end speed. No online A/B is reported.

## Local diagnostic

### Inputs and code mapping

`ProgressiveCodec` consumes a supplied PCA basis/mean/scales and executes actual quantizer bits, arbitrary-prefix truncation and interval-mean decoding. `allocate_at_price` implements fixed-price decisions; `fit_price` computes format size and raises the price. Importance/novelty are supplied numbers, not claimed vision attention or LongCLIP outputs. No retrieval reader, model-derived PCA fitting, full memory-file implementation or deployed compression is provided.

Size arithmetic includes24-bit token metadata,4152-bit frame information,84-byte overall header,4112-byte novelty buffer and29-byte kept-frame records. This is paper-format accounting, not Python RAM or a measured packed file.

### Checks and limits

[Frozen three-seed metrics](metrics/component-cpu-seeds42-44.json) come from source commit `3f4482ef714cfd713362e4269367603c731c70b3` and the [unified CPU run](../../research-audits/nov30-latest/raw-cpu.json). All mechanism checks pass for seeds 42/43/44; the teaching-format size is 4,391 bytes in each. The 0.187439-second duration covers all nine CPU components and three seeds, **not this paper alone or video-processing throughput**. Independent tests additionally enumerate optimal bit allocations at every budget and fixed-price surrogate decisions/ties; test truncation without resurrection, format overhead, headroom and invalid inputs. Seeds vary small numerical fixtures, not independent QA experiments. CPU only; CUDA/MPS reject. No capability comparison or Evolve promotion.

### Same-topic comparison

[ViMoD](../../multimodal-models/2610.12060-vimod/README.md) retains original Fine KV for TRACE to recover during generation. Memryoshka discards old bits permanently; missing bits cannot be recovered. Active working-set budgets and question-agnostic long-term storage are distinct. Neither free Fine KV nor QA-optimality from PCA-error optimality may be inferred.

### Full campaign and cost decision

**Not reproduced for high cost; review DONE.** Fixed v1 §4/AppendicesB,C,E use Qwen2.5-VL-7B, LongCLIP and48GBL40S GPUs, PCA from2000frames/504000tokens, six long/streaming benchmarks,30–140minute LVBench and TimeScope up to180minutes, plus budget/backbone sweeps. A singleA100/A30 or Mac is not allocated this full encoding/generation matrix. No invented total time/fee, model/data downloads, costly probe or automatic retry.
