<!-- source-sha256: bd611dd92dca31b1095727046ea3758a5e0bc26e2a37ca7539d426dc1ed1de06 -->
<!-- translation-status: reviewed -->

# AnyContrast: Contrastive objectives that follow task structure

[简体中文](README.md)

> The CPU L1 component computes forward contrastive objectives and CoSENT ranking loss on fixed embeddings. The complete experiments were not reproduced because of cost. Review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv:2612.11604v1](https://arxiv.org/abs/2612.11604v1) · [Fixed full text](https://arxiv.org/html/2612.11604v1) |
| Company / author affiliation | First author Xuanming Cui is at the University of Central Florida and did this work at Meta. Seven coauthors list AI at Meta. |
| First public date | **2026-12-07 18:10:42 UTC**, the arXiv v1 submission. The cs.AI announcement is dated **2026-12-08**. |
| Author source code | As of 2026-12-11, no author-released source code or model weights were found in fixed v1 or in same-name GitHub and Hugging Face searches. |
| Local adapter / stable key | `adapter: null`. The stable key is `anycontrast` (CPU L1). |
| Local reproduction code directory | `src/auto_research/foundation_models/anycontrast_objectives.py`. |

## Paper summary

### Motivation and main changes

AnyContrast uses a sparse MoE encoder to embed queries and candidates independently as unit vectors. Open-corpus retrieval ranks corpus items, classification compares labels, and a decision with listed options ranks those options. Each training batch comes from a single task. Its supervision determines which items enter the softmax denominator. The authors also sample instructions from a pool and include the listed options in choice queries. [Section 3 and Figure 2](https://arxiv.org/html/2612.11604v1#S3)

~~~mermaid
flowchart LR
    B[Normalized embeddings from one task] --> T{Supervision}
    T --> D[Open retrieval: filter batch targets and explicit negatives]
    T --> Y[Classification: pick the first example of each other class]
    T --> A[Listed choices: keep only this query's options]
    D --> I[Compute InfoNCE and applicable weights]
    Y --> I
    A --> I
    T --> C[Graded similarity: compare strictly ordered pairs]
    C --> S[Compute CoSENT]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![AnyContrast original paper Figure 3](assets/paper-figure-01.png)](https://arxiv.org/html/2612.11604v1#S3.F3)

Image from the [original paper](https://arxiv.org/html/2612.11604v1#S3.F3). Copyright remains with the authors. Figure 3 compares the softmax denominators for open-corpus retrieval and listed options. [Source SVG and PNG fingerprints](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

Let $s_g$ be the task-group scale, $C_i$ the retained in-batch target indices, and $O_i$ the retained explicit negative indices. Equations 3–4 keep the row's own positive $t_i$ in $C_i$ and compute

$$
\ell_i^{q\to t}=\log\left(\sum_{j\in C_i} e^{s_g (q_i^\top t_j-q_i^\top t_i)}
+\sum_{k\in O_i}e^{s_g(q_i^\top n_{ik}-q_i^\top t_i)}\right).
$$

The open pool $D$ filters candidates using Eq. 5 and the task configuration in Appendix B. It deduplicates target IDs and can exclude likely false negatives whose cosine score exceeds the positive by more than 0.1. Recurring-query tasks use normalized query IDs. Near-duplicate masking uses target or query cosine similarities from step 1,000, capped at 16 exclusions per row. Explicit negatives marked wrong by the dataset are exempt from the margin and near-duplicate rules. Pool $Y$ keeps the first representative of each other class. Pool $A$ keeps the current query's distractors and one correct option. Equation 9 bounds the scale between 25 and 100 with an initial value of 50. Equation 10 computes focal weights from positive probabilities and uses equal weights in the listed-options pool.

The graded objective uses Eq. 7. For each pair with $r_a<r_b$, it exponentiates the score difference $s_a-s_b$ divided by 0.05. It sums the exponentials, applies $\log(1+\cdot)$, and multiplies by 0.8. Equal grades create no ranking constraint. [Section 3.2 and Appendix B](https://arxiv.org/html/2612.11604v1#A2)

### Offline and online results

The authors report 78.17 for AnyContrast-A3B across 78 MMEB-V2 tasks. The same table lists a self-reported 77.94 for WeMM-Emb-2B. On its video retrieval subset, AnyContrast scored 60.29 and WeMM 63.41. Table 5 scores decision accuracy over listed options. Table 7 ablates training components using a separate 2B model. The paper reports no production online A/B test. [Tables 2, 5, and 7](https://arxiv.org/html/2612.11604v1#S5)

## Local reproduction

### Data protocol and code mapping

forward_objective accepts unit embeddings for one task, item IDs and optional row-specific negatives. For open retrieval it can also take normalized query IDs, task thresholds and the training step. It returns kept batch and explicit indices, row losses and weights. cosent_loss takes precomputed pairwise cosine scores and grades. Both functions receive fixed arrays. The diagnostic uses small synthetic embeddings. The paper gives no ranking rule for the 16-item near-duplicate cap. The local cap uses batch order followed by explicit candidate order.

### Results, negative controls, and scope

Disabling the margin admits a high-scoring mined negative and raises its row loss. Other checks cover one representative per other class, removal of a duplicate correct option, and an increased CoSENT loss when the grade order is reversed. The fixed-embedding component evaluates the focal weights numerically. Training-time stop-gradient, the reverse symmetric term, auxiliary losses, mining, instruction sampling and MoE training are outside the component scope. [CPU results for seeds 42–44](metrics/component-cpu-seeds42-44.json).

### Related work and comparison boundaries

[Omni-Embed-Mini](../2610.02148-omni-embed-mini/README-en.md) uses a frozen text backbone to form dense description targets and a cosine objective to align media vectors. AnyContrast supervises rankings over task-specific candidate sets. The two tests can check media-to-teacher alignment and candidate eligibility independently. Fixed-embedding diagnostics provide no cross-modal leaderboard evidence.

### Complete experiments and cost decision

Appendix A lists a Qwen3.5-35B-A3B backbone with about 35.95B total, 3.1B active and 3.79B trainable parameters. Training used 64 H200s across eight nodes for 74,559 steps, a single-task global batch size of 512, and 38.17M samples across 361 training tasks. The paper gives no elapsed training time. The local CPU budget covers small-array objective calculations. The full training and evaluation suite was deferred for cost. **Review DONE.** [Appendices A and F](https://arxiv.org/html/2612.11604v1#A1)
