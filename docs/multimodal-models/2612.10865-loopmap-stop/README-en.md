# LoopMap: adaptive stopping from camera and image latents

<!-- source-sha256: 31839402ea7825ad8ad40943503b09ca0e64ad6e4e77787519abaf1a6a42acdb -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.10865v1) · [PDF v1](https://arxiv.org/pdf/2612.10865v1) |
| Company or author institution | Linfei Pan, Meta Reality Labs. Institutions: Meta Reality Labs, Carnegie Mellon University |
| Original publication date | **2026-12-07 11:26:33 UTC** (arXiv v1), fixed reviewed v1 2026-12-07 11:26:33 UTC |
| Author source code | [Public author source](https://github.com/facebookresearch/loopmap/tree/6db89eaa097da4bb112fb213dc67e4c71d6359be); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `loopmap-stop`, CPU L1 |
| Local reproduction code | `src/auto_research/multimodal_models/loopmap_stopping.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Recurrent SfM may require more iterations on difficult scenes. LoopMap stops based on consecutive latent changes without decoding the geometry every iteration.

~~~mermaid
flowchart LR
    A["Recurrent latents"] --> B["Camera and image RMS"]
    B["Camera and image RMS"] --> C["Threshold/cap"]
    C["Threshold/cap"] --> D["Select endpoint"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.10865v1#page=1), PDF page 1, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\epsilon(u,v)=\sqrt{\|u-v\|_2^2/d},\quad\delta_k=\operatorname{mean}_{camera}\epsilon+\operatorname{mean}_{image}\epsilon,\quad stop\iff k=K_{max}\lor(k\ge2\land\delta_k<\gamma).
$$

Section 3.5 excludes register tokens, averages per-token RMS in each set separately and sums the means. Appendix C chooses γ=.2 and Kmax=32 using calibrated replay.

### Evaluation in the paper

Appendix C reports AUC@5 72.9 and 10.3 mean iterations at γ=.2; fixed 12 iterations yield 72.6. Calibration scenes overlap the benchmark scene pool.

## Local reproduction

### Input contract and code mapping

The CPU component consumes supplied camera/image token arrays and verifies the sum of means, strict threshold and cap. It does not generate latent states or measure SfM accuracy.

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.loopmap_stopping import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `latent_change` | 0.15 |

sum_of_means, first_eligible_two, strict_threshold, cap.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Pretrained VGGT-family backbone, recurrent post-training on large image sets; threshold calibration logs all 32 iterations on 8,400 image sets from an earlier 128-view checkpoint. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

SCALE4D targets spacetime trajectories and metric-scale readout; LoopMap adapts the iteration count of a latent multi-view solver. [Related paper](../../foundation-models/2611.35119-scale4d/README-en.md).
