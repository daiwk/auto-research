# APEX: lineage-driven stratification and evaluation-budget planning

<!-- source-sha256: cc4733557771c60c3ddfb15ac0e8ef34ecd78cd91407a91ed1730f5afd9b4585 -->

[简体中文](README.md)

> `component_only`, L1 CPU mechanism diagnostic. No prompt generation, LLM/judge execution, complete APEX or Evolve capability. The full experiment is **not reproduced for high cost, review DONE**, with no automatic retry.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection](https://arxiv.org/abs/2606.11459v1); method and results fixed to [v1 PDF](https://arxiv.org/pdf/2606.11459v1) |
| Institutions | Fei Wang, Si Si and Inderjit S. Dhillon: Google; Cho-Jui Hsieh: UCLA, verified on PDF page 1 |
| Original publication | **2026-06-09 21:22:06 UTC**, arXiv v1; not a November 29 first release |
| Author code | **No verified author APEX implementation found** as of 2026-11-29 in the fixed paper, arXiv/Google pages or bounded title/identity searches. Linked APO/GEPA repositories are baselines, not APEX source |
| Local adapter/key | `adapter: null`; `apex-prompt`; `auto_research.agent_research.apex_prompt.diagnostic` |
| Local code | `src/auto_research/agent_research/apex_prompt.py`; `tests/test_nov29_apex_prompt.py` |

### Historical intake and source differences

The [Google detail page](https://research.google/pubs/apex-efficient-prompt-optimization-with-dynamic-data-selection/) uses the alias “APEX: Efficient Prompt Optimization with Dynamic Data Selection” and reports 15.1% average improvement. Fixed v1 instead reports **11.2 percentage points** for Gemini and **6.8 points** for Gemma in Table 1. We follow the fixed paper, without merging conflicting figures or inventing an unpublished revision. Listing dates do not replace arXiv publication time.

The URL already appeared in the November 27 raw catalog. The November 18 `google-source-review.json` already recorded identity `2606.11459` as historical/date-only, explicitly without method review or intake. This is a **historical method/component backfill**, not new catalog growth, first identity discovery or a new release taken from an unchanged recent pool. [Primary review record](../../research-audits/nov29-latest/apex-primary-review.json). The global review watermark does not advance.

## Original method

### Motivation and changes

Related prompts often all pass or all fail the same items. APEX keeps model weights fixed and adapts the development items used for mutation and comparison. Recent sparse lineage scores define Easy, Hard and Mixed tiers. Mixed-Fail items guide external critique/mutation; Mixed-unknown items are mandatory for selection, followed by positive/negative quotas that check regressions and fixes. Historical consistency is not permanent difficulty or proof of causal fixability.

```mermaid
flowchart LR
 H[Sparse development lineage] --> V[Last k valid outcomes per item]
 V --> B[Easy Hard Mixed by current cache status]
 B --> M[Unused Mixed-Fail then Hard-Fail]
 M --> L[External critique and mutation not implemented]
 B --> P[Required Mixed-unknown and signed quotas]
 P --> C[New candidate and missing parent cells only]
 C --> E[External evaluation numeric results only locally]
 E --> U[Paired strict comparison cache and alpha update]
 U --> H
```

<!-- paper-figure:start -->
### Original figure

[![Original Figure 1: lineage, dynamic tiers, mutation and selection](assets/paper-figure-01.png)](https://arxiv.org/pdf/2606.11459v1#page=3)

Original image from the [paper](https://arxiv.org/pdf/2606.11459v1#page=3), page 3, Figure 1; the complete figure and caption are preserved, cropping only unrelated prose/whitespace. Copyright belongs to the original authors. LLM mutation and complete prompt search shown in the figure are outside local scope. [Provenance](assets/provenance.json). 图片来自原论文，版权归原作者所有。
<!-- paper-figure:end -->

### Equations

Algorithm 2 and Eqs.6-7 remove unobserved outcomes before taking each item's last k valid observations:

$$
R_i=\{s(P,x_i):P\in\operatorname{last}_k(H^{(i)}_{\mathrm{valid}})\},\qquad
\operatorname{Tier}(i)=\begin{cases}E,&\operatorname{Set}(R_i)=\{1\},\\H,&\operatorname{Set}(R_i)=\{0\},\\M,&\operatorname{Set}(R_i)=\{0,1\}.\end{cases}
$$

This is not taking the last k rows and replacing missing scores with zero. Tier and current-prompt cache status form nine buckets; the current prompt need not be the last candidate. Eq.8 draws mutation errors from $(B_{M,0}\cup B_{H,0})\setminus U$, prioritizing Mixed-Fail. Usage resets only when the entire eligible failure pool is exhausted.

Algorithm 1 and Eqs.9-10 use:

$$
D_{\mathrm{req}}=B_{M,\varnothing},\quad R=N-|D_{\mathrm{req}}|,\quad
k_{\mathrm{pos}}=\lfloor\min(\alpha,\rho_{\mathrm{mix}},\rho_{\mathrm{all}})R\rfloor,\quad
k_{\mathrm{neg}}=R-k_{\mathrm{pos}}.
$$

Sample without replacement, positive first from $B_{M,1}$ then $B_{E,\varnothing}$; negative first from $B_{M,0}$ then $B_{H,\varnothing}$. Compare candidates on the same union of required/positive/negative items. Strict improvement accepts and updates:

$$
\alpha_{t+1}=\alpha_t+\beta\mathbf1[P_{\mathrm{new}}\succ P_{\mathrm{curr}}].
$$

Alpha is not additionally clipped to one; Eq.10 clamps the quota. Cached parent outcomes are reused, but missing parent cells and all new-candidate cells require evaluation. N counts items, not necessarily new calls. The implementation paragraph calls the per-iteration 100 budget T, whereas Algorithm 1 uses N; the API calls it `budget_items`.

### Reported results

Fixed Table 1 reports three-task average accuracy, not local measurements:

| Model | Initial | APEX | Absolute gain |
| --- | ---: | ---: | ---: |
| Gemini 2.5 Flash | 49.3% | 60.5% | 11.2 percentage points |
| Gemma 3 27B | 41.2% | 48.0% | 6.8 percentage points |

Gemini IFBench accuracy is 52.3±1.4% for APEX and 41.2±0.9% for GEPA. Hard-only sampling reaches 30.3% in Table 3: harder does not mean more informative. No production A/B is reported. Token cost, evaluation-call counts and sample budgets are different quantities. Exact total cost and a complete reproducible seed list are not supplied.

## Local scope

### Protocol and mapping

`SparseHistory` contains unique prompt identifiers, an ordered lineage, development-item IDs and binary observed scores/None. It contains no queries, reference answers, hidden complete score table or test data. External evaluators must apply the paper's perfect-score-only binarization; the numeric kernel rejects 0.5 rather than guessing its meaning. Incremental evaluations fill the existing parent row and append one new candidate row, avoiding duplicate historical copies of cached scores.

`stratify` implements Algorithm 2/Eqs.6-7; `sample_mutation` implements Eq.8 and usage reset; `plan_selection` implements quotas, priorities and cache requests; `accept_results` implements paired comparison, cache completion, history update and Eq.9. Callers must supply explicit $\rho_{\mathrm{mix}},\rho_{\mathrm{all}}$: v1 does not specify sparse-row denominators. Missing values are not treated as failures or inferred from an unobserved oracle table.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.apex_prompt import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov29_apex_prompt.py -q
```

### Controls and unspecified cases

Fifty-two contract cases passed on synthetic supplied scores: valid-outcome lookback, nine buckets, Mixed priority, exhausted usage reset, Easy/Hard-unknown fallback within signed pools, cache reuse, exact cell accounting, strict/tied comparison, alpha update, extra/missing-result rejection, numeric overflow and the uniform diagnostic-return contract. Three seeds only permute within-bucket samples on one score-table control, not three model experiments or accuracy/cost improvements.

At frozen source `f3318a8a1c801103a16138d460e80adee0558a32`, both APEX and HFE ran CPU seeds 42/43/44 with all checks true. **The two components across three seeds took approximately 0.0087 seconds in total**: not APEX-only time, prompt optimization, LLM inference or capability evidence. See [formal APEX component metrics](metrics/component-cpu-seeds42-44.json) and the [raw uniform run](../../research-audits/nov29-latest/raw-cpu.json).

Reject rather than invent heuristics for unseen items (normally excluded by initial full evaluation), required Mixed-unknown items exceeding N, insufficient signed pools, insufficient global call budget, or a nonempty unused failure pool smaller than m. Reset only after full exhaustion, without an invented partial-batch cycle rule. No observed failures means no fabricated mutation data. Input contracts cannot prove evaluator reliability or observation authenticity.

### Same-topic comparison and limits

Actually reviewed peers: [CROP](../2604.14214-crop/README.md) changes accuracy/length feedback and the prompt objective; [EvalAlloc](../2610.37276-evalalloc/README.md) fits a fixed item reference and allocates/calibrates evaluation. APEX changes **which data are selected**, without a response model or length penalty. APO/GEPA are external paper baselines, not falsely claimed existing local implementations. These partial components do not support a unified local capability ranking.

### Full-experiment cost decision

Section 5 uses 5,000 evaluation calls per optimization, three tasks, two target/meta models, APO/GEPA/initial baselines, repeated runs and ablations; critique/mutation calls, Gemma 3 27B inference, Gemini 2.5 Flash and FACTS multi-stage judges add work. Development/test sizes are 500/294 for IFBench, 700/300 for SimpleQA Verified and 660/200 for FACTS. Lookback 5, mutation batch 5, per-iteration 100 items, initial anchor 0.2 and successful increment 0.03 are paper configurations, not local tuning.

The full campaign is clearly expensive for one A100 or A30, or a Mac. Exact aggregate runtime, API price and seed count are unreported, so no precise cost is invented. **Not reproduced for high cost, review DONE**, `not_reproduced_high_cost`: no weights/data downloads, paid API, expensive probes or automatic retry. The CPU kernel needs no GPU receipt. No LLM generation, real benchmark evaluation, complete optimization controller, capability improvement or executable Evolve integration is claimed.
