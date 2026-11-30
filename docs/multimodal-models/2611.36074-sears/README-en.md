<!-- source-sha256: c6585261a102061d4e075134097f2b14679cafaeb0cd8e8fb7ae02e4d3a347de -->
# SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning

[简体中文](README.md)

> CPU L1 prototype/root routing and ARS matrix kernel, `diagnostic_only=true`. Inputs are external features and LoRA factors; no instruction encoder, VLM or continual training is implemented.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Fixed arXiv v1](https://arxiv.org/abs/2611.36074v1) / [PDF](https://arxiv.org/pdf/2611.36074v1) |
| Organization | Xidian University; first author Huaijie Wang; all affiliations verified from title-page footnotes; not a Meta paper |
| First publication | 2026-11-26 13:22:29 UTC (v1); locally reviewed 2026-11-30 |
| Author code | [HuaijieWang/SEARS](https://github.com/HuaijieWang/SEARS), readable revision `61695f12eda4bc6ce4ed737963cb600a37918245`; local implementation follows the fixed paper, not an executed upstream training run |
| Local key / Adapter | `sears` / `adapter: null`; no executable reproduction adapter registered |
| Local code directory | `src/auto_research/multimodal/`; module `src/auto_research/multimodal/sears.py` |
| Source fingerprint | v1 PDF SHA256 `54802ed6119f9cb2b8610257c848cd3925a92359d1e4db1bae5d98319d62cbfd` |

## Original paper

### Motivation and changes

Continual multimodal instruction tuning must preserve visual knowledge and instruction-defined behavior. Similar instructions can ambiguously route to separate task experts. SEARS retains one prototype per task but selectively shares projector-LoRA logical roots. After reuse, Adaptive Retention Synthesis (ARS) merges effective LoRA matrices; the newly trained projector is retained directly.

```mermaid
flowchart LR
 A["Mean external instruction features; normalize"] --> B["Nearest identity; reuse or create root"]
 B --> C["Train selected expert: not implemented locally"]
 C --> D["Old/new effective LoRA: amplitude and confidence"]
 D --> E["Truncated SVD restores rank"]
 E --> F["Sum task probabilities by root; mix operators and outputs"]
```

<!-- paper-figure:start -->
### Original figure

[![Original Figure 2: SEARS routing, ARS and inference](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36074v1#page=5)

> Complete original Figure 2 and caption preserved. 图片来自[原论文](https://arxiv.org/pdf/2611.36074v1)，版权归原作者所有. [Provenance](assets/provenance.json). Its training pipeline is not locally implemented behavior.
<!-- paper-figure:end -->

### Core equations

Eqs.3-5 normalize the mean of external instruction features: $c_t=\operatorname{Norm}(N^{-1}\sum F_{txt}(u))$. Reuse $H(j^*)$ when the nearest historical identity satisfies cosine $s_{t,j^*}\ge\Theta$; otherwise create a root. Tasks sharing a root retain separate prototypes. Eqs.21-24 softmax over identities, then sum by root: $\pi^{root}=G^T\pi^{task}$. Mix effective LoRA operators and individual nonlinear projector **outputs**, not projector parameters.

For each module, $W_o=\varsigma B_oA_o,W_n=\varsigma B_nA_n,D=W_n-W_o,Z=D^2$. Eqs.10-16 give

$$
I_\zeta=(|W_\zeta|+\epsilon)^2,\quad \Lambda_{amp}=\frac{I_n}{I_o+I_n+\epsilon},\quad
m_\ell=\operatorname{Med}_{lo}(Z_\ell),\quad \eta_\ell=m_\ell/\bar z_\ell,
$$

$$
\kappa=\operatorname{Med}_{mid}\{\eta_\ell:m_\ell,\bar z_\ell>0\},\quad
\tau_\ell^2=m_\ell/\kappa,\quad
\rho_\ell=\frac{Z_\ell}{Z_\ell+\max(\tau_\ell^2,\epsilon)+\epsilon},\quad
W_*=W_o+\rho\Lambda_{amp}D.
$$

Within a module, an even-length median takes the lower central entry. Across modules, an even-count median averages both central ratios, weighting modules equally rather than pooling entries. Empty $U^+$ retains stored LoRA factors and the new projector. When only one module has zero median but others calibrate, that module still uses $\tau^2=0$ with the epsilon floor. Eq.18 truncates $W_*$ to the prescribed rank; recovered factors include execution scale so $\varsigma B_*A_*=\widehat W$. Coefficients therefore depend on effective operators, not their equivalent factor gauges.

### Reported results

Table I reports UCIT MFT/MFN/MAA=75.54/74.32/83.01 and BWT=-1.47. These are different continual-learning aggregates, not one accuracy. Table XI compares rank-16 and dense-target UCIT MFN=74.32/74.44: truncation introduces error, not exact equivalence. No production online A/B is reported. These scores were not locally replicated.

## Local component

### Data protocol and code mapping

`prototype`, `allocate` and `root_probabilities` organize external features and roots. `effective_lora` handles scale; `synthesize` implements calibration, amplitude/confidence, dense targets and SVD. `synthesize_lora` retains original stored factors for empty $U^+$. `mix_outputs` mixes supplied matrices or already-evaluated projector outputs, not a nonlinear projector implementation.

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal.sears import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Checks and limits

Independent NumPy references check lower/mid medians, equal-module calibration, empty calibration, zero-median modules, gauge invariance, singular-tail error, execution-scale recovery and root aggregation. [Formal three-seed metrics](metrics/component-cpu-seeds42-44.json) and the [raw batch record](../../research-audits/nov30-latest/raw-cpu.json) identify executed commit `3f4482ef714cfd713362e4269367603c731c70b3`. All checks pass for seeds42/43/44. Root-operator maximum absolute error is zero for each; SVD residual norms range approximately0.273-0.558. These are small-matrix results. **0.18743933364748955 seconds covers all nine CPU components, three seeds each**, not SEARS-only runtime or 7B continual fine-tuning speed.

Weight amplitude is a proxy under similar activation statistics. ARS contracts the amplitude-proposed update norm, but historical response loss also depends on projector changes, root probabilities and smoothness assumptions. Matrix bounds do not establish absence of forgetting. There is no CLIP/visual encoder, LoRA training, raw instruction, VLM response or benchmark evaluation. Seeds only create small matrices. No measured inference speedup, storage savings or continual-learning capability is claimed. CPU-only, `REQUIRES_GPU_VALIDATION=False`; CUDA/MPS reject. No Evolve promotion.

### Same-topic comparison

[LLaVA](../../reproductions/2304.08485-llava/README.md) connects visual features to language generation through a projector and instruction supervision. SEARS organizes and preserves continually adapted states on an existing multimodal model. Shape alignment, expert access and retention are distinct guarantees. Computable prototypes do not mean a trained instruction encoder; ARS arithmetic does not mean a VLM learned a task.

### Full experiment and cost decision

**Not reproduced for excessive cost; review DONE**: `not_reproduced_high_cost`, `full_experiment_review_done=true`, no automatic retry. Section IV-A uses LLaVA-v1.5-7B and additionally InternVL-Chat-7B on UCIT. UCIT/TriGap/CVIT/CoIN have 6/10/6/8 sequential tasks plus baselines and ablations. LLaVA trains selected LoRA/projector states for one epoch per task, rank16, batch32 with two accumulation steps on one A800. Dataset preparation, sequential training and generative evaluation exceed this batch's one-A100/A30-or-Mac low-cost component scope. This is a configuration-based assessment, not a measured full-run duration. No checkpoints or benchmarks were downloaded, and no expensive probe was launched to demonstrate cost.
