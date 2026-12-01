# Pairwise e-process ranking: allocating observations to informative comparisons

<!-- source-sha256: 7f278c365b0dec90ab3651237529665a865ec81b51e59856b93a582a4a5d0f4f -->

[简体中文](README.md)

> CPU L1 numerical diagnostic. No LLM predictor, response generation, human annotation campaign, or capability comparison.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Sample Efficient Ranking of Language Models Using Pairwise Comparisons](https://arxiv.org/abs/2611.36603v1), [fixed full text](https://arxiv.org/html/2611.36603v1) |
| Institutions | First author Somnath Basu Roy Chowdhury: Google Research; University of Southern California collaborator, verified from numbered v1 bylines |
| Original public release | 2026-11-26 19:40:31 UTC, arXiv v1; announced 2026-11-30 (cs.LG new); December1 is capture date |
| Author code | No method repository found in fixed v1/arXiv and bounded official-source checks as of 2026-12-01; not proof that code never existed |
| Local key | `pairwise-eprocess-ranking`; no registered Adapter or Evolve integration |
| Local code directory | [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models), `pairwise_eprocess_ranking.py` |

## Original paper

### Motivation and mechanism

The method jointly chooses model pairs and prompts. Two directional e-processes accumulate evidence from actual judgments; a predictor uses prompt text and observed history to guide sampling. A comparison sorter requests winners and caches unordered pairs. Cyclic preferences may prevent a single consistent ordering: the guarantee concerns the same sorter's output with true pairwise winners, not globally optimal ranking.

~~~mermaid
flowchart LR
 S[Sorter requests pair] --> B[Allocated error tolerance]
 B --> P[Observed-history predictor]
 P --> Q[Full-support prompt proposal]
 Q --> J[Fresh judgment]
 J --> E[Two e-processes]
 E -->|Continue| P
 E -->|Stop| C[Cached winner]
 C --> S
~~~

<!-- paper-figure:start -->
### Key figure from the paper

[![Fixed-v1 Figure 1: adaptive evaluation and sorting](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36603v1#page=6)

Original Figure1 crop, not a local result. [Provenance](assets/provenance.json). Copyright the original authors.
Image from the [original paper](https://arxiv.org/abs/2611.36603v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

Eq4 multiplies the entire betting factor by p/q: E±new=E±old·(p/q)·[1±λ(Y−1/2)], with λ=4(ν−1/2). It is not 1±λ(p/q)(Y−1/2). The capped bet uses previous importance-weighted observations only. Directional proposals q+∝p[ν/(1−ν)]^π and q− with inverse odds are wealth-mixed, then mixed with κp for full support. Stop at 1/α; controlling either declaration at an exact tie requires 2/α. Budget exhaustion may remain unresolved.

Eq17 minimizes the convex surrogate Σlog(1/α)/G under global error, estimated gap-weighted error, and per-pair caps. Nested dual bisection implements α=min(cap,1/[G(ξΔ̂+ζ)]). Estimates are fixed before sorting, or must satisfy conditional spending. The estimated direct-error budget is not a Q-regret guarantee or an exact adaptive-sort cost optimum.

### Published evidence

Table2 uses about 6.8%–21.8% of labels on LMArena/PPE/UltraFeedback, with ranking quality near full-data baselines. These offline author results are not local measurements or production A/B.

## Local implementation

### Inputs and mapping

`active_proposal`, `PairwiseState`, `allocate_error`, and `cached_mergesort` implement the numerical mechanisms. Predictors receive observed history only; a separate callback reveals the sampled judgment. No Gemini, embedding/BLR predictor, model answers, or annotation service is implemented. Supplied diagnostic probabilities and a tiny comparison oracle are explicitly synthetic.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.pairwise_eprocess_ranking import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec01_google_components.py -q
```

### Evidence and boundaries

Independent null-expectation enumeration, SLSQP allocation checks, predictable betting, tie thresholds and unresolved outcomes test the contract. CPU only; CUDA/MPS rejected. Multiple seeds do not upgrade this L1 diagnostic to a real model-ranking comparison. Formal frozen results come from the batch executor.

### Related mechanism

[ProEval](../2604.23099-proeval/README.md) models a target's total score through historical per-item GP correlations. This paper tests pairwise preference direction and supplies a sorter. Posterior variance reduction and anytime-valid comparison error are different guarantees; neither permits unseen target labels.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Table5 reports roughly 2.6k/9.1k/4.4k selector calls and USD 22 / USD 70 / USD 280 per ranking. Three datasets and three repeats imply about USD 1,116 for selectors alone, excluding other arms, responses and human labels. Gemma4 26B is not a free substitute. With one A100/A30 or a Mac, only the CPU kernels run: no models/data, paid APIs, CUDA, or automatic retries.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
