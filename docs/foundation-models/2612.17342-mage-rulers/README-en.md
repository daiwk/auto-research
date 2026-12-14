# MAGE metric scale from accidental rulers

<!-- source-sha256: 490dd634c8c25cfca414ea43397f6718837a1d6e0fa7a66e6a06c11e7c0e5140 -->

[简体中文](README.md)

> The CPU L1 component evaluates likelihoods and a fixed scale grid from supplied size evidence. Full depth-data production, training and evaluation exceed the local budget. Cost review is closed.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Fixed v1](https://arxiv.org/abs/2612.17342v1) · [Full text](https://arxiv.org/html/2612.17342v1) |
| Company / institution | First author Guangzhao He lists Google DeepMind and Cornell University |
| First public date | **2026-12-10 18:59:54 UTC**, arXiv v1, announced in cs.CV on December 11 |
| Author source code | No public implementation found as of 2026-12-14. The Code button on the [author project page](https://guangzhaohe.com/mage/) is a placeholder |
| Local adapter / key | `adapter: null`, `mage-rulers`, CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/mage_rulers.py` · `tests/test_dec14_mage_rulers.py` |

## Original paper

### Background and main change

Relative 3D reconstruction recovers geometric relationships, while projection alone leaves physical scale ambiguous. The paper measures objects with known sizes, known size distributions or comparable examples, then combines those measurements as evidence for one scene scale. The first pipeline generates scale labels from images or videos. The second trains a monocular estimator on those labels.

~~~mermaid
flowchart LR
    A[Find measurable objects] --> B[Measure relative lengths and retrieve metric sizes]
    B --> C[Remove inconsistent observations]
    C --> D[Sum log likelihoods of retained dimensions]
    D --> E[Estimate a shared scale]
    E --> F[Label depth for scale-branch training]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v1 Figure 2, metric size priors and shared scale](assets/paper-figure-01.png)](https://arxiv.org/html/2612.17342v1#S2.F2)

Figure 2 is from the [original paper](https://arxiv.org/html/2612.17342v1#S2.F2). Copyright belongs to the authors. The article provides the caption. [Fixed HTML and original PNG fingerprints](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

For a retained dimension, $y_i$ is the relative length and $q_i$ is the density of metric size in log space. Set $\theta=\log s$. Equations (1)–(5) and Appendix A.1.4 give the log likelihood under a uniform log-scale prior:

$$
\ell(\theta)=\sum_i \log \widetilde q_i(\theta+\log y_i).
$$

Known sizes use Student t distributions with four degrees of freedom, with equal mixing weights for multiple possible sizes. A known statistical distribution uses a Gaussian in log space. With $M$ size examples, the sample prior uses the log-sample mean, $M-1$ degrees of freedom and the sample variance multiplied by $1+1/M$ for its squared scale. The appendix widens these distributions by combining intrinsic scale, measurement noise of 0.08 and endpoint noise $\sqrt{2}/l_i$ in quadrature. Retained dimensions act as conditionally independent observations given the scale.

### Evaluation in the paper

Fixed v1 Table 2 includes 291 accepted images out of 4,108 (7.1%). On that same subset the reported AbsRel is 6.60% for the method and 11.13% for MoGe-2. Across all examples with fallback, the comparison is 13.93% to 14.36%. Appendix B.5 shows a failure where all rulers underestimate a dimension together. Agreement can coexist with systematic error. The reported comparisons are offline and qualitative.

## Local reproduction

### Input contract and code mapping

`Ruler` represents a retained dimension after filtering and merging repeat observations of that dimension. Its inputs are the relative length, pixel span and size prior. `scale_log_likelihood` widens each log density and computes the equal-weight mixtures and the sum in log space. `grid_scale` selects the highest value on the paper's fixed 6,001-point log grid between $10^{-3}$ and $10^3$. Detection, prior retrieval, RANSAC and continuous optimization are outside this interface.

~~~bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.mage_rulers import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### Results, controls and cost

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) use synthetic observations to check a common peak, flatter likelihoods for short pixel segments and sample-prior degrees of freedom. The full system derives 100,000 labeled frames from about 2.3 million clips. Appendix A.3 reports eight B40 GPUs and 1,700 optimizer steps. Appendix A.4 averages 74 Gemini calls per monocular evaluation image. Full data generation, training and benchmark evaluation exceed one A100 or A30 or a local Mac. Cost review is closed and these experiments are not reproduced.

### Comparison in this topic

[SCALE4D](../2611.35119-scale4d/README-en.md) encodes metric camera translations in shared multi-view features and self-trains a student without camera input. MAGE estimates one global multiplier after recovering relative 3D geometry, using object-size priors. The evidence enters through cameras and training targets in SCALE4D, and through retained ruler size distributions in this MAGE component.
