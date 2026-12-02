# BranchCert: anytime-valid verdicts with shared paid scores

<!-- source-sha256: 3492850a0d514afdfab6d8d3c6ec784fb2fd728e7ff614f1dbe46e0dcabc75d5 -->

[简体中文](README.md)

> CPU L1 finite-table statistical component only. No program proposer, model execution or self-improvement capability claim. Full model campaigns are not reproduced for cost; review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Pay Once, Certify Every Round](https://arxiv.org/abs/2611.41181v1); [fixed v1](https://arxiv.org/html/2611.41181v1) |
| Authors / institutions | Ziming Wang: HKUST; Jingmin Zhu: Monash University; Yuheng He: Sun Yat-sen University; Qingyu Yin: National University of Singapore; Xiuyu Li: Renmin University of China, verified on v1 page 1 |
| Original publication | **2026-11-30 13:37:08 UTC**, v1; December 1 announcement and December 2 collection are not the original date |
| Author code | [ZenAlexa/pay-once-certify-every-round](https://github.com/ZenAlexa/pay-once-certify-every-round); MIT code, CC BY 4.0 records; independent formula implementation, no upstream source copied |
| Local adapter / key | `adapter: null`; `branchcert`; no Evolve integration |
| Local code | `src/auto_research/agent_research/branchcert.py`; `tests/test_dec02_branchcert.py` |

## Original paper summary

### Motivation and changes

One parent and K fixed candidates must meet improvement requirements on Q targets. BranchCert shares a uniform without-replacement task order per target, pays each parent cell only once, and uses confidence sequences to stop with ACCEPT, NONE BETTER or budget-limited UNDECIDED. The +H variant freezes historical predictions and valid cell ranges before drawing the order, then bets on residuals. Prediction accuracy is not required for validity; valid ranges and pre-order freezing are.

```mermaid
flowchart LR
 H[Frozen paid-history predictions] --> O[Shared random order per target]
 O --> R[Lazy child and parent reads]
 R --> W[Seven wealth mixtures and persistent crossing masks]
 W --> B[Intersect with exact unread interval]
 B --> V[Accept exclude or remain undecided]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original BranchCert Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41181v1#page=2)

Image from the [original paper](https://arxiv.org/abs/2611.41181v1); copyright remains with its authors. Complete Figure 1 and caption on page 2, directly rendered and visually reviewed, without scientific edits. [Provenance and SHA256](assets/provenance.json). Author results are not local measurements.
<!-- paper-figure:end -->

### Core equations

For binary differences $d_i=y_{kqi}-z_{qi}$, total $D_{kq}=\sum_i d_i$ must reach $T_q=N_qb_q$. Given observed parent and child cells, $R=\sum_{O_c}y-\sum_{O_p}z$ has the exact interval:

$$
[R-(N-|O_p|),\ R+(N-|O_c|)].
$$

With frozen predictions, $e_i=d_i-p_i$. For integer total hypothesis $m\in[-N,N]$:

$$
\nu_t(m)=\frac{(m-S_{t-1})-(P-P_{t-1})}{N-t+1},\qquad
M_t^\pm(m)=\sum_\theta w_\theta\prod_{j\le t}[1\pm\lambda_j^{\theta,\pm}(m)(e_j-\nu_j(m))].
$$

The equal-weight grid is .05, .1, .2, .3, .5, .7 and .9. Positive bets divide by the distance from the unread residual minimum to $\nu$; negative bets use the distance to the maximum, floored at .05. Mix wealth, not log wealth. One-sided levels are $\alpha/(2K)$ for lower bounds and $\alpha/(2Q)$ for upper bounds. Any historical crossing excludes a hypothesis permanently. Empty intersections with the exact interval fall back to that interval without resetting crossing masks.

Accept a candidate only when every lower bound reaches its target; exclude it if any upper bound is below target. Read the first surviving candidate and its uncertified target minimizing $(U-T)/N$. Flush remaining parent cells after half the candidate row is paired. After every newly read parent cell, including ordinary pairing and flushing, recheck exact/statistical bounds before paying for a child. This allowed adaptive schedule fixes a boundary where the final parent payment already decided the verdict but was reported undecided. +H predicts $(s_i+2\bar y)/(n_i+2)-z_i$ with range $[-z_i,1-z_i]$ when parent is known; otherwise prediction 0 and range $[-1,1]$.

### Published evidence

On six Qwen3.5-9B prompt-improvement chains, v1 reports average +H reads of 19.4% versus 39.9% for exact unread bounds, with no wrong verdict. Certification concerns the fixed table, not automatic generalization; fresh-task evaluation is separate. No production A/B is reported. These are author observations, not local improvements.

## Local implementation

### Data contract and mapping

`ResidualCS`, `history_prediction` and `certify` implement the stated mixture, Eq.3, lazy callbacks, shared order/cache, first-payment and budget scheduling. The caller must ensure trustworthy paid outcomes, fixed candidates, predictions/ranges frozen before randomization and correct bounds. The kernel cannot inspect unread outcomes to choose candidates. Prediction arrays are copied.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.branchcert import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_branchcert.py -q
```

### Checks and limits

Tests cover exact intervals, enumerated wealth-process martingales, no duplicate parent payment, budget uncertainty, fully read tables and invalid historical ranges, plus two final-parent-cell verdict regressions. A K-not-equal-Q wrapper multiplicity regression is not present; formula review is not that executed negative control. The three new CPU cores pass 49 targeted tests. Earlier execution evidence remains in this batch's `attempt1/` and `attempt2/`; repaired source is frozen and rerun. Tests are not a full reproduction. CPU only; CUDA/MPS rejected; no Evolve or model-capability claim.

### Same-topic comparison

[TAME](../2611.40416-tame/README-en.md) separates mean gain from start/record category floors under fresh/iid or acceptance-bit-only reuse assumptions. BranchCert saves reads on a fixed finite score table using without-replacement confidence sequences. It does not supply TAME's historical category floors, and TAME's scalar gates are not anytime certificates. Their protected quantities and disclosure assumptions differ.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Six Qwen3.5-9B chains use eight rounds each and 27,000 cells per round. Live Granite4.2-8B replay and loops of up to 12 rounds/108,000 acceptance cells use one H100 per loop. Author H200 measurements are 2,385/3,212 seconds for a full table versus about 1,735–2,448 seconds for certificates, with 12–25 million output tokens; evaluation beyond the read budget costs extra. These are author configurations/measurements, not local timings. No models, record datasets, probes or automatic retries on the single A100/A30-or-Mac budget.

### Source review

Read fixed-v1 definitions, Eqs.1–4/7, Algorithm 2, guarantee/implementation/cost sections, author README and first-page affiliations, not every proof page. Complete page-2 figure checked. The batch `post-primary-review.json` records dates, versions and HTML/PDF hashes. No exhaustive scan or watermark advance is claimed.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind unified frozen source `10f3c04cd829b4a66bb3ad41b814a99a21822757` and raw execution. L1 diagnostics only, not model capability, GPU evaluation or Evolve promotion; batch duration is not an individual component timing.
