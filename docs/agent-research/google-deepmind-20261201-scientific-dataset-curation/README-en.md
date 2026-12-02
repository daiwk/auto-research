<!-- source-sha256: e8364c36113aed810d752333242bb40247e0b83c840cd8b134b02bd339727cc1 -->
<!-- translation-status: reviewed -->

# Accurate Scientific Dataset Curation with Gemini: traceability is not extraction correctness

[简体中文](README.md)

> Review only, `deferred_high_cost`. High cost: not reproduced; review DONE. No local extraction agent, scorer or executable operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Official report](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf); [official announcement](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) |
| Authors and institutions | First author Lindsay Willmore, Google DeepMind; collaborators at Google, Sabaragamuwa University of Sri Lanka and University of Nottingham, verified on the fixed PDF first page |
| Original date and precision | Report cover and official announcement: 2026-12-01, day precision. Exact first-publication UTC unverified; no arXiv identifier is invented |
| Author code | The [general Science skills repository](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce) is public; latest observed commit is November10. The checked pinned `skills/dataset-curator/SKILL.md` path returned404. This report's complete implementation was not verified |
| Local key | `scientific-dataset-curation`; no Adapter or operator |
| Local code directory | None; this directory contains research material, the original figure and a terminal cost review |

## Original paper summary

### Background and changes

Scientific data spans prose, page-breaking tables and supplementary workbooks. Dataset Curator agrees on scope and a JSON schema with the researcher, retrieves full texts and supplements, dispatches bounded extraction waves, and pairs normalized values with source text and coordinates. Real LLM reading and judgment are central; this is not a deterministic CSV parser.

~~~mermaid
flowchart LR
 Q[Scope and human-approved schema] --> R[Full texts and supplements]
 R --> A[Real LLM extraction waves]
 A --> D[Normalized fields plus verbatim sources]
 D --> P[Deterministic provenance localization]
 P --> V[Interactive inspection and export]
~~~

### Mechanism and scoring limits

Section2.1 links normalized values, verbatim quotes and page/row/bounding-box coordinates. Full localization is automatic for interactive tasks with at most10 documents and100 pages; larger batches default to lightweight page-level provenance, with full verification opt-in. Finding text does not establish the intended experimental condition or scientific meaning.

Section2.2 and AppendixA/Table3 specify12 schemas and graded fields, generally using one-to-one record matching F1. Plant NLR uses normalized set F1; DeNovo false/0 rows are excluded. General numeric tolerances, normalization and matching rules are not fully expanded in the reviewed report, so no invented fuzzy scorer is presented as the author protocol.

### Paper results

The12 expert-curated benchmarks contain1,036 open-access papers and56,714 GT records. Batch Carbon/Fable mean F1 is about0.65–0.68, Neon0.61–0.63. These are author model/platform results, not production randomized A/B. Without the skill, Neon and Astra each omit one safety-refused benchmark and average11, versus12 for all skill-enabled bars and other models. Different denominators prevent a pure skill-effect interpretation.

<!-- paper-figure:start -->
### Original paper figure

[![Original Dataset Curator Figure 1](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=2)

Image from the [original paper](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=2); copyright remains with its authors. Original figure and complete caption visually checked, not redrawn. [Provenance, crop and SHA](assets/provenance.json). Not a local extraction system.
<!-- paper-figure:end -->

## Local reproduction

### Review boundaries

Reviewed the first page, Sections2–3 and AppendicesA/B for protocol and cost. No Antigravity run, paid API, benchmark/model download, scientific extraction or local scoring result. Schema checks, quote occurrence and sample table forward-fill do not replace the defining LLM path and original scoring rules; no cheap stand-in operator is created.

### Same-topic comparison

Reviewed [MultiVerse](../2611.37957-multiverse-scoring/README-en.md) in evaluation-and-reliability: its request success is a conjunction of complete applicable verifiers, whereas this report uses field/record matching F1. Both require missingness and denominators, but complete-case success is not record F1, and an11-benchmark average does not represent all12.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Section3.2 reports Neon USD0.22–0.38/paper and Carbon USD1.05–1.19. Multiplying the skill-enabled batch figures USD0.38/1.05 by1,036 gives aboutUSD393.68/1,087.80 for one arm, an estimate rather than a local measurement. Other models, single/batch modes, skill controls, harness, containers, scoring and human verification add cost. One A100/A30 or a Mac does not remove API fees. No full-campaign retry or Evolve integration.
