<!-- source-sha256: bfd45234bb9b27419405c2b93f759f35198584e494baf3f5ff80050de02838a6 -->
# SERF: endpoint reward gradients supervise independently re-noised states

[简体中文](README.md)

> `component_only`, L1 CPU analytic flow/loss kernel. This concerns image and continuous-flow post-training, not an LLM algorithm, SD3.5 training or image quality reproduction. Full experiment: **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Simple Endpoint Reward Finetuning](https://arxiv.org/abs/2611.36026v1); [v1 full text](https://arxiv.org/html/2611.36026v1) |
| Institutions | First author Romeo Passaro, University of Oxford / AITHYRA; also Imperial College London, KAIST, TU Wien and Mila |
| Original publication | **2026-11-26 12:46:50 UTC**, arXiv v1; reviewed 2026-11-30 |
| Author code | [MIT author repository](https://github.com/francescoshox/simple-endpoint-reward-finetuning), inspected README with SERF/baseline modules; its four-GPU training was not run |
| Local adapter / key | `adapter: null`; `serf`; `auto_research.foundation_models.serf.diagnostic` |
| Local reproduction code | `src/auto_research/foundation_models/serf.py`; `tests/test_nov30_serf.py` |

## Original paper summary

### Background and changes

Rewards apply to clean endpoints, while fine-tuning updates noisy-state dynamics. SERF generates a detached current-policy endpoint, evaluates its reward gradient once, independently re-noises the endpoint and regresses velocity toward frozen reference velocity plus that gradient. Reuse decouples endpoint generation from the number of training states.

This is not the exact SOC gradient: it approximates gradient transport by an identity Jacobian, differentiates the reference penalty at fixed states and uses the reference corruption kernel as a proxy during training. Positive-alignment results require explicit Gaussian/Jacobian assumptions, not arbitrary models and rewards.

```mermaid
flowchart LR
 P[Detached current ODE] --> E[Clean endpoint]
 E --> G[Endpoint reward gradient]
 E --> N[Fresh independent time and noise]
 N --> X[Re-noised state]
 X --> R[Frozen reference velocity]
 G --> T[Detached target]
 R --> T
 X --> V[Trainable velocity]
 V --> L[Squared norm regression]
 T --> L
```

<!-- paper-figure:start -->
### Original paper figure

[![SERF Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36026v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.36026v1#page=2)，版权归原作者所有。Complete original Figure 1 and caption, page 2, visually checked; [provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
x_1\sim p_1^{\operatorname{sg}(\theta)},\quad t\sim p(t)=2t,\quad \epsilon\sim N(0,I),\quad x_t=t x_1+(1-t)\epsilon,
$$
$$
L_{SERF}=\mathbb E\left\|v_t^\theta(x_t)-\operatorname{sg}\left(v_t^{ref}(x_t)+\nabla R(x_1)\right)\right\|_2^2.
$$

Draw $t=\sqrt U$, not uniform time. Endpoints/gradients may be reused across inner updates, with fresh noise/time. Only predicted velocity receives gradients. Sum squared feature differences, then average samples.

### Paper results

The paper fine-tunes SD3.5-M at 512×512 for PickScore and HPSv2.1 against RSM, VGG-Flow, Adjoint Matching and DRaFT-LV. Appendix E.1 reports 8.865±0.012 seconds/update for ten-step SERF and 6.566±0.004 for five-step SERF on four GH200s, excluding validation/saving. These are not single-A100 times. Matched-reward efficiency does not establish asymptotic convergence or simultaneous gains in every quality/diversity metric. No production A/B test.

## Local implementation and limits

### Data and code contract

`sample_times` uses inverse CDF; `renoise` detaches all sampling inputs; `serf_loss` detaches reference and reward targets. Their independence, current-policy origin and correct reward derivatives remain trusted caller obligations. The diagnostic uses a two-dimensional analytic constant-velocity ODE $\dot x=\mu+\theta$ and linear reward $R(x)=a^Tx$, checking the actual autograd result $\nabla_\theta L=2(\theta-a)$ and one-step surrogate descent. It does not learn images or validate an SOC optimum. Float64 is a local numerical choice, unlike author bf16 training.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.serf import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_serf.py -q
```

### Results, negative controls and boundaries

Tests verify endpoint boundaries, conditional mean/variance, independent reuse, time CDF, finite differences, detached reference/reward/endpoints and squared-norm reduction. Invalid times, shapes, nonfinite values and non-CPU execution reject. Sampling tolerances are implementation checks, not model confidence intervals. Frozen source `3f4482ef714cfd713362e4269367603c731c70b3` passed all checks at seeds 42/43/44: [component results](metrics/component-cpu-seeds42-44.json), [raw unified run](../../research-audits/nov30-latest/raw-cpu.json). Each constant-velocity control has surrogate 0.25→0.16, not image reward improvement. The measured 0.18743933364748955 seconds covers nine CPU components at three seeds each, not SERF alone. No image capability comparison, CUDA path or Evolve integration.

### Same-topic comparison

Reviewed peer [Data-Space Iteration](../2610.12102-data-space-iteration/README.md) refines data predictions with the same original noise and uses teacher-minus-fake DMD. SERF adds fresh noise to current endpoints and forms a reward-gradient-plus-reference velocity target. Shared avoidance of prefix BPTT does not make states, targets or NFE interchangeable. Existing small A100 DMD outcomes are not a SERF baseline.

### Full experiment and cost decision

Section 4.1 uses four GH200s, rank32/alpha64 LoRA, 300 AdamW updates, 64 trajectories×4 targets/update and ten-step rollouts, with reward sweeps and three seeds. Every 20 updates, 200 task prompts and 200 DrawBench prompts each generate 16 images: 6400 images per validation, plus reward/FID/DreamSim models. The author README also defaults to four GPUs and multiple model assets. This exceeds the bounded single A100/A30-or-Mac campaign: `not_reproduced_high_cost`, `full_experiment_review_done=true`. No model/data downloads, APIs, GPU probes or retries; author timing is not extrapolated to single-card runtime.

### Source verification

Fixed v1 PDF SHA256: `c790c845531040ceffbbfbee36b7ad5fdac72c5514092e0a043077209b516dca`. Abstract/HTML/PDF were directly readable; dates agree with API metadata. Method review: Sections 2–3; cost: 4.1, E.1 and the author README. No author training code was executed.
