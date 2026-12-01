<!-- source-sha256: c3856514e94bebd946150c2d544cd70d4e9672c0a9ac9702045daf97fd45255c -->
# FADE: scheduling difficulty and signed gradient mass separately

[简体中文](README.md)

> `review_only`; full experiments are not reproduced for cost, review DONE. No local EMA/advantage implementation, training, metrics or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [FADE](https://arxiv.org/abs/2607.01490v2); [fixed v2](https://arxiv.org/html/2607.01490v2) |
| Institutions | Juliette Decugis: FAIR at Meta / Inria, ENS; Sean O'Brien: work done at Meta, now UCSD; Gabriel Synnaeve and Taco Cohen: FAIR; Francis Bach: Inria/ENS |
| Original / revision | 2026-07-01 21:39:19 UTC; v2: 2026-11-27 21:53:56 UTC. PDF self-date Dec 1 and HTML Nov 27 do not override submission history |
| Author code | Code experiments use an internal RL codebase; SWE uses public prime-rl. No separately verified FADE method repository; a framework link is not a method release |
| Local adapter / key | `adapter: null`; `fade`; no operator |
| Local reproduction code | None created; review documentation only |

## Original paper summary

### Background and changes

Advantages entangle prompt difficulty, positive/negative gradient balance and scale. For binary rewards, the paper separates success/failure masses $m_S=w_Sp$, $m_F=w_F(1-p)$. FADE schedules difficulty and sign bias from independent online solve-rate and entropy signals, not a fixed time curriculum.

```mermaid
flowchart LR
 R[Grouped binary rewards] --> P[Batch solve-rate EMA]
 E[Sampled token surprisal] --> H[Entropy EMA]
 P --> A[Difficulty exponent]
 H --> D[Failure multiplier]
 A --> W[Prompt-centered advantage]
 D --> W
```

<!-- paper-figure:start -->
### Original paper figure

[![FADE Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2607.01490v2#page=2)

Fixed v2 page 2, original complete figure/caption, visually reviewed; author copyright, [provenance](assets/provenance.json). These curves are not local training.
Image from the [original paper](https://arxiv.org/abs/2607.01490v2); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

$$
\alpha=(1-\hat p)/\hat p,\quad\delta=\operatorname{clip}(1+\hat H-H^*,0.3,1),\quad A_i=(1-\bar r)^{\alpha-1}\frac{r_i-\bar r}{1\;\text{if }r_i\ge\bar r\text{ else }\delta}.
$$

The two batch-level EMAs use coefficient 0.02, while $\bar r$ remains prompt-local. Initialize $\hat p=0.5$, entropy from the initial policy and target about half the initial entropy. The static Power scaling constant is not silently added to dynamic FADE. Endpoint/numerical handling would require an explicit implementation contract; no fixture makes that choice here.

### Paper results

Figure 1 compares pass@1/10/100 at 7B/32B. Appendix G reports peak pass@1 at 30k rather than 50k steps for 7B, and 15k rather than 17.5k for 32B, versus static Power. Higher entropy targets can cause rank-1 update concentration. Current v2 results are reviewed without claiming a complete v1→v2 diff or that every mechanism originated in this revision. No production A/B test.

## Local review

### Data and code contract

No sampling, EMA kernel, model, capability data run or local scores. Method review is not reproduction.

### Related mechanisms

[GRPO](../2402.03300-grpo/README.md) normalizes group-relative rewards. FADE separately schedules difficulty and failure mass. TAP softmin-weights continuous low-tail outcomes within a prompt; its signals and objective differ from FADE's binary solve-rate/entropy controller.

### Full experiment and cost

Appendix B/Table 2 uses 64 GPUs for Qwen2.5-7B code, 256 for CWM32B, 32 GB300 for Qwen3.5-35B-A3B SWE, a CPU test cluster, 25k coding problems, 4522 SWE tasks, up to 131k context/128 turns and multiple advantage ablations. Terminal `not_reproduced_high_cost` under one A100/A30 or Mac; no downloads, probes or automatic retries, and no invented GPU-hours/fees.

### Sources

PDF SHA256: `bb1398344e333c8a8676c90ef934353d68a3c55c8459ea49f7169a18fbf7b455`. Read §§2–4, Appendices B/G, Algorithms 1–2, title-page affiliations and official submission history.
