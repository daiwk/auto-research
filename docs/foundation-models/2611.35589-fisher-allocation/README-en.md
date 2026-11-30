# Fisher allocation: deciding which layers receive compression budget

<!-- source-sha256: c9a898aa2f9e231acb57702948881cca1f209dcda44150e8e774103b9cee7bb2 -->



[简体中文](README.md)

> **CPU L1 numerical diagnostic.** FI statistics and allocation only; no loaded/compressed LLM or perplexity/speed claims.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Closed-Form Fisher-Guided Compression-Rate Allocation for Large Language Models](https://arxiv.org/abs/2611.35589v1) |
| Institutions | First author Hai-Long Nguyen: University of Twente; Rosenxt, Nagoya University and Huawei Technologies Finland collaborators |
| Original publication | 2026-11-26 05:50:41 UTC, v1; newly captured on November30, not first published then |
| Author code | No verifiable method repository found in fixed v1/arXiv or bounded title search as of2026-11-30; not a claim that code was never released |
| Local key | `fisher-allocation`; no registered Adapter or Evolve integration |
| Local code directory | [`src/auto_research/foundation_models/`](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models/), module `fisher_allocation.py` |

## Original paper

### Motivation and mechanism

The same low-rank, sparsity or quantization primitive can receive different per-layer budgets. Estimate empirical Fisher from squared per-example calibration gradients. DIFW_Fair allocates through FI shares; DTFMW buys retained Fisher-weighted spectral value. The compressor and allocator are separate. The second-order interpretation assumes a local minimum, Fisher/Hessian, block-diagonal and input-side approximations; it does not guarantee arbitrary aggressive compression.

```mermaid
flowchart LR
    G[Per-example calibration gradients] --> F[Empirical Fisher]
    F --> S[Layer FI shares]
    S --> A[DIFW Fair or Total]
    F --> W[Fisher-weighted SVD]
    W --> K[DTFMW rank-increment heap]
    A --> B[Unchanged compression primitive]
    K --> B --> E[Independent quality evaluation]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Figure 1: distortion homogeneity](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35589v1#page=4)

> Fixed-v1 Figure1 compares BERT and LLaMA distortion curves; not local results. [Provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Equations

$I_j=N^{-1}\sum_i g_{ij}^2$, not the squared mean gradient. With$p_W=I_W/\sum I$, Fair uses$c_W=\alpha(1-p_W)$ and$\alpha=c/(1-1/L)$, matching the **mean compression ratio**. Total uses$\alpha=(c/S)\sum_Ws_W/(1-p_W)$, matching$\sum s_W/c_W=S/c$. The source defines no clipping for$c_W<1$; reject rather than silently change the formula.

DTFMW computes SVD of$W\operatorname{diag}(\sqrt F)$. A rank increment adds$\sigma_i^2$ value and$m+n$ parameters. Its heap starts at the rank floor and orders value/cost. Optimality of the **fractional relaxation** does not imply globally optimal unequal-cost integer choices; a counterexample is preserved locally. Unweighted spectra are not interchangeable.

### Paper results

Table3 reports LLaMA-3 at3bits: uniform perplexity around402 versus19.3 for the HAWQ-style bound allocator using measured quantization distortion, with10.8points higher seven-task accuracy. This is not all attributable to Fair. DTFMW collapses under some aggressive low-rank settings; floors and block granularity mitigate this. No universal win or online A/B is claimed.

## Local diagnostic

### Inputs and code mapping

`observed_fisher` consumes explicit per-example gradients; `difw_ratios` distinguishes Fair/Total; `weighted_spectrum` performs input-side weighted SVD; `dtfmw` implements AppendixA Algorithm1. No corpus, LLM backward pass, SVD-LLM/Wanda/GPTQ or adaptive block curves. Real tuning requires validation-only inputs, not test-set calibration.

### Checks and limits

[Frozen three-seed metrics](metrics/component-cpu-seeds42-44.json) come from source commit `3f4482ef714cfd713362e4269367603c731c70b3` and the [unified CPU run](../../research-audits/nov30-latest/raw-cpu.json). All mechanism checks pass for seeds 42/43/44; the teaching allocation spends 12 parameters and retains 19 units of supplied spectral FI. The 0.187439-second duration covers all nine CPU components and three seeds, **not this paper alone, LLM compression or inference speed**. Tests exhaust equal-cost integer choices, preserve an unequal-cost counterexample, check Fisher energy/budgets and reject invalid spectra, floors and nonfinite inputs. Seeds vary small gradient fixtures. No model perplexity, seven-task capability, GPU throughput or Evolve promotion. CPU only; CUDA/MPS reject.

### Same-topic comparison

[AWQ](../../reproductions/2306.00978-awq/README.md) protects within-layer quantization through activation-aware equivalent scaling. This paper distributes budget between layers. Different interfaces can be combined, but simply connecting Fair to AWQ does not reproduce the reported matrix. Local W4-output MSE and allocation arithmetic are not TinyChat speed or compressed-LLM capability.

### Full campaign and cost decision

**Not reproduced for high cost; review DONE.** Section4 spans LLaMA-2-7B/3-8B, three compressor families, multiple rates, five seeds and seven tasks. Fisher uses128calibration sequences of2048tokens. The authors report minutes for one48GB-GPU Fisher pass, but about4.5GPU-hours for50Bolaco rounds and1.5forFLRC, plus BERT/GLUE training/ablations. Seconds for allocation do not make the full matrix cheap. Only the bounded CPU kernels run on the singleA100/A30-or-Mac budget; no downloads, costly probes or retries.
