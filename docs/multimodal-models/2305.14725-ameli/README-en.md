<!-- source-sha256: 4d0dcf826b9e8c04c0715f4e7b40c20d18c07159a976280a09c49b3446253988 -->
# AMELI: retrieving candidates, then disambiguating with attributes

[简体中文](README.md)

> `review_only`. Current v3 review of a 2023 paper, not a new November 2026 first publication. Full experiments are not reproduced for cost, review DONE. No local scorer, metrics or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [AMELI](https://arxiv.org/abs/2305.14725v3); [fixed v3](https://arxiv.org/html/2305.14725v3) |
| Institutions | First author Barry Menglong Yao: Virginia Tech; Yu Chen, Qifan Wang and Licheng Yu: Meta AI, verified from PDF symbols rather than misaligned HTML email fields |
| Original / revision | 2023-05-24 05:01:48 UTC; v3: 2026-11-29 10:11:59 UTC; EACL 2024. No complete v2→v3 diff is claimed |
| Author code | [Original link](https://github.com/VT-NLP/Ameli) redirects to [PLUM-Lab/Ameli](https://github.com/PLUM-Lab/Ameli), with retrieval/attribute/disambiguation source. README declares Apache-2.0 code and CC-BY-4.0 data; not run |
| Local adapter / key | `adapter: null`; `ameli`; no operator |
| Local reproduction code | None created; review only |

## Original paper summary

### Background and changes

Closely related products differ in color, memory or capacity. SBERT/CLIP first retrieve entities from a multimodal product KB. DeBERTa compares attributes/descriptions against review text; residual visual adaptation and retrieval scores complete disambiguation. OCR, string matching, ChatGPT and GPT-2 provide attributes, not replacements for the trained NLI/vision core.

```mermaid
flowchart LR
 R[Review text and images] --> C[SBERT and CLIP retrieval]
 K[KB and attributes] --> C
 C --> A[System attribute extraction]
 A --> N[DeBERTa NLI]
 A --> V[Residual visual adaptation]
 N --> F[Dev-selected score fusion]
 V --> F
 C --> F
```

<!-- paper-figure:start -->
### Original paper figure

[![AMELI Figure 3](assets/paper-figure-01.png)](https://arxiv.org/pdf/2305.14725v3#page=6)

Fixed v3 page 6, complete original figure/caption, visually checked; author copyright, [provenance](assets/provenance.json). Gold training supervision does not authorize test actors to read hidden labels.
Image from the [original paper](https://arxiv.org/abs/2305.14725v3); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

Visual retrieval uses the maximum cosine over review/entity image pairs, then combines text and image retrieval. DeBERTa pair encodings of attributes/descriptions feed an MLP. Final Eq.15 is $s=\lambda_1s^t+\lambda_2s^v+(1-\lambda_1-\lambda_2)s^R$, with weights selected on Dev only. System Attributes are extracted; training/dev Gold Attributes use the gold entity for cleaning, while test Gold Attributes are manually annotated oracle inputs, not deployable features.

### Paper results

Table 3 multimodal Recall@10/100 is 85.84%/95.11%. Table 4 end-to-end F1 is 51.51%; disambiguation F1 conditional on gold retrieval is 60.22%. Gold-Attribute results 62.82%/73.57% are oracle analyses. Human 74.0% comes from a small two-annotator sample, not a full-test matched-budget comparison. No production A/B test; e-commerce motivation is not deployment evidence.

## Local review

### Data and code contract

Only paper and README inspection. No images, ChatGPT calls, trained DeBERTa/CLIP or checkpoints; no lexical heuristic substituted for multimodal disambiguation and no local scores.

### Related mechanisms

[CLIP](../../reproductions/2103.00020-clip/README.md) learns transferable representations. AMELI adds task adaptation and attribute evidence after retrieval; global similarity need not distinguish 16GB from 32GB. A perfect disambiguator cannot recover an entity omitted from candidates.

### Full experiment and cost

Appendix J reports one retrieval run at 1 A40 ×10 hours and one disambiguation run at 4 A40 ×7 hours, plus a 6-learning-rate ×5-batch-size search, extraction and baselines. Data includes 16735 mentions/30472 review images and 34690 entities/177873 product images/798216 attributes. The full campaign exceeds the bounded one-A100/A30-or-Mac scope: terminal `not_reproduced_high_cost`, review DONE, no automatic retry. This does not assert every small inference subset is infeasible or provide local runtime measurements.

### Sources

PDF SHA256: `b3e88862fce2d74d534182c3803e9311d1475c206258df2a4c700b9ea6dde145`. Read §§3–5, Appendices J/K and official submission history; PDF title-page affiliation symbols resolve HTML email misalignment.
