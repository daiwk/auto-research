<!-- source-sha256: 11c63552363630c194be61c2d9db29dc2fe613b43bbbfc18252e80aaa05c5118 -->
<!-- translation-status: reviewed -->

# Checking Scientific Citations with Antigravity: locating source text is not entailment

[简体中文](README.md)

> CPU L0 interface only: retrieval eligibility for externally verified references and1-based verbatim evidence. No citation-truth decision, NLI, agent capability or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Official report](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf); [December1 announcement](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) |
| Authors and institution | First author Johannes Welbl, equal contribution with Taylan Cemgil; all five authors are Google DeepMind, verified on the fixed PDF first page |
| Original dates and precision | Report cover: 2026-11-30. Verified official announcement: 2026-12-01, both day precision. Earlier public availability and exact UTC unverified; no arXiv ID or first-online timestamp inferred from the cover |
| Author code | The [general Science skills repository](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce) is public, but the pinned checked `skills/citation-checker/SKILL.md` path returned404. Method-specific runnable source was not verified; platform availability is not full code release |
| Local key | `citation-antigravity`, L0; no full Adapter |
| Local code | [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research), module `citation_antigravity.py` |

## Original paper summary

### Background and changes

Bibliographic existence, attribution scope and source entailment are distinct. The system separates extraction, CrossRef/OpenAlex/web matching, full-text retrieval, coordinate-tagged NLI, deterministic provenance and interactive inspection. Benign metadata discrepancies can receive LLM reconsideration. No fuzzy or regex replacement for semantic stages is implemented locally.

~~~mermaid
flowchart LR
 E[Reference and claim extraction] --> M[Real retrieval and metadata checks]
 M --> G[Verified paper and checkable claim gate]
 G --> R[Full text and hierarchical index]
 R --> N[Real NLI]
 N --> Q[Resolve coordinates to exact quotes]
 Q --> V[Validation and human inspection]
~~~

### Separable interfaces

Pages5–6 admit only paper references with supplied CORRECT or MINOR_INCONSISTENCY status and at least one claim that is both unambiguously attributed and directly verifiable. Zero checkable claims bypass retrieval/NLI. Flags on different claims cannot combine into eligibility. `eligible_for_fulltext` consumes external verified status rather than deciding it.

Source text is indexed section→paragraph→sentence with1-based coordinates, excluding the cited work's own bibliography. NLI returns sentence triples or paragraph pairs; quotes are resolved from the index rather than freely written by a model. `build_evidence_index/resolve/validate_quote` consume already segmented text, preserve paragraph whitespace and require ordered verbatim sentence spans. They do not implement PDF segmentation or entailment.

### Paper results

Reference checking runs five times on17 papers and969 references. Argon reports precision90.2%±0.7%, recall70.1%±1.8% and F1 78.9%±1.0%. ACI annotates200 citations/402 points (265 unambiguous,137 ambiguous). ACV on200 examples reports Carbon precision95.1%, recall76.2%, F1 84.6%. Different tasks and populations are not pooled; no production A/B or local semantic accuracy is claimed.

<!-- paper-figure:start -->
### Original paper figure

[![Original Citation Checker Figure 2](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=5)

Image from the [original paper](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=5); copyright remains with its authors. Complete original figure and caption visually checked. [Crop and SHA](assets/provenance.json). Local scope covers only the gate and source-resolution interfaces.
<!-- paper-figure:end -->

## Local reproduction

### Inputs and code mapping

`ClaimFlags` rejects implicit truthiness. `Paragraph/Section` preserve explicit source text, removing bibliography before indexing. Reference verification, attribution and support verdicts remain external; no fake NLI or evaluated actor is supplied. A quote must equal the entire indexed sentence/paragraph, not merely contain it or approximate a join.

### Evidence and controls

The47 joint component unit tests cover gates, invalid coordinates, whitespace, fake quotes and statistical kernels. After freezing commit `10f3c04cd829b4a66bb3ad41b814a99a21822757`, CPU seeds42/43/44 passed interface checks. These seeds are not independent model training. See [structured L0 evidence](metrics/component-cpu-seeds42-44.json). No component-specific timing or capability gain; CUDA/MPS is rejected.

### Same-topic comparison

Reviewed [AlphaProof Code](../alphaproof-code/README-en.md): its Lean kernel, approved specifications and transitive-dependency checks form a formal-proof contract. Quote resolution only preserves text at supplied coordinates; it does not prove that a claim follows. Schema validity, source occurrence and verified security properties are not interchangeable.

### Full-campaign cost

**High cost: not reproduced; review DONE.** The full path includes17 manuscripts×5 audits, cascading checks and LLM reconsideration for969 citations,200 ACI/200 ACV annotations and closed Gemini models. Complete dollar/runtime totals are not disclosed or invented. One A100/A30 or a Mac does not supply the models, semantic judges and harness. No API, corpus/model download, automatic retry or Evolve integration.
