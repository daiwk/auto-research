# Commitment tuning links reinforcement learning and maximum likelihood through per-example gradient amplification

<!-- source-sha256: e18f9fdd8854601f620d07522cd785f2b375a850b282033101a5c26a871c3ebb -->
[简体中文](README.md)

> CPU L1 mechanism diagnostic. Implements the loss and per-example GARL gradient from fixed v3. The full training matrix was too costly to reproduce. Review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [How Fast Should a Model Commit to Supervision? Training Reasoning Models on the JQ Loss Continuum (fixed v3)](https://arxiv.org/html/2604.25907v3) · [arXiv version history](https://arxiv.org/abs/2604.25907) · [Fixed PDF](https://arxiv.org/pdf/2604.25907v3) |
| Institutions | Chu-Cheng Lin and Eugene Ie, both Google in the fixed-v3 byline |
| Original publication | **2026-04-28 17:52:38 UTC**, arXiv v1. The v3 submission was 2026-10-30 03:56:49 UTC, and the PDF cover is dated November 2. This historical addition was found through the [December 4 Google Research post](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/). |
| Author code | No public author implementation repository found in the fixed paper, official post, or searches by title and author. Appendix E.4 provides pseudocode. |
| Local adapter / key | `adapter: null`, method key `commitment-tuning`, identity `post-training:commitment-tuning` |
| Local code | `src/auto_research/post_training/commitment_tuning.py` and `tests/test_dec07_commitment_tuning.py` |

## Original paper

### Motivation and changes

The model samples a latent rationale before generating an answer. Exact-match reinforcement learning can stall at cold start when the marginal probability of a correct answer is very small. The paper uses $q$ to adjust the gradient magnitude for each training example. Higher $q$ strengthens the update on examples the model finds harder and also speeds up fitting mislabeled examples. GARL samples rationales from the current model and teacher-forces the canonical answer conditional on each rationale. PAFT importance-resamples these rationales from an approximate posterior and attenuates the joint log-probability gradient.

~~~mermaid
flowchart LR
  A[Question and canonical answer] --> B[Sample rationales from the current model]
  B --> C[Compute conditional answer likelihood per rationale]
  C --> D[Apply sample weights and leave-one-out baseline]
  D --> E[Combine rationale and answer gradients]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v3 Figure 1 showing success probability and per-example gradient amplification](assets/paper-figure-01.png)](https://arxiv.org/pdf/2604.25907v3#page=2)

Direct render of fixed-v3 PDF page 2 with Figure 1 and its full caption. The scientific content is unchanged. Copyright belongs to the original authors. The paper is licensed CC BY 4.0. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Let $P_\theta$ be the probability of the canonical answer conditional on the input, marginalized over rationales. Equation (1) defines

$$
\ell_q(P_\theta)=\begin{cases}
\dfrac{1-P_\theta^{1-q}}{1-q} & 0\le q < 1,\\
-\log P_\theta & q=1.
\end{cases}
$$

The $q=0$ endpoint minimizes $1-P_\theta$ and the $q=1$ endpoint minimizes the negative log marginal likelihood. Relative to $q=0$, the exact gradient for each example is multiplied by $P_\theta^{-q}$. This changes the relative gradient weights across examples. SFT with annotated rationales optimizes an evidence lower bound on the same marginal likelihood.

In GARL Algorithm 1, $w_m$ is the conditional likelihood of the canonical answer following sampled rationale $m$. The full-sample and leave-one-out means are $\bar w$ and $\bar w_{\neg m}$. Let $s_m$ denote the rationale log-probability score and $a_m$ the conditional answer log-probability score. Equation (19) with the algorithm's $M^{-q}$ normalization gives

$$
\hat g=-\frac{1}{M^{q+1}}\sum_{m=1}^{M}
\left[\left(\frac{w_m}{\bar w^q}-\bar w_{\neg m}^{1-q}\right)s_m
+\frac{w_m}{\bar w^q}a_m\right].
$$

The leave-one-out baseline applies only to the rationale score. At $q=0$, the estimator recovers the paper's Rao–Blackwellized RLOO and retains the differentiable conditional answer probability. Substituting the sample mean for $P_\theta$ introduces finite-sample bias, which the paper separates from the variance reduction provided by the baseline.

### Published evidence

Fixed-v3 §5 tests cold start on FinQA, HotPotQA and MuSiQue with Qwen 3 0.6B, Qwen 3 8B and Gemma 4 E4B. On the tested parameter grid, Qwen 3 0.6B first escaped cold start at $q=0.75$ on all three datasets, Qwen 3 8B at $q=0.85$, and Gemma 4 E4B at task-dependent thresholds. In Table 2, replacing 20% of training answers for Qwen 3 0.6B on FinQA lowered p@1 by 6.3 percentage points at $q=1$ and 0.9 points at $q=0.75$. Only the clean $q=0.75$ control is a three-seed mean. The other noise-study values use one seed. The authors selected checkpoints on validation m@16 and reported test results. The paper reports controlled offline experiments and provides no production A/B results.

## Local reproduction

### Data and code contract

`commitment_loss` takes finite nonpositive marginal `log_success` values and evaluates the loss with `expm1`. `garl_gradient` takes canonical-answer log likelihoods for at least two sampled rationales for one input and two aligned arrays of actual score gradients. The pathwise coefficient is computed in log space. Prefix and suffix log-sum-exp calculations retain tiny remaining weights when a dominant sample is excluded. The component runs neither rationale/answer generation nor PAFT or optimizer updates. The diagnostic derives exact scores from a three-outcome categorical policy and a conditional Bernoulli answer model with synthetic training supervision. It accesses no model, external data, model API, or evaluation answers.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.commitment_tuning import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec07_commitment_tuning.py -q
```

### Controls and limits

Eighteen focused tests cover the loss endpoints and the limit near $q=1$, agreement with the direct formula, controls that remove either score term, cancellation of the rationale term for equal weights, linear-probability underflow, leave-one-out behavior with a dominant weight, invalid input, and the CPU contract. The [three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind the local diagnostic source. Seeds vary only the tiny policy's samples and do not select $q$ or compare training capability. The component has no CUDA path or Evolve promotion.

### Same-topic comparison

[RLOO](../2402.14740-rloo/README-en.md) samples complete responses, subtracts the other responses' mean KL-shaped reward from each response's reward, and multiplies the resulting advantage by the response score. GARL defines its leave-one-out baseline over rationale samples and adds a differentiable conditional answer-likelihood term. The $q=0$ GARL limit is RB-RLOO with this term. Relabeling classic RLOO's scalar rewards would miss it.

### High-cost full experiments

The published configuration in fixed-v3 §5.1 and Appendix F uses eight NVIDIA A100 80GB accelerators per training run. The three models take about 2–4.5, 3–5 and 5–8 minutes per step respectively, excluding validation. Training subsets contain about 6.1K, 9.1K and 10.0K examples. Runs use two epochs with batch size 64, 16 or 32 rollouts per input, rationale caps of 2048–4096 tokens and another 128 tokens for the answer. The matrix also varies $q$, prompting and label noise. These are author-reported costs. Full runtime on one A100/A30 or a local Mac remains unknown. **Too costly to reproduce (review DONE).** No weights or data were downloaded, no full-run probe was attempted, and no automatic retry was scheduled.
