# Yuanbao Search: query-specific document and set utility

<!-- source-sha256: 4149df76341f92dfa111c2f174c64fcba805d5c977cbe839373713fc1193d298 -->

[简体中文](README.md)

> CPU L1: explicit subcriterion coverage, freshness/authority adjustment, quality veto and set conflict/redundancy penalties. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.29115v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.29115v1) · [HTML full text](https://arxiv.org/html/2612.29115v1) |
| Company / institution | First author Yu Lu, Tencent Inc.. Institutions: Tencent Inc.; Wuhan University |
| First public date | **2026-12-17 16:47:51 UTC**, arXiv v1; bulletin 2026-12-18 |
| Author source code | No method-specific public author source located in the fixed manuscript or bounded repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `yuanbao-utility`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/yuanbao_utility.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Search results for answering agents need concrete usable evidence. Independent relevance scores struggle with complementarity and contradiction. The newer Yuanbao Search paper splits a query into weighted main criteria and individually checkable subcriteria, labels documents and sets, then trains retrieval, a FineGist ranker and Gist Selector.

~~~mermaid
flowchart LR
    A["Query rubric and checkable subcriteria"] --> B["Document coverage, authority and freshness"]
    B["Document coverage, authority and freshness"] --> C["Union of qualified set evidence"]
    C["Union of qualified set evidence"] --> D["Conflict and redundancy counts"]
    D["Conflict and redundancy counts"] --> E["Essential-criterion cap and utility"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.29115v1#page=5), PDF page 5, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\omega_{ik}=\omega_i/K_i,\quad C=\sum_{ik}\omega_{ik}s_{ik},\quad
s_{fresh}=\max(0,1-a/(2\tau_q)),\quad
U_d=v_{qual}\operatorname{clip}(\widetilde C[1-\rho_q(1-s_{fresh})]+b_{auth},0,1).
$$

$$
C^+=\sum_{ik}\omega_{ik}[D^+_{ik}\cap S\ne\emptyset],\quad
P_{con}=\lambda_{con}\sum_{ik}|X_{ik}\cap S|,\quad
P_{red}=\lambda_{red}\sum_{ik}\max(0,|D_{ik}\cap S|-1).
$$

$$
U_{net}=\operatorname{clip}(C^+-P_{con}-P_{red},0,1),\qquad
U_S=\begin{cases}\min(U_{net},\kappa)&\text{missing essential evidence}\\U_{net}&\text{otherwise}.\end{cases}
$$

Sections 3.1.2–3.1.3, Eqs. (1)–(9): missing every subcriterion of an essential main criterion caps document coverage at kappa, and the authority threshold exceeds that cap. Freshness falls to 0.5 at tau days and zero at twice tau; a quality veto zeroes utility. The set credits each subcriterion once for evidence meeting specified quality, authority and freshness requirements, counts contradictions from all selected contradictors and counts duplicate raw matches beyond the first. Net utility is clipped before the set's essential-evidence cap.

### Evaluation in the paper

Fixed v1 Section 5.2, Table 2 reports 5% of actual Yuanbao Search production traffic for 14 days. Adding utility-aligned retrieval/ranking/selection independently improves agent-answer GSB by 1.92%/4.89%/6.85%, each with p<0.05. The full pipeline lifts 11.30%, below the sum of 13.66%. The results are attributed to this separate arXiv identity 2612.29115.

## Local reproduction

### Input contract and code mapping

`Rubric` receives positive normalized main weights, subcriterion counts, essential indices, authority/freshness requirements and explicit thresholds. `DocumentEvidence` carries a unique ID, Boolean matches and contradictions, source bonus, evidence age and a quality verdict. `document_utility` and `set_utility` implement Eqs. (1)–(9), rejecting duplicate selected IDs. An unknown date requires an explicit conservative assumed age from the caller; semantic annotation and corroborated-value judgments are external.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.yuanbao_utility import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

For three seeds the constructed price/additional-information scenario caps a document missing the essential item at 0.25 and zero authority bonus. Two qualified complementary documents score one together; adding an unqualified duplicate that contradicts another criterion reduces utility to 0.75. Tests cover half life, quality veto and duplicate IDs. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Sections 3–5 use real search traffic, query-specific rubric creation, multiple teachers/LLMs, a 4B FineGist ranker and Gist Selector. Held-out retrieval pools include 470K and 3.8M query-document pairs, plus two weeks of live traffic. The fixed paper does not link a verified complete dedicated implementation. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

The separate November 17 Yuanbao Rubric Alignment paper (2611.22503v1) describes rubric-derived retrieval/ranking and positive GRPO with reward-gap distillation. This newer manuscript specifies document age, authority, veto and detailed per-subcriterion set penalties. Both use rubrics, but the earlier local kernel covers a different set reward and post-training objective. [Related paper](../2611.22503-yuanbao-rubric/README-en.md).
