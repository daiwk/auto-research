<!-- source-sha256: 4ca0db8e7e61aedaa82de18ddd32dd3eeaa884d7b63d25242844b3d034aad73d -->

# RADA: current residuals, accumulated debt and time-to-go are distinct

[简体中文](README.md)

> component_only / l1_mechanism, CPU guardrail and dual-update mathematics, not a complete allocation system. Full production replay/A/B experiments are **not reproduced for cost (review DONE)**. No Evolve or automatic retries.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2612.01571v1](https://arxiv.org/abs/2612.01571v1); [fixed v1](https://arxiv.org/html/2612.01571v1) |
| Authors / institutions | First author Kaiyuan Liu, Taobao & Tmall Group of Alibaba; coauthors also at Tsinghua University and National University of Defense Technology |
| Original publication | **2026-12-01 11:24:52 UTC**, arXiv v1, not review date |
| Author code | No author repository for this method found in the inspected fixed paper/appendices; not a claim it was never released |
| Local adapter / key | adapter: null; `rada`; auto_research.reproductions.rada_components.diagnostic |
| Local code | src/auto_research/reproductions/rada_components.py |

## Original paper summary

### Background and defining changes

Request-local boosting does not ensure cycle-wide fulfillment. Reacting only to the latest residual can miss accumulated debt. RADA adjusts request scores using frozen shadow prices, then updates coordinate-specific AMSGrad-style dual states after each batch. Only the main fulfillment coordinate gets raw-debt/time-to-go correction. It neither forecasts future arrivals nor runs an LP solver per request.

<!-- paper-figure:start -->
### Original paper figure

![Original RADA Figure 1](assets/paper-figure-01.png)

Image from the [original paper](https://arxiv.org/html/2612.01571v1), preserved as the unmodified [fixed-v1 original HTML bitmap](https://arxiv.org/html/2612.01571v1/test.png). Copyright remains with the original authors. Complete original caption in [caption.txt](assets/caption.txt); [provenance](assets/provenance.json). Item orders are illustrative; the upper oracle is a reference, not a local result.
<!-- paper-figure:end -->

### Core equations

For frozen per-batch references A and adjacent-bucket slope χ, Eqs.7–9 give

$$
\beta_d=\chi_d A_d/A_{d+1},\quad C_d=(1-\chi_d)A_d,\quad
h_{ij}^{(d)}=r_{ij}(\mathbf1\{z_{ij}=d\}-\beta_d\mathbf1\{z_{ij}=d+1\}).
$$

Omit a pair if either reference is zero. Eq.14 scores candidates by

$$
s_{ij,t}=\lambda_t r_{ij}-c_{ij}-\sum_d\nu_{d,t}h_{ij}^{(d)}.
$$

Eqs.19–20 correct only primary fulfillment:

$$
R_{t-1}=\sum_{\tau<t}g_\tau^\lambda,\quad
\rho_t=w_t\,\operatorname{clip}\!\left(\frac{R_{t-1}}{\max(1,H-t)},-\gamma q_t,\gamma q_t\right),\quad
\widetilde g_t^\lambda=g_t^\lambda+\rho_t.
$$

Debt sums raw, not corrected, residuals and excludes the current batch when computing ρ. Each coordinate retains first/second moments and the maximum second moment before source bias correction and bounded projection; primary/auxiliary rates may differ. Updates after batch t affect batch t+1 only.

### Paper results and production evidence

§4.5 reports a 14-day traffic-randomized production A/B, eligible search traffic split 50/50, incumbent Dual-Based PID control versus RADA under the same serving/update pipeline. Target-supply paid-order share rises **12.7% relative** and overall search GMV **0.13% relative**. The share denominator is all paid orders from eligible traffic, not the target-order count. Only the GMV lift is stated significant under an internal platform protocol; no p-value/CI is disclosed. The net effect does not separately identify demand expansion, substitution or cannibalization. Nine months of subsequent deployment is viability evidence, not a nine-month randomized test.

### Theoretical scope

§3.4/Appendix B concerns canonical stationary stochastic packing with bounded iid arrivals, nonnegative coefficients, predictable decisions and a shared decaying step. Bounds include W_T=Σ|ρ_t| and require corresponding cumulative-correction conditions for O(√T). Production has signed auxiliary coefficients, non-iid traffic and coordinate-specific fixed hyperparameters. **These are not universal nonstationary-production guarantees.**

## Local reproduction

### Data contract and code mapping

discount_guardrails, shadow_scores and update_duals implement only Eqs.7–20 from supplied pCTCVR, opportunity costs, references, hyperparameters and raw batch residuals. Coordinate-specific AMSGrad, post-batch timing and raw debt remain intact. No response model, predictor, real candidate service, Top-K tie-breaking, traffic replay, LP solver or full-algorithm benchmark. Mathematical fixtures provide no market response or production causal effect.

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rada_components import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### Checks and limits

Root implemented and independently reviewed the component. [Formal three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) bind frozen source 0520159e2af04a547fd293ee403cb61e87bcb5a7 with passed checks. They concern zero-reference pairs, score identities, update timing, primary-only correction and raw debt, not orders or GMV. No full training, new agent evaluation, CUDA, production capability or Evolve integration.

### Same-topic comparison

The reviewed peer [Dual-Rerank](../../reproductions/2604.07420-dual-rerank/README.md) distills ordering dependencies and utility from an AR teacher to an NAR rank student. RADA controls cycle-level shadow prices/debt over existing candidate predictions. Rank representation learning does not supply fulfillment control, and dual arithmetic does not learn an AR/NAR scorer. Production metrics and local evidence are not interchangeable.

### Full-campaign cost decision

Private D1–D4 replays, the contiguous 600K-request D2 ablation, production predictors and real 14-day A/B require unavailable logs, responses and serving/fallback infrastructure. One A100/A30 or a Mac cannot reproduce that private matrix. Cheap arithmetic does not make the full campaign reproducible. **Not reproduced for cost (review DONE)**, without large data/weights, probes, paid calls or automatic queues.

### Source review

Complete fixed abs/HTML were captured. HTML SHA256: f605cacb82deb81c4c2aa2fac66c3c58275274e0cd4488d8da8263b3f05d5a0b. Reviewed §3 Eqs.7–20, §3.4 limits, §4.5 and cost settings. One 25-second PDF retrieval timed out; no full-PDF claim or retry.
