# SPANNER: a weights-only lineage pseudometric

<!-- source-sha256: 99a99ba6b6a8ace6b2f8a0e867cd7d49ef3cab7eeb5f6d3bcace2ea8cf215e38 -->

[简体中文](README.md)

> CPU L1 construction of all five invariants and layer-span projectors on supplied small matrices. No checkpoint or tokenizer import, model capability evaluation or real lineage finding. Full campaigns are not reproduced for cost; review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Spanner](https://arxiv.org/abs/2611.41556v1); [fixed v1](https://arxiv.org/html/2611.41556v1) |
| Author / institution | Matthew Ritch; v1 lists a name and email but no institutional affiliation; no employer inferred |
| Original publication | **2026-11-30 16:28:26 UTC**, v1; announced December 1 and collected December 2 |
| Author code | [matthew-ritch/spanner](https://github.com/matthew-ritch/spanner), MIT; model weights have separate licenses and were not downloaded |
| Local adapter / key | `adapter: null`; `spanner`; no Evolve integration |
| Local code | `src/auto_research/foundation_models/spanner.py`; `tests/test_dec02_spanner.py` |

## Original paper summary

### Motivation and changes

Similar outputs may reflect inherited weights or merely distillation. Direct weight comparison is sensitive to residual rotations, head/neuron permutations and layer counts. Spanner constructs five attention/MLP invariants, projects them onto fixed shared-token coordinates and compares layer spans. This is a pseudometric after removing selected symmetries: zero distance does not imply identical models, capabilities or legally established ancestry.

```mermaid
flowchart LR
 W[Small weights with folded linear maps] --> F[Q O Gin Gout M]
 T[Centered shared-token E and U] --> P[Traceless token-coordinate projections]
 F --> P
 P --> N[Per-invariant normalization and concatenation]
 N --> S[Attention and MLP layer-span projectors]
 S --> D[Direct-sum angular distance]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original SPANNER Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41556v1#page=7)

Image from the [original paper](https://arxiv.org/abs/2611.41556v1); copyright remains with its authors. All five panels and the complete caption on page 7 were directly rendered and visually checked. [Provenance and SHA256](assets/provenance.json). These are not local training curves.
<!-- paper-figure:end -->

### Core equations

Under row-vector residual convention, fold architecture-specific fixed linear normalization maps into adjacent weights, e.g. RMSNorm $\mathrm{diag}(\gamma)$ or LayerNorm $C\mathrm{diag}(\gamma)$, with $C=I-\mathbf1\mathbf1^T/d$. Center shared-token E and effective U separately; fold final norm scale into U. Normalize each head's QK separately:

$$
Q=\sum_h\frac{W_Q^{(h)}W_K^{(h)T}}{\|W_Q^{(h)}W_K^{(h)T}\|_F},\quad O=\sum_hW_V^{(h)}W_O^{(h)},\quad
G_{in}=\sum_j(\hat u_j\hat u_j^T+\hat g_j\hat g_j^T),\quad G_{out}=\sum_j\hat o_j\hat o_j^T,\quad M=\sum_ju_jo_j^T.
$$

Omit the gate term for ungated MLPs; MoE experts can be pooled, excluding the router. Make every F traceless. Project Q/Gin as $EFE^T$, O/M as $EFU^T$, and Gout as $UFU^T$. Independently L2-normalize each flattened projection, concatenating two attention or three MLP terms. The paper uses TensorSketch at large vocabulary sizes; local exact dense expansion is not an implementation of sketch approximation or large-model efficiency.

$$
P=\Phi(\Phi^T\Phi)^+\Phi^T,\qquad
D=\arccos\frac{\langle P_A^{att},P_B^{att}\rangle_F+\langle P_A^{mlp},P_B^{mlp}\rangle_F}{\sqrt{(r_A^{att}+r_A^{mlp})(r_B^{att}+r_B^{mlp})}}.
$$

Columns of Phi are layer fingerprints. Discard Gram eigenvalues below $10^{-10}$ times the maximum. The same shared-token set and ordering must be fixed across comparisons; arbitrary pair-specific coordinates do not establish a triangle inequality. Undefined zero directions, zero normalized projections and zero total rank are rejected, not assigned zero distance.

### Published evidence

The author reports Pythia cumulative-learning-rate fit $R^2=.98$ for $D^2$, AWM AUROC .991 and LLM Biometrics .889. These are specific lineage benchmarks, not local capability or universally sufficient ancestry evidence. No production A/B is reported.

## Local implementation

### Data contract and mapping

`fold_linear` applies caller-supplied architecture maps, not an arbitrary checkpoint parser. `shared_token_coordinates`, `attention_fingerprint`, `mlp_fingerprint` and `distance` implement centering, all five invariants and direct-sum span comparison. The caller must correctly expand GQA K/V and align common tokens. No checkpoint loading, real lineage labels, TensorSketch, sparse optimization or legal attribution is supplied.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.spanner import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_spanner.py -q
```

### Checks and limits

Tests cover head/neuron permutation, orthogonal residual coordinates, duplicated layers, symmetry/triangle relations, linear folding, misaligned token rows and zero rank, plus an end-to-end fingerprint comparison with residual widths3 and5. They do not isolate the two-term denominator as a negative control; formula support is not that executed coverage. The three new cores pass 49 targeted tests; formal three-seed mechanism records are generated by the frozen batch runner. Random-matrix distances do not establish model theft, natural-model ancestry or capability. CPU only; CUDA/MPS rejected; no Evolve.

### Same-topic comparison

[SeeSE3](../2607.14228-seese3/README-en.md) freezes visual encoders and tests neighborhoods or linear motion readout. SPANNER executes no input encoder and compares weight-invariant spans. A lineage pseudometric is not visual-motion decodability or a shared capability score. SPANNER symmetry arguments cannot resolve SeeSE3's paper/code coordinate conflict.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Fixed-v1 Table 18 gives about 58 seconds and 48 MB per 8B fingerprint, 3.9 ms per pair and 16.7 L40S hours for 1,000 8B models, explicitly excluding weight downloads. The roughly USD30 figure is the author's historical platform estimate, not a current quote or local budget. No model corpus download, probe or automatic queue on one A100/A30 or a Mac. The small exact-matrix component is independently affordable.

### Source review

Read v1 §2 invariants/shared coordinates/Gram formulas, §3.2 training clock, benchmark and cost tables, author README and first page; not a rerun of every model audit. Batch receipts fix full-text and figure hashes. No exhaustive review watermark advances.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind unified frozen source `10f3c04cd829b4a66bb3ad41b814a99a21822757` and raw execution. L1 diagnostics only, not model capability, GPU evaluation or Evolve promotion; batch duration is not an individual component timing.
