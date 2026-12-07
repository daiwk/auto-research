# Ark: token-level routing between attention kernels

<!-- source-sha256: 86f170c1f9a4ddf856cc7a327a20ac360a63b515c6a2a0c07925c105726990f6 -->
[简体中文](README.md)

> This CPU L1 component verifies the shared normalization of a KV cache and a recurrent state under supplied hard routes. Full pretraining and GPU throughput experiments are too costly for this pass. Cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Not Every Token Deserves Softmax, fixed v1](https://arxiv.org/abs/2612.06276v1) · [Full text](https://arxiv.org/html/2612.06276v1) |
| Institutions | First author Aviv Bick lists Carnegie Mellon University and NVIDIA. Part of the work was done during an NVIDIA internship. The fixed v1 byline also lists EPFL, MBZUAI and Cartesia |
| Original publication | **2026-12-03 18:52:12 UTC**, first arXiv submission. The cs.LG announcement was December 4 |
| Author code | Released source not found. The paper links [goombalab/ark](https://github.com/goombalab/ark), which was empty when checked on 2026-12-07 |
| Local adapter / key | `adapter: null`, method key `ark-attention`, catalog identity `foundation-models:ark-attention` |
| Local code | `src/auto_research/foundation_models/ark_attention.py` · `tests/test_ark_attention.py` |

## Original paper

### Motivation and changes

Ark makes one hard routing decision when each token is written, for each layer and KV group. The retained branch caches individual key–value pairs for exponential scoring. The compressed branch folds keys and values into fixed-size recurrent statistics. Future queries read both memories. The router minimizes KL from a full decayed softmax teacher over sampled queries. A one-sided compression penalty avoids retaining everything. The language-model loss on the hard-routed path and the router's auxiliary losses update their respective parameters separately.

```mermaid
flowchart LR
 A[Current token representation] --> R[Hard route per layer and KV group]
 R --> K[Exponential KV cache]
 R --> S[Recurrent linear state]
 Q[Current query] --> K
 Q --> S
 K --> O[Merge numerators and masses]
 S --> O
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v1 Figure 2: routed readout](assets/paper-figure-06.png)](https://arxiv.org/pdf/2612.06276v1#page=6)

Original fixed-v1 page 6 with the complete figure caption. Figure 2 omits decay and shared normalization, which appear in the equations below. [Provenance](assets/provenance.json). Copyright remains with the authors.
<!-- paper-figure:end -->

### Core equations

Given the retained set $R_t$, both branches apply the same decay $f_{j:t}=\prod_{u=j+1}^{t}f_u$. Equation (5) combines the linear sufficient statistics and the retained keys:

$$
o_t=\frac{S_t^\top\phi(q_t)+\sum_{j\in R_t}w_{tj}v_j}{\phi(q_t)^\top z_t+\sum_{j\in R_t}w_{tj}},
\qquad w_{tj}=\exp(q_t^\top k_j)f_{j:t}.
$$

In Eq. (6), each step decays the state first and adds the current entry only if routed to the linear kernel:

$$
S_t=f_t S_{t-1}+(1-r_t)\phi(k_t)v_t^\top,
\qquad z_t=f_tz_{t-1}+(1-r_t)\phi(k_t).
$$

The branches can each compute a mean before mixing, provided the final mixture is weighted by their unnormalized masses. Equal mixing after separate normalization changes Eq. (5).

### Published evidence

In the roughly 2B-parameter, 200B-training-token comparison in Table 5, Ark stores 25.3M state and cache elements, GLA 1:4 stores 45.7M and the RoPE Transformer stores 234.9M. At a 64K prompt, batch size 8 and 256 generated tokens on one H100, Figure 7 reports decode throughput of 3.8 times FlashAttention-4 full attention and 1.8 times GLA 1:4. No production A/B test is reported.

## Local reproduction

`routed_attention` takes projected exponential Q/K, positive linear features, values, Boolean routes and stepwise decay for one head and KV group. The caller absorbs $1/\sqrt{d_k}$ into both exponential Q and linear $\phi(q)$, leaving both keys unscaled. The CPU reference keeps a log mass and a conditional value mean per linear feature, avoiding extreme feature products before the final branch-mass merge. Tests compare mixed, all-exponential and all-linear routes with an explicit causal matrix and cover very small and large linear features and large cumulative decay. Exponential logits outside float64 are rejected.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.ark_attention import diagnostic; print(diagnostic(42, device="cpu"))'
```

The [three-seed diagnostic](metrics/component-cpu-seeds42-44.json) uses small random arrays and mechanism controls. The caller supplies routes and branch projections. Local runs provide no learned router, pretraining, Triton kernels, model quality or throughput. The published matrix covers multiple 400M–2B models, up to 200B training tokens and H100 benchmarks. That exceeds the single A100/A30 or Mac budget. This component has no CUDA validation path or Evolve mapping.

### Related approaches and limits

Integral DeltaNet integrates past fast states and uses gated readout to preserve two timescales. Ark chooses how to store entries at write time, retaining individual keys and values in its exponential branch and statistics in the linear branch. The additional memory in each system serves a different purpose.
