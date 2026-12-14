# NetEase Cloud Music OneModel field-isolated GRPO

<!-- source-sha256: 59c4cd1d8775091a6d73872851b3257a89d6a2230584732af3c6ce21f9285165 -->

[简体中文](README.md)

> The CPU L1 component evaluates rewards, group advantages and a field-isolated objective on supplied retrieval sets and token scores. Full training and production comparisons exceed the local budget. Cost review is closed.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Fixed v1](https://arxiv.org/abs/2612.16518v1) · [Full text](https://arxiv.org/html/2612.16518v1) |
| Company / institution | First author Huiyun Liu lists NetEase Cloud Music. The coauthors also list Zhengzhou University |
| First public date | **2026-12-10 10:43:07 UTC**, arXiv v1, announced in cs.IR on December 11 |
| Author source code | No public implementation found in fixed v1 or targeted title and author repository searches as of 2026-12-14 |
| Local adapter / key | `adapter: null`, `music-onemodel`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/music_onemodel_grpo.py` · `tests/test_dec14_music_onemodel.py` |

## Original paper

### Background and main change

NetEase Cloud Music uses one 4B model for Main Search keywords and MusicMind natural language. After aligning schemas and inputs and adapting the model to music, the authors optimize generated expansion paths with retrieval and consumption feedback. A token mask applies policy and KL terms to the expansion field. A guard compares canonical core fields against the frozen SFT prediction and penalizes favorable retrieval scores obtained after core drift.

~~~mermaid
flowchart LR
    A[Rollouts from one query] --> B[Union of results from the first five paths]
    B --> C[Consumption credit and retrieval penalties]
    A --> D[Copy penalty over all paths]
    A --> E[Canonical core check against frozen SFT]
    C --> F[Compute advantages over eligible rollouts]
    D --> F
    E --> F
    F --> G[Apply clipped objective and KL to expansion tokens]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v1 Figure 1, training stages and field isolation](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.16518v1#page=3)

Figure 1 is from the [original paper](https://arxiv.org/pdf/2612.16518v1#page=3). Copyright belongs to the authors. The crop preserves the full figure. The original caption is on page 3. [Source fingerprints](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equation (5) divides each consumption count by the highest count for that query. For a schema-valid rollout with a nonempty deduplicated union $U$ of the first five retrieval paths, let $C$ be consumed tracks and $B$ the frozen SFT core-only results. Equation (6), with the reported coefficients, gives:

$$
R=\sum_{s\in U\cap C} w_s-0.1\frac{|U\cap B|}{|U|}
-\left(1-\frac{|U\cap C|}{|U|}\right)-0.03 n_{\rm eff}
-0.2\max(0,k-5)-P_{\rm sim}-C_{\rm guard}.
$$

The Jaccard copy penalty in Equation (7) covers every path. The canonical core drift cost in Equation (10) is 0.5. Equation (8) uses sample standard deviation over schema-valid rollouts with nonempty retrieval. If there is only one, its advantage is $R/(1+\epsilon)$. Equation (9) averages the clipped policy term and KL over all active expansion tokens.

### Evaluation in the paper

Section 4.5 and Table 6 report a 14-day production comparison covering 10% of Main Search and 50% of MusicMind traffic. Against deployed BERT, Main Search CTR and CVR increased by 0.32% and 0.35% relative overall, and by 3.30% and 1.92% on broad intents. Against the older prompt chain, MusicMind Effective Consumption Rate increased from 28.37% to 33.81%, a 19.18% relative lift. The traffic percentages are test coverage. Per-arm allocation was not specified. These measurements apply to the deployed treatments.

## Local reproduction

### Input contract and code mapping

`retrieval_reward` accepts canonicalized core and path attribute–value pairs, retrieval sets for the first five paths, consumption counts, the frozen SFT baseline set and a core-agreement flag. Invalid or empty rollouts return a missing reward, excluded by `valid_group_advantages`. `expansion_objective` takes given policy ratios, token KL and an expansion mask. An inactive group returns zero. A schema-valid rollout with empty retrieval has zero advantage. Any active KL for it still follows the supplied mask in Equation (9).

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.music_onemodel_grpo import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### Results, controls and cost

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) check deduplication, copy penalties beyond the path budget, singleton normalization and the expansion mask. Section 4.1 uses Qwen3.5-4B, 2.73 billion music-domain pretraining tokens and nearly ten thousand GRPO queries with eight rollouts each and external catalog retrieval. Full training, private logs, catalog retrieval, INT4 serving and production A/B exceed one A100 or A30 or a local Mac. Cost review is closed and the full experiments are not reproduced.

### Comparison in this topic

[GRAM-RR](../2612.12974-gram-rr/README-en.md) aligns multiple intent embeddings with item embeddings using retained clicks and contrastive and preference objectives. OneModel evaluates generated expansion paths with deduplicated retrieval results and consumption feedback, assigning credit to expansion tokens. The interventions are in the embedding space and the generated output fields respectively.
