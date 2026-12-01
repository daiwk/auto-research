<!-- source: system-one/2611.41084-jev-gr/README.md -->
<!-- source-sha256: e39c51d7bb3501614747ca30500a91591b2979bb89ed2f68c6468251dd9b8362 -->
<!-- translation-status: reviewed -->

# Jev-GR: Autoregressive Semantic ID Prediction with a Decision LLM for Generative Recommendation

[简体中文](README.md)

> L1 CPU mechanism component, not a full-model capability reproduction or Evolve promotion.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2611.41084v1](https://arxiv.org/abs/2611.41084v1) |
| First-author institution/company/university | Jingyu Li, Tianjin University; other affiliations are on the first page |
| Original publication | 2026-11-30T12:48:11Z (arXiv v1); announcement not verified in this capture |
| Author code | No verified method-specific repository found in fixed v1/arXiv and this bounded author-code search; this does not establish that none was ever released. |
| Adapter | No full adapter; CPU component `jev-gr` |
| Local code | [`src/auto_research/foundation_models/jev_gr.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/foundation_models/jev_gr.py) |

## Original paper summary

### Motivation and changes

Jev-GR adapts a decision model to generate catalog semantic IDs under structural constraints. Although the application is recommendation, the authors are academic and fixed v1 contains no production A/B. It is admitted as a System One/JEV decision-model application, not an industrial-evidence exception or a production-lift comparison.

### Core equations

Let C(p) be the legal children of a trie prefix and F_i the number of positions with more than one legal child:

$$
L=\frac1B\sum_i\frac{-\sum_t\log P(y_{i,t}|p_{i,t})}{\max(1,F_i)}.
$$

A singleton has conditional probability1 and log probability0. Normalize per example before the batch mean, not globally over every branching token. Decoding softmaxes all legal children first, then removes fully seen subtrees while retaining cumulative log probabilities. Renormalizing after filtering can reorder unseen items.

If any semantic code collides, append a suffix to every item path, including deterministic suffixes for noncolliding items, preserving uniform depth. Extending only collided groups is incorrect.

### Paper offline results

Section5.2/Table1 reports Industrial Recall@20 .0893 (SASRec .0721) and Tools .0453 (TIGER .0349). These are author offline results, not local measurements, production A/B or evidence that we loaded the2B model. No online deployment is reported or invented.

## Local reproduction

### Data protocol and code mapping

`Catalog` validates equal-depth integer semantic codes and handles collisions explicitly. `Catalog.beam` takes caller-supplied prefix logits and normalizes legally before seen filtering. `fork_loss` executes Eq9 and rejects nonzero singleton log probabilities. The CPU diagnostic uses three items and explicit teaching logits with actual loss backward. Codes, representations and scores are not pretrained-model outputs.

### Results and negative controls

Independent controls compare full leaf probabilities against constrained beam across seen sets, ensuring filtering does not renormalize unseen probabilities. Tests also cover uniform suffixes, per-example fork normalization and large equal-logit numerical stability. No text encoder, RQ-kmeans, OpenJev forward, LoRA training, full catalog evaluation or Evolve promotion is supplied. Passing L1 kernels is not recommendation capability evidence.

<!-- paper-figure:start -->
### Original paper figure

[![Original jev-gr Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41084v1)

The complete figure, legend and caption were visually checked. [Extraction coordinates, license and SHA](assets/provenance.json). Copyright remains with the authors.
Image from the [original paper](https://arxiv.org/abs/2611.41084v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

## Execution, cost and reproduction limits

Sections5.1/5.5 use Qwen3.5-2B text embeddings, OpenJev2B and LoRA r8/alpha16. Single-RTX4090 training takes64.1/106.5 minutes; tests about2h32m/4h29m, before multiple ablations and preprocessing. Full experiments are high-cost and not reproduced, review DONE; no download or probe run.

The [frozen execution preflight](../../research-audits/dec01-latest/preflight.json) downloads no models, trains no full network and calls no API. CPU seeds42/43/44 check only mechanisms. [Structured three-seed metrics](metrics/component-cpu-seeds42-44.json) bind frozen source and raw evidence; they are not a capability leaderboard.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.jev_gr import diagnostic; print(diagnostic(42, device="cpu"))'
```
