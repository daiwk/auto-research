# DCDN: product and ratio feature crosses

<!-- source-sha256: 2694dc4df26a441f7b879f071e8727c4d87882b40c2d0e2a8d74d5b4ecc3461d -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.27514v1) · [PDF v1](https://arxiv.org/pdf/2611.27514v1) |
| Company or author institution | Mikhail Trapeznikov, AI VK / Lomonosov Moscow State University. Institutions: AI VK, Lomonosov Moscow State University |
| Original publication date | **2026-11-20 12:06:35 UTC** (arXiv v1), fixed reviewed v1 2026-11-20 12:06:35 UTC |
| Author source code | [Public author source](https://github.com/rw404/DCDN/tree/fcc5926db2a7a4ca1683340e4d4bc930b7d29ccb); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `dcdn-cross`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/cross_division.py` · `tests/test_dec18_review_supplement.py` |

## Original paper

### Background and main change

Engineered ratio features widen industrial ranker inputs. DCDN adds a reciprocal branch anchored at the original inputs to DCNv2's explicit product cross.

~~~mermaid
flowchart LR
    A["Original and current features"] --> B["Two affine projections"]
    B["Two affine projections"] --> C["Product and masked reciprocal"]
    C["Product and masked reciprocal"] --> D["Residual addition"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2611.27514v1#page=3), PDF page 3, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
x_{l+1}=x_l+x_0\odot(W_lx_l+b_l)+m\odot\rho_\epsilon(x_0)\odot(\widetilde W_lx_l+\widetilde b_l),\quad \rho_\epsilon(x)=\mathrm{sgn}(x)/\max(|x|,\epsilon).
$$

Equation 3 retains the original anchor through residual recursion. In practice reciprocal terms are enabled only on eligible denominator coordinates, with epsilon .01 and sign(0)=0. Ideal Laurent bounds assume nonzero, unclipped inputs.

### Evaluation in the paper

Section 6.3 and Table 6 report a two-week production comparison: +3.25% likes, +16.26% shares, +0.33% view time, +0.38% fullscreen clicks, and -0.24% shown videos. Removing engineered ratios reduced input count by 40.1%.

## Local reproduction

### Input contract and code mapping

NumPy evaluates both branches of Eq. 3 from supplied weights. Controls cover signed, zero and near-zero denominators, masking and the residual. Ranker training, deployment and fused Triton speed are outside the run.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cross_division import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `positive_ratio` | 2.16093407 |

product, ratio, signed_clamp, denominator_mask, zero_weights_residual.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Four public ranking datasets and production VK multi-target ranker, full-feature/capacity sweeps, A100 training and controlled two-week private traffic test. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

DCN-V2 uses low-rank expert crosses to produce polynomial terms. DCDN adds controlled negative powers of the original anchor, permitting x_a/x_b directly. [Related paper](../../reproductions/2008.13535-dcn-v2/README-en.md).
