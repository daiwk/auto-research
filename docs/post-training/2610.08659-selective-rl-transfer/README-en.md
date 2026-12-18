# Selective RL transfer: isolate and select spectral updates

<!-- source-sha256: b1a6325776997adb51b7e97d83ea9d7632533f746ea9990b76cc9f3168d09e49 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2610.08659v1) · [PDF v2](https://arxiv.org/pdf/2610.08659v2) |
| Company or author institution | Suxin Ji, Independent Researcher. Institutions: Independent Researcher, University of Electronic Science and Technology of China, Chongqing University |
| Original publication date | **2026-10-06 16:43:55 UTC** (arXiv v1), fixed reviewed v2 2026-12-03 10:01:44 UTC |
| Author source code | The fixed manuscript declares [anonymous source](https://anonymous.4open.science/r/selective-rl); access returned HTTP 401, so public availability remains unverified. |
| Local adapter / key | `adapter: null`, `selective-rl-transfer`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/selective_rl_transfer.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Interpolating final donor weights mixes initialization displacement with the RL update. The method separates stages and norm-matches a selected spectral direction.

~~~mermaid
flowchart LR
    A["Align B/R/V"] --> B["Isolate Δ=R−B"]
    B["Isolate Δ=R−B"] --> C["Rank-k SVD and norm"]
    C["Rank-k SVD and norm"] --> D["Separate αβ composition"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2610.08659v2#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\Gamma=B-V,\ \Delta=R-B,\quad\hat\Delta_k=\frac{\|\Delta\|_F}{\|P_k\Delta\|_F}P_k\Delta,\quad W=V+\alpha\Gamma+\beta\hat\Delta_k.
$$

Section 3.2 truncates each matrix independently and restores its original Frobenius norm. Section 3.3 compares reconstructed-donor interpolation with direct transfer at α=0.

### Evaluation in the paper

Section 4 tests rank-one, full and alternative spectral directions on three roughly 8B VLMs, selecting coefficients on H1 and freezing them for H2/H3.

## Local reproduction

### Input contract and code mapping

The CPU component computes small-matrix SVD, energy fractions and two-coefficient composition, checking rank, norm and initialization displacement. No donor checkpoints or coefficient search.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.selective_rl_transfer import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `retained_energy` | 0.941176471 |
| `selected_norm` | 4.12310563 |

norm_matched, rank_one, energy, composition_isolates_init.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Three 8B-class VLM backbones and aligned donor checkpoints, matrix SVD, full held-out generation and separate coefficient search (3.0 GPU-hours for Full and Selective) across variants. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Trait Selection Decomposition analyzes behavioral change through training gradients; this method separates staged weight displacement and spectral directions at the endpoints. [Related paper](../2612.04323-trait-selection-decomposition/README-en.md).
