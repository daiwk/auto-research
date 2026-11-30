<!-- source-sha256: 17a2248c3669cdb2f034df5f67ef01bfbd200f5dad63bf515b8907071a59bb8b -->
# Universal scaling law

[简体中文](README.md)

> CPU L1 curve mathematics only, `diagnostic_only=true`. Synthetic checks do not establish real-model forecasting, training efficiency, or a full reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Fixed arXiv v1](https://arxiv.org/abs/2611.35517v1) / [PDF](https://arxiv.org/pdf/2611.35517v1) |
| Organization | FAIR, Meta Superintelligence Labs; first author Zhiqi Bu; the title page assigns every author to this affiliation |
| First publication | 2026-11-26 04:15:45 UTC (v1); locally reviewed 2026-11-30 |
| Author code | No independently verified method repository found. AllenAI DataDecide is an external data source, not this method's code. Not found does not establish unreleased. |
| Local key / Adapter | `universal-scaling` / `adapter: null`; no executable reproduction adapter registered |
| Local code directory | `src/auto_research/foundation_models/`; module `src/auto_research/foundation_models/universal_scaling.py` |
| Source fingerprint | Fixed-v1 PDF SHA256 `6a4dbf0e46a4a7511b9cd254a8e826ded68f83f7bb82dd13fba991ac7eee278c` |

## Original paper

### Motivation and changes

Endpoint scaling laws provide absolute magnitude; scaling collapse provides relative trajectory shape. This work combines them with burn-in time and observable offsets, using all checkpoints from smaller runs to forecast a larger run. Losses, parameter norms and appropriately transformed evaluation metrics may have different shared trajectories, not one universal curve for every observable.

```mermaid
flowchart LR
 A["Small-scale training curves"] --> B["Fit offsets on training runs"]
 B --> C["Shared trajectory and endpoint power law"]
 C --> D["Freeze candidate using validation"]
 D --> E["Predict isolated scale; score last"]
```

<!-- paper-figure:start -->
### Original figure

[![Original Figure 2: schedule-dependent trajectories](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35517v1#page=5)

> Original Figure 2, including all four panels, axes and complete caption. 图片来自[原论文](https://arxiv.org/pdf/2611.35517v1)，版权归原作者所有. These are paper curves, not local measurements. [Provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

For a fixed-TPP scale family, $C_i=6BN_iT_i$:

$$
t_i(x)=T_0+x(T_i-T_0),\qquad F_i(x)=\frac{L_i(t_i(x))-L_0}{L_i(T_i)-L_0},\qquad
\bar\Phi(x)=|I|^{-1}\sum_iF_i(x).
$$

Eq.2.4 minimizes the integrated cross-run variance on fitting runs; the pairwise objective is $|I|^2$ times this objective. Eq.3.1 predicts

$$
\widehat L_i(t_i(x))=(1-\bar\Phi(x))L_0+\bar\Phi(x)(L_*+\alpha C_i^\beta).
$$

Appendix C.2 projects $q_i=\int\bar\Phi[L_i-(1-\bar\Phi)L_0]dx/\int\bar\Phi^2dx$. For fixed $\beta$, ordinary least squares gives $L_*,\alpha$, leaving a one-dimensional search. The implementation uses $C/C_{ref}$ for conditioning: its amplitude is not directly comparable with raw-FLOPs $\alpha$. Scaling both peak learning rate and weight decay as $T^{-1/2}$ preserves $\eta\lambda T$.

### Reported results

Figure 4 fits 1.18B-4.16B models and forecasts 7B, reporting less than 0.5% relative validation-loss deviation along the trajectory; its footnote reports 0.16% average deviation. These are paper results, not local replication. The paper also studies Transfusion multimodal training, metrics and norms. No production online A/B is reported.

## Local component

### Data protocol and code mapping

`CurveRun` receives external compute, increasing steps and observations. `normalize_curves` and `fit_curves` implement offsets and Appendix C. `select_forecast` accepts validation curves only; a frozen `Forecast.predict` accepts compute, horizon and steps, never target loss or target endpoint. Interpolation remains inside observed support. Invalid grids, repeated scales, nonfinite values and unidentifiable fits reject.

The teaching control fits three small scales, selects between offset configurations using one validation scale, and scores one isolated scale last. The generator owns the coefficients; fitting sees only small-scale observations. Test observations enter neither fitting nor selection. Seeds only permute fitting-run order.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.universal_scaling import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Checks and limits

Independent weighted-regression references, pairwise-objective identity, zero-offset control, validation selection, isolated-scale arithmetic and CPU-only rejection are implemented. [Formal three-seed metrics](metrics/component-cpu-seeds42-44.json) and the [raw batch record](../../research-audits/nov30-latest/raw-cpu.json) identify executed commit `3f4482ef714cfd713362e4269367603c731c70b3`. All checks pass for seeds42/43/44; manufactured held-out-scale MSE is approximately $3.56\times10^{-10}$ for each. Identical values reflect run-order permutations, not three independently trained models. **0.18743933364748955 seconds is the total for all nine CPU components, three seeds each**, not this paper's runtime and not model training.

Manufactured curves establish arithmetic, not empirical universality. A shared scale family, bounded offset search, fixed TPP/optimizer/schedule are additional assumptions. Appendix B.3 explicitly treats shared $R\approx R_N$ as a scale-family assumption, not a consequence of convexity. Eq.2.5 schedule parameterization, real LLM/MMLM training and fitting public model trajectories are not implemented. `REQUIRES_GPU_VALIDATION=False`; CUDA/MPS reject. No Evolve promotion.

### Same-topic comparison

[Data Mixing Laws](../../reproductions/2403.16952-data-mixing-laws/README.md) models domain-mixture proportions and scale against endpoint losses, then searches mixtures. This paper models training progress within a given scale family. Mixture interventions and trajectory forecasting use different coordinates and coefficients; successful fitting is not newly executed training.

### Full experiment and cost decision

**Not reproduced for excessive cost; review DONE**: `not_reproduced_high_cost`, `full_experiment_review_done=true`, no automatic retry. Sections 1.4/6 and Appendices D/F describe up to 7B MoE, 14B total-parameter MMLM and trillions of tokens: FineWeb-Edu/FSDP-2 at about 1M tokens/step for LLMs; DCLM+Shutterstock at 2M tokens/step and active-TPP=100 for MMLMs. Appendix A recommends roughly at least 2B@TPP20 or 1B@TPP100. The multi-scale matrix exceeds one A100/A30 or a Mac. This is a configuration-based assessment, not a measured local full-run duration. No models or datasets were downloaded; the CPU component is a separate bounded deliverable.
