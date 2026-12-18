# Meta DeFormer: multi-stem latent representations and presence-aware losses

<!-- source-sha256: 4fbbdcc1fdfe0d296089d490e3f50bcb9b71d991d79c2e77b9d9b35a49bd0f28 -->

[简体中文](README.md)

> CPU L1: present-stem remix, absent-slot mel leakage, and additive aggregation using supplied decoders. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.27220v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.27220v1) · [HTML full text](https://arxiv.org/html/2612.27220v1) |
| Company / institution | First author Or Tal, FAIR at Meta / The Hebrew University of Jerusalem. Institutions: Meta; The Hebrew University of Jerusalem |
| First public date | **2026-12-16 18:59:00 UTC**, arXiv v1; bulletin 2026-12-17 |
| Author source code | [Public author repository](https://github.com/facebookresearch/DeFormer/tree/5adac7a7b51dab825457565a207fcfaae3d838cd). Public repository created 2026-12-15T16:28:11Z; source paths and README verified at the pinned commit. |
| Local adapter / key | `adapter: null`, `deformer`, CPU L1 |
| Local reproduction code | `src/auto_research/multimodal_models/deformer_losses.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Music separation extends beyond bass, drums, vocals and other. DeFormer expands to twelve stem classes, forms per-stem latent representations at the bottleneck and allows interaction during decoding with Fusion and De-Mix. Only some target stems occur in each mixture, so rare instruments are susceptible to silence prediction and residual leakage.

~~~mermaid
flowchart LR
    A["Mixture STFT"] --> B["Shared encoder and stem latents"]
    B["Shared encoder and stem latents"] --> C["De-Mix and Fusion"]
    C["De-Mix and Fusion"] --> D["Present remix and absent-slot losses"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.27220v1#page=5), PDF page 5, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\hat\omega=\sum_{i\in\mathcal P}\hat\omega_i,\quad
\mathcal L_{abs}=\frac{\alpha_{abs}}{|\mathcal A|}\sum_{j\in\mathcal A}
\frac{\|P_{1024}(\hat\omega_j)\|_1}{\|P_{1024}(\omega)\|_1},
$$

$$
\hat\omega_\Sigma=\frac1{|\mathcal P|}\sum_{i\in\mathcal P}\operatorname{Dec}_i\left(\sum_{j\in\mathcal P}z_j\right).
$$

Section 4.3.2, Eqs. (6)–(8) remix present stems P, average absent-slot mel power (1024-window, 64 bands) relative to mixture power, and pass the same sum of present latents through each present decoder before averaging. The paper's full loss also contains three reconstruction terms, relative gradient balancing and adversarial refinement.

### Evaluation in the paper

Section 5, Table 1 reports aggregate internal cSDR over twelve stems of 6.59 dB for DeFormer, 6.98 dB after adversarial fine-tuning and 5.53 dB for BS-RoFormer. On eleven scorable MoisesDB stems the corresponding values are 4.40, 4.61 and 3.82 dB. The internal split is artist-disjoint; MoisesDB is excluded from selection. These are author separation results, with no production A/B reported.

## Local reproduction

### Input contract and code mapping

`remix_waveforms` sums supplied estimates using a Boolean mask. `absent_mel_leakage` receives precomputed nonnegative mel-power arrays and mixture power, yielding zero with no absent slots and requiring nonzero mixture energy otherwise. `latent_additive_waveform` gives each present decoder the same latent sum and averages its output. FFT/mel construction, trained decoders, the separation backbone and the full balanced loss are outside this component.

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.deformer_losses import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

Two present slots and one large absent slot check remix exclusion. Absent power at one quarter of mixture power with weight two gives leakage loss 0.5. Two supplied linear decoder maps check the present-latent sum and average order on constructed arrays. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Appendix E reports 156M parameters, 150,000 updates, batch 256 and four-second segments, around 11,000 H100 GPU-hours from training logs, plus 50,000 refinement steps. The official repo provides model and evaluation configurations, and full training uses internal data. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

GSLM2 aligns changes across discrete speech-unit streams and scores stream transitions. DeFormer's streams are continuous source latents with presence-aware remix and leakage control at decoding. A temporal scoring mask and a stem-presence mask operate on different axes. [Related paper](../2611.01143-gslm2/README-en.md).
