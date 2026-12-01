# SeeSE3: probing locally linear camera motion in frozen features

<!-- source-sha256: b4478093558202e162957a2abe9f26bb55a469e484ae5fad03337af45718105a -->

[简体中文](README.md)

> CPU L1 probes, including actual Siamese adapter training. No visual encoder or evidence of emergent natural-image geometry.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [SeeSE3: Emergence of 3D Space in Vision Features](https://arxiv.org/abs/2607.14228v1), [fixed full text](https://arxiv.org/html/2607.14228v1) |
| Institutions | Caroline Chen and all seven authors: Google DeepMind, verified on v1 first page |
| Original release | 2026-07-15 18:00:31 UTC; the new official repository on November30 is a source release, not a new paper |
| Author code | [google-deepmind/seese3](https://github.com/google-deepmind/seese3), initial commit `27978a6f0c92296dbeb0e938ad91dec4fd3cab1e`, 2026-11-30 11:04:39 UTC |
| Local key | `seese3`; no registered Adapter or Evolve integration |
| Local code directory | [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models), `seese3.py` |

## Original paper

### Motivation and mechanism

The paper separates neighborhood alignment from linear accessibility of motion. M1 compares feature/pose neighborhoods; M2 estimates intrinsic dimension; M3 reads raw feature differences linearly; M4 uses a shared nonlinear projection followed by a bias-free linear readout. A nonlinear pair regressor would not test the same latent arithmetic.

~~~mermaid
flowchart LR
 I[Static-scene images] --> F[Frozen encoder]
 F --> Z[Frame features]
 Z --> K[M1 neighborhoods]
 P[Camera-to-world poses] --> K
 Z --> A[Shared phi]
 A --> D[Projected difference]
 D --> W[Bias-free W]
 P --> L[Body-frame SE3 log]
 L --> T[Training MSE]
 W --> T
 W --> N[Pseudoinverse navigation]
~~~

<!-- paper-figure:start -->
### Key figure from the paper

[![Fixed-v1 Figure 1: feature and camera-motion geometry](assets/paper-figure-01.png)](https://arxiv.org/html/2607.14228v1/figures/teaser_v2.png)

Unmodified fixed-HTML asset: the PDF figure stream failed to render. [Provenance](assets/provenance.json). Copyright the original authors.
Image from the [original paper](https://arxiv.org/abs/2607.14228v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core mechanism

The target is ξ=log(Pa^-1 Pb)∨ in the body frame. Prediction is W[φ(zb)−φ(za)], and inverse navigation is gnext=g+W†ΔP. Translation twist is V(ω)^-1t, not raw translation; local Lie-algebra arithmetic is not global SE(3) isomorphism. A rank-deficient pseudoinverse recovers a projection, not arbitrary requested motion.

**Paper/code coordinate conflict:** fixed-v1 Eq1 specifies Pa^-1Pb and the full SE3 logarithm. The official initial commit's geometry.py instead computes Pb^-1Pa and concatenates raw translation with the SO3 logarithm. The local kernel explicitly follows paper Eq1, not numerical upstream parity. Tests preserve opposite-direction and translation-coupling counterexamples; author tables are not matched local-protocol results.

M1 z-scores features and 9D world poses (translation plus first two rotation columns) within one ordered scene/window. Feature cosine and pose Euclidean kNN exclude ±10 sampled positions. M4 uses Linear(d,64), LayerNorm, GELU, Linear(64,20), then bias-free20→6. AdamW uses lr1e−3, wd1e−2, ten epochs, batch512 and norm clipping1. Target normalization fits training pairs only.

### Published evidence

Fixed-v1 Table3 reports DINOv2 inverse-Poincaré Hit@0.5 of0.741 against Identity0.523. Lower regression MSE need not improve physical-neighborhood retrieval. Scene quality matters; no online A/B. Later repository notes include different multi-seed/scaling results, not interchangeable v1 measurements.

## Local implementation

### Inputs and mapping

`relative_twists`, `mutual_neighborhood`, `PoincareAdapter/train_adapter`, and `inverse_poincare_step` implement the named kernels. Train/validation/test frames are disjoint; epoch selection uses validation, not the paper's test-selected sweeps. M2, encoder/layer sweeps, image acquisition and visual embedding extraction are absent. Synthetic features are not DINO/V-JEPA/DUSt3R outputs.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.seese3 import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Evidence and boundaries

Tests cover near-zero/π rotations, coupled translation, world-frame invariance, Siamese antisymmetry, invalid poses/leaking splits, actual gradients, and deficient-rank pseudoinverse behavior. These supplied-feature diagnostics do not establish visual capability. CPU only; CUDA/MPS rejected; no Evolve promotion.

### Related mechanism

[CascadeJEPA](../2611.22686-cascadejepa/README.md) changes spatially coupled pretraining objectives; SeeSE3 freezes an encoder and probes decodability. A better probe does not mean a better backbone, and their losses/R² cannot serve as matched capability rankings.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Author REPRODUCE.md estimates250–300 A100-equivalent GPU-hours for five datasets, about15h for M1,40h for full-layer M4 stride,12.5h for cross-room scaling. ScanNet requires access and several datasets have noncommercial terms. These are author estimates, not local timings. No encoder/data download, trial run or automatic retry on the single A100/A30-or-Mac budget.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
