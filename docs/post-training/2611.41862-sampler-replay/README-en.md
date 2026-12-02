# Sampler Replay: replay sampler forward values, not the trainer as target

<!-- source-sha256: 2a16140f3d0e4e3964c7449c9d960fffae44f5bdb029a9d230cbda6d5deffced -->

[简体中文](README.md)

> CPU L1 autograd kernels: actual STE, externally recorded expert routing, full-vocabulary gradient equivalence and ATW. No quantized LLM or RLVR capability experiment. Full campaigns are not reproduced for cost; review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Sampler Replay](https://arxiv.org/abs/2611.41862v1); [fixed v1](https://arxiv.org/html/2611.41862v1) |
| Authors / institutions | Milad Aghajohari, Kamran Chitsaz, Sarath Chandar, Alessandro Sordoni, Michael Noukhovitch and Aaron Courville; page 1 lists Mila, Université de Montréal, Polytechnique Montréal, Chandar Research Lab and Canada CIFAR AI Chair |
| Original publication | **2026-11-30 18:45:22 UTC**, v1; announced December 1 and collected December 2 |
| Author code | [chandar-lab/Sampler-Replay](https://github.com/chandar-lab/Sampler-Replay); no project-level license verified in this inspection; independent mathematics, no upstream code copied |
| Local adapter / key | `adapter: null`; `sampler-replay`; no Evolve integration |
| Local code | `src/auto_research/post_training/sampler_replay.py`; `tests/test_dec02_sampler_replay.py` |

## Original paper summary

### Motivation and changes

Rollout samplers differ from differentiable trainers through quantization, stale parameters or kernels. The paper treats the sampler as the deployed target and the trainer as its gradient proxy: replace forward hidden states, logits and expert choices with sampler records at identical prefixes/positions while backpropagating through the trainer graph. Logits-only replay is a Score Centering gradient special case, not equivalence to all replay variants or regularized SC.

```mermaid
flowchart LR
 S[Frozen sampler records for identical prefixes] --> R[Replay trainer forward values]
 T[Differentiable trainer graph] --> R
 R --> L[External advantage times token log probability]
 S --> A[Maximum-layer cosine-distance ATW]
 A --> L
 L --> G[Backpropagate trainer Jacobian only]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Sampler Replay Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41862v1#page=2)

Image from the [original paper](https://arxiv.org/abs/2611.41862v1); copyright remains with its authors. Complete method panels, author curves and caption on page 2, directly rendered and visually checked. [Provenance and SHA256](assets/provenance.json). Curves are not local measurements.
<!-- paper-figure:end -->

### Core equations

With trainer value $h_\pi$, recorded sampler value $h_\mu$ and stop-gradient sg:

$$
\tilde h=h_\pi+\mathrm{sg}(h_\mu-h_\pi),\qquad
L=-\frac1T\sum_t \mathrm{sg}(w_tA_t)\log\mathrm{softmax}(\tilde\ell_t)_{y_t}.
$$

Forward equals the record and the trainer Jacobian is identity. Author documentation warns that BF16 subtract/add can lose bits. The local implementation clones live values then copies records under no_grad, preserving recorded bits and the original trainer gradient rather than claiming exact cancellation.

Logits-only replay has the same gradient as full-vocabulary SC:

$$
L_{SC}=-A[\log p_y-\sum_v q_v\log p_v],\qquad
\nabla_\ell L=A(q-e_y),\quad q=\mathrm{softmax}(\ell_\mu).
$$

Loss values need not match. Detach q, advantages and ATW. One sampled auxiliary action does not give per-sample exact full-vocabulary equivalence. ATW uses the maximum cosine distance over recorded layers:

$$
d_t=\max_l[1-\cos(h^l_{\mu,t},h^l_{\pi,t})],\qquad w_t=\max(0,1-d_t/\tau).
$$

This is a bias/variance heuristic, not an unbiasedness guarantee. Expert replay executes the recorded expert IDs while trainer-supplied gate weights remain differentiable. Records must align in prefix, position and layer; unrelated rollouts cannot be substituted.

### Published evidence

Figure 1 reports more stable Qwen3-4B training on Sokoban/DAPO with W8A8/W4A8 and INT4 KV. Other experiments cover weight perturbations, staleness and 0.6B–30B models. Effects depend on task, mismatch and ATW threshold, not a universal gain. No production A/B; author curves are not local measurements.

## Local implementation

### Data contract and mapping

`replay` preserves forward bits and trainer-only Jacobians. `policy_loss` aligns tokens/advantages and optionally computes full-vocabulary SC. `trust_weights` detaches maximum-layer discrepancy. `routed_experts` calls actual supplied experts by recorded ID, with gradients to selected experts and trainer gates. These independent CPU kernels do not include vLLM, checkpoints, quantization, rollout, verifiers or multi-node transport. No missing-model fixture is treated as capability success.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.sampler_replay import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_sampler_replay.py -q
```

### Checks and limits

Tests cover float32/BF16 forward bits, identity Jacobians, frozen records, full-vocabulary SC gradient equivalence, constant-reward expected-zero drift, detached maximum-layer ATW at endpoints/intermediate weights, actual recorded expert execution/gate gradients, state shape/advantage alignment and zero norms. Independent review found finite-extreme overflow and tiny thresholds underflowing in the supplied dtype. The repair rescales vectors before cosine and rejects unrepresentable thresholds/log probabilities/losses rather than returning NaN, with float32/64 extreme-value and threshold regressions. The three cores now pass 49 targeted tests; requires-grad advantages and all invalid dimensions are not exhaustively covered. Earlier evidence remains in `attempt1/` and `attempt2/`; repaired source is frozen and rerun. CPU only; CUDA/MPS rejected; no Evolve or real RLVR/model-capability claim.

### Same-topic comparison

[Regularized Score Centering](../2611.21791-regularized-score-centering/README-en.md) centers TIS-weighted scores and adds independently capped reverse-KL regularization. Sampler Replay changes forward points, hidden states and routing; ATW heuristically discounts state mismatch. Logits-only full-vocabulary gradient equivalence does not include RSC ratios, auxiliary sampling or KL, so the complete algorithms are not interchangeable.

### Full-campaign cost

**High cost: not reproduced; review DONE.** The paper has multiple models, mismatch arms and three seeds, with Qwen3-30B-A3B up to 800 steps. Author `docs/replay.md` gives about 24 hours for 600 Qwen3-4B Sokoban steps on four H100s. Recorded hidden states cost about 197/387 GiB per 4096/8192-token step; the paper's roughly 370 GiB figure refers to its maximum-batch-256 configuration, not a universal constant. No model/data download, quantization probe or automatic retry on one A100/A30 or a Mac. CPU checks do not establish transport feasibility or policy returns.

### Source review

Read v1 §3 replay/SC/ATW, experimental/system-cost sections, author README/replay documentation, first-page affiliations and Figure 1, not every appendix table. Batch receipts preserve source hashes and license limitations. No review-watermark advance.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind unified frozen source `10f3c04cd829b4a66bb3ad41b814a99a21822757` and raw execution. L1 diagnostics only, not model capability, GPU evaluation or Evolve promotion; batch duration is not an individual component timing.
