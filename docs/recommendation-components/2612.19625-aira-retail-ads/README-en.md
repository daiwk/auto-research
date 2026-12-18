# Google AIRA: offline prompt refinement and online title selection

<!-- source-sha256: 9f9a23ee0e67019c1c0cf88a32a89369a02430193c0504ad72cddf378aa21cb8 -->

[简体中文](README.md)

> CPU L1: blind win-rate circuit breaking and the disclosed pCTR/pLPE scoring arms. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.19625v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.19625v1) · [HTML full text](https://arxiv.org/html/2612.19625v1) |
| Company / institution | First author Pradyumna Narayana, Google. Institutions: Google |
| First public date | **2026-12-12 04:09:54 UTC**, arXiv v1; bulletin 2026-12-15 |
| Author source code | No method-specific public author source located in the fixed manuscript or bounded repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `aira-retail-ads`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/aira_retail_ads.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Ad titles should match the query, but live LLM generation increases auction latency. AIRA moves multi-agent prompt debate (MAD), oracle distillation and PASS precomputation offline, then rescores retrieved candidates and merchant titles against the live query. MAD accepts prompt changes using blind evaluation and shifts from local edits to structural rewrites on stagnation.

~~~mermaid
flowchart LR
    A["Catalog and historical queries"] --> B["MAD candidates and blind evaluation"]
    B["MAD candidates and blind evaluation"] --> C["Oracle content integrity"]
    C["Oracle content integrity"] --> D["PASS precomputed shortlist"]
    D["PASS precomputed shortlist"] --> E["Live title scoring and auction"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.19625v1#page=3), PDF page 3, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
E_{\rm rel}=\frac{\widehat{\rm CTR}-\rm CTR}{\widehat{\rm CTR}},\qquad
s_0=p_{\rm CTR},\quad s_1=p_{\rm CTR}+p_{\rm LPE},\quad s_2=p_{\rm CTR}p_{\rm LPE}.
$$

Section 4 retains prompt and blind-evaluation history, rolls back candidates that fail to improve the side-by-side win rate and requests a structural rewrite after three consecutive misses. Section 7, Eq. (2) defines winner-relative calibration error. Table 5 discloses the pCTR control, additive and multiplicative families. The nonlinear and deployed pool-relative pLPE-aware transformations, weights and commercial rankings are withheld.

### Evaluation in the paper

The frozen offline comparison reports twice the predicted-CTR lift and 97.5% fewer catalog accelerator-hours for one smaller generation path versus four larger paths. Section 7.1, Figure 2(B) randomizes inventory expansion with serving and scoring fixed; among generated-title winners the normalized calibration error grows from 1.0 to 2.0 (+100%, jointly changing count and composition). Figure 2(A)'s 2.9× ratio is observational. The five-arm randomized experiment in Table 5 reports fewer short clicks and near-zero pCTR selection bias for the deployed rule; exact commercial magnitudes and allocations are undisclosed.

## Local reproduction

### Input contract and code mapping

`PromptState` and `observe_prompt` retain the incumbent ID and an externally supplied blind win rate, accepting strict improvement. The three-miss event requests structural rewriting; this implementation consumes the counter when emitting the event. `public_title_scores` returns three disclosed scoring families on supplied predicted probabilities. Title generation, blind judging, PASS serving and the proprietary deployed transformation are outside the local component.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.aira_retail_ads import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

Three seeds use a miss, tie, miss, improvement and another miss to verify circuit breaking at the third miss, rollback and reset on success. Two prediction vectors verify a ranking reversal between pCTR-only and the product/additive arms. Prompt states and prediction values are constructed inputs. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Sections 3–7 involve millions of products, billions of historical query-product pairs and impressions, up to 20 prompt-refinement rounds, model judging and private scoring/auction services. The paper reports relative compute and live randomized contrasts; absolute resources for a complete rerun are undisclosed. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Taobao PG shares the feature, preprocessing and token-compression protocol across training and serving. AIRA evaluates display-title assets offline, admits prompt changes using blind comparison and selects an asset online. The two prompt systems change and validate different objects. [Related paper](../../reproductions/2607.11326-prompt-generation/README-en.md).
