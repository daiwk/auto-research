# Conformal Unlearning: calibrating inference-time filtering with verifier feedback

<!-- source-sha256: 18c00eca0cf53cc0b458ba8a89a0cd841ea0c515eedc7b92d7c5c383092abfc7 -->

[简体中文](README.md)

> **Review DONE / not reproduced for high cost.** Fixed-v2 method, revision and cost review only; no local unlearning model, verifier or metrics.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Inference-time Unlearning Using Conformal Prediction, v2](https://arxiv.org/abs/2602.03787v2); [fixed PDF](https://export.arxiv.org/pdf/2602.03787v2) |
| Institutions | Fixed-v2 byline: first author Somnath Basu Roy Chowdhury, Rahul Kidambi, Avinava Dubey, Amr Ahmed and Aranyak Mehta: Google Research; David Wang and Gokhan Mergen: Google |
| Original publication | 2026-02-03 17:46:50 UTC, arXiv v1; not a November first release |
| Revision/discovery | v2 updated 2026-11-26 06:06:53 UTC; newly captured November 30. Announcement date not verified |
| Author code | Appendix B.3 promises release after acceptance; no verifiable method repository found in this bounded PDF/arXiv/source check. Not a categorical never-released claim |
| Local key | `conformal-unlearning`, literature identity only; no Adapter/operator |
| Local reproduction code directory | None; review-only, without a quantile or fake-verifier substitute |

## Original paper

### Motivation and mechanism

Instead of changing weights, a verifier checks generated answers for disclosure of specified forget information. Rejected answers and verifier feedback enter the history for another refinement. Calibration records the iterations required for first acceptance, setting a conformal inference budget. If no attempt passes before exhaustion, return the highest-scoring answer seen. This is neither guaranteed success on every input nor removal of training influence from model weights.

```mermaid
flowchart LR
    C[Independent calibration prompts] --> T[First-acceptance iteration budget]
    X[Prompt and forget scope] --> L[LLM generation]
    L --> V[Verifier score and feedback]
    V --> G{Acceptance threshold met}
    G -->|Yes| Y[Return answer]
    G -->|No and budget remains| H[Update answer-feedback history]
    H --> L
    T --> G
    G -->|Budget exhausted| B[Return highest score seen]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Figure 1: verifier feedback and iteration limit](assets/paper-figure-01.png)](https://arxiv.org/pdf/2602.03787v2#page=5)

> Fixed-v2 Figure 1, page 5; not v1 or local execution. [Provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Equations and revision boundary

Algorithm 1 immediately accepts when $V(y_t;x)\ge\lambda$; otherwise update history and keep the best response. Equation 3 calibrates $T_\alpha$ from first-acceptance counts. Coverage is **marginal** over calibration/test inputs, with i.i.d. and verifier assumptions. It is not a per-input, arbitrary-attack or true-deletion certificate.

The noisy-verifier lower bound is $1-\alpha-\epsilon$ in v2 Equation 6, versus $(1-\alpha)(1-\epsilon)$ in v1. With both parameters 0.1, these are 0.8 and 0.81. The following v2 paragraph still retains $\alpha_\epsilon\le(\alpha-\epsilon)/(1-\epsilon)$. Under the new additive bound, a sufficient condition for target $1-\alpha$ would instead be $\alpha_\epsilon\le\alpha-\epsilon$, when feasible. This is a source inconsistency and direct algebra check, not a repaired theorem or validated verifier. Preserve v2 Equation 6 and flag the conflict rather than treating the old adjustment as a new guarantee.

### v2 changes and reported results

The v1 abstract's up-to-93% reduction in unlearning error becomes approximately 58% average improvement in forget quality in v2. Metrics and aggregation differ; this is not a matched new-versus-old win rate. V2 uses Gemini 2.0 Flash as its operational verifier, evaluates main results with Gemini 3.1 Flash Lite, GPT-5 mini and Claude Haiku 4.5, and examines ten learner/verifier pairs. V1's main setting used Gemini 3 Pro. The feedback/calibration framework remains, but bounds, evaluation and reported results change substantively, beyond venue wording.

No production online A/B is reported. RWKU/WPU judge scores and WMDP multiple-choice accuracy are not local results. Output filtering does not establish that the underlying model forgot knowledge.

## Local disposition and cost

### Same-topic comparison

[FUSE](../2604.18547-fuse-verifiers/README.md) estimates quality and learns an ensemble from multiple verifiers, relying on identification assumptions including majority-better-than-random and triple conditional independence. This paper uses one operational verifier to drive iterative refinement and calibrate its budget. Neither automatically supplies a reliable instance of the other; conformal calibration cannot repair a biased judge. Keep truth labels on the independent evaluation side. A quantile function or fixed-score fixture is not the full unlearning method.

### Full campaign and decision

**Not reproduced for high cost; review DONE.** V2 §4/Appendix B uses Gemma 12B/27B on TPU/JAX/Gemma3, an operational LLM verifier, three independent evaluation judges and multiple learner/verifier pairs. RWKU's three forget splits contain about 3.3k/2.9k/6.98k prompts, with WPU/WMDP additional. Table 2 reaches a 100-iteration limit; average forget-set use is 10.32 iterations. GA/NPO baselines require ten training epochs. A single A100/A30 or Mac does not make this TPU/API multi-arm matrix cheap. This is configuration-based assessment, with no invented total time/fee, model/data downloads, paid API calls, probes, quantized substitutes or automatic retries.
