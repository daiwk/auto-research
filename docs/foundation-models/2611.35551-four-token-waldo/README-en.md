# Four Tokens to Find Waldo: deterministic three-turn visual search

<!-- source-sha256: 4a9cc579d14be8a41da04f1659b615740cd9ec4408049695136872447d7baa9e -->



[简体中文](README.md)

> **Review DONE / not reproduced for high cost.** Method and cost review only; no local prefix training, crop agent, metrics or executable method.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs](https://arxiv.org/abs/2611.35551v1) |
| Institutions | Fixed-v1 title page: Feng Wang, Google/JHU; Yaojie Liu, Zeeshan Hayder, Vu Minh Hieu Phan and Wen-Sheng Chu, Google; Alan Yuille, JHU. Not inferred from names |
| Original publication | 2026-11-26 04:58:51 UTC, v1; newly captured November30, not first published then |
| Author code | No verifiable method repository found in fixed v1/arXiv as of2026-11-30; the [project page](https://4twaldo.github.io/) was not retrievable this round, so no categorical unreleased claim |
| Local key | `four-token-waldo`, literature identity only; no Adapter or executable operator |
| Local reproduction code directory | None; review-only, no substitute implementation |

## Original paper

### Motivation and mechanism

Downsampling high-resolution images into bounded visual tokens hides small targets. Rather than open-ended sequential exploration, Propose emits all candidate crops/zooms in one turn; Inspect examines patches in parallel; Aggregate combines their findings. Four continuous trainable prefix tokens steer a frozen VLM through supervised fine-tuning. **Four tokens count trainable parameters, not the total computation.**

```mermaid
flowchart LR
    S[4 trainable continuous prefixes] --> P[Frozen VLM Propose]
    I[Original image and question] --> P
    P --> C[Python crop and zoom]
    C --> B[Parallel crop inspection]
    P --> K[Shared Turn1 KV]
    K --> B
    B --> A[Aggregate all branch evidence]
    A --> Y[Final answer]
    T[Three-turn trajectory SFT] --> S
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Figure 3: deterministic visual search](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35551v1#page=4)

> Fixed-v1 Figure3, page4, showing prefixes, parallel crop branches and KV reuse; not local execution. [Provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Equations

Turn1 samples$(r,\mathcal C)\sim\pi_\Theta(\cdot\mid S,V_0,q)$. Turn2 independently produces each crop finding$a^{(p)}$, not a sequential crop-to-crop chain. Turn3 conditions on global context, rationale and all findings. SFT updates only$S\in\mathbb R^{4\times D}$ through trajectory-token negative log likelihood, freezing the encoder, projector and LLM. Frozen backbone weights still require forward/backward computation to learn prefixes.

### Paper results

Five fine-grained evaluations include WaldoBench, V*, HR-Bench, UNICBench and VDiff-Bench-Gen. The paper reports15.3points over Claude Opus4.8 on WaldoBench. Transferring crops to Gemini is a separate configuration, not the same single-model prefix result. No online A/B or local reproduction of these outcomes.

## Local disposition

### Data and implementation boundary

No local model, training or inference module. Retain only the fixed paper, original figure and bilingual method/learning documentation. No gold boxes/plans, random prefixes or fixed-crop fixtures stand in for search capability. No CUDA path, GPU receipt or Evolve mapping.

### Same-topic comparison

[ViMoD](../../multimodal-models/2610.12060-vimod/README.md) uses causal text states to change the active Fine-KV working set during generation, retaining original Fine KV. This paper commits all crops in the first generation and inspects them in parallel under a fixed three-turn topology. Evidence recovery differs from prefix learning plus high-resolution re-encoding. A crop utility or generic DAG executor cannot replace the defining learning/search algorithm.

### Full campaign and cost decision

**Not reproduced for high cost; review DONE.** AppendixA TableS1 uses Gemma-4-4B/26B and Qwen2.5-VL-7B,8×A100FSDP, batch64(8/GPU),3epochs. TableS2 expands140human trajectory seeds into1400three-turn examples with9.2crops on average, plus synthesis, human review, five benchmarks and commercial baselines. A singleA100/A30 or Mac is not this configuration. The20.5–28.7KB prefix weights do not imply cheap training. This is configuration-based assessment, not measured local time. No model/data downloads, costly probes or retries.
