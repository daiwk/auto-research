# Unwrite: advance counterfactual differences, then delete recurrent memory

<!-- source-sha256: 2f3413237827514025e6eaa66308e2cd655c2d64c616a91fcd54ad9ed060ee85 -->
[简体中文](README.md)

> CPU L1 mathematics: the same caller-supplied recurrent forward advances both trajectories on every suffix token, periodically compressing their actual difference. No pretrained LM, hybrid-attention editor or forgetting-capability experiment. Full experiments are too costly: not reproduced, review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Unwrite: Deleting Records from Linear Attention Memory without Replay, fixed v1](https://arxiv.org/abs/2612.04321v1); [PDF](https://arxiv.org/pdf/2612.04321v1) |
| Institutions | Yihao Qiao: New York University; Sihao Hu: Georgia Institute of Technology, fixed-v1 byline |
| Original publication | **2026-12-02 18:47:33 UTC**, arXiv v1; cover date 2026-12-3 does not replace submission time |
| Author code | [yihao-qiao/Unwrite](https://github.com/yihao-qiao/Unwrite), MIT, observed revision `7690c408844eb132aae460dfd0c65280f2156b21`; weights/data retain their own licenses and were not downloaded |
| Local adapter / key | `adapter: null`; method key `unwrite` (domain-qualified identity `foundation-models:unwrite`); no Evolve |
| Local code | `src/auto_research/foundation_models/unwrite.py`; `tests/test_unwrite.py` |

## Original paper

### Motivation and changes

Linear attention mixes history into fixed matrices rather than independently removable token KV slots. Saving a record-end difference and subtracting it, or propagating it only through factual transitions, misses how the record changes later keys, values and gates. Unwrite forks the pre-record state, skips the record, and advances the counterfactual with the **same complete model forward** on every suffix token. Its own hidden states determine subsequent writes. This is not a frozen linear propagation surrogate.

```mermaid
flowchart LR
 A[Pre-record state] --> P[Factual row reads record]
 A --> C[Counterfactual skips record]
 P --> F[Same F on every suffix token, separate states]
 C --> F
 F --> R[Compress difference at record end and every k tokens]
 R --> D[Delete by adding difference and restoring conv cache]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 2: trajectories and low-rank difference](assets/paper-figure-06.png)](https://arxiv.org/pdf/2612.04321v1#page=6)

Direct full-page render of page 6, including Figure 2 and complete caption, visually checked without scientific edits. [Provenance](assets/provenance.json). Copyright remains with the authors; not local capability evidence.
<!-- paper-figure:end -->

### Core equations

For factual state $M^+$ and the pre-record-forked counterfactual $\widehat M$, every suffix token executes:

$$
M_t^+=F_{x_t}(M_{t-1}^+),\quad \widehat M_t=F_{x_t}(\widehat M_{t-1}),\quad D_t=\widehat M_t-M_t^+.
$$

At record end and every $k$ suffix tokens, independently per head:

$$
\widehat M_t\leftarrow M_t^++P_r(\widehat M_t-M_t^+),\quad
M_T^{\mathrm{delete}}=M_T^++P_r(\widehat M_T-M_T^+).
$$

The randomized range finder uses eight oversampling columns and two power iterations, then exact truncation inside the captured subspace. The CPU reference uses equivalent small SVD rather than the author's Gram eigendecomposition; full rank preserves the matrix directly. Short-convolution caches are never truncated. Off-grid deletion performs one final compression but no forward call.

The first full-rank deletion equals replay on a purely recurrent model. Hybrid contaminated suffix KV remains a limitation, and is **not implemented** here. Independent records rebase every row after deletion, preserving other differences; the page-56 proof states that later deletions miss interaction terms even at full rank, so joint replay equivalence is not claimed.

### Published evidence

The authors report replay-like answers and lower collateral damage on GLA 340M and GDN 340M/1.3B. GDN 1.3B deletion takes about 1.4 ms, up to 739 times faster than checkpoint replay. Work is shifted to reading: Appendix F reports approximately 1.5 times ordinary reading for one record at k=64, or 1.3 times at k=256 with matched chunks. These are author measurements, not CPU latency here. No production A/B is reported.

## Local reproduction

### Data and code contract

`RecurrentState` contains per-head/layer matrices and uncompressed caches. `UnwriteTracker.begin_record/advance/end_record/delete` implements skipping, per-token dual forward, periodic truncation and all-row rebasing. `randomized_truncation` retains the paper's finder parameters. CPU calls rows sequentially for inspectability; it does not claim batched GPU throughput. Active dense rows/workspace remain, so compact factors do not imply low-rank total working memory.

The test F is a real two-layer nonlinear recurrence whose upper-layer gates/writes depend on each row's state, not a pretrained LM. It reads no gold answers/plans. Replay exists only as an isolated evaluator reference. All pure-recurrent state needed by F must be supplied. No tokenizer, checkpoint importer, learned editor or hybrid cache is provided.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.unwrite import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_unwrite.py -q
```

### Controls and limits

Twenty-one tests pass: exact first full-rank deletion versus independent replay; a factual-propagation counterexample that misses forcing; failed frozen subtraction; record-end/periodic/off-grid truncation; untouched caches; no deletion-time forward; multi-record rebasing and non-equivalence of sequential deletion to joint replay; invalid rank/device/shape/lifecycle rejection. [Structured CPU seeds42/43/44 mechanism metrics](metrics/component-cpu-seeds42-44.json) bind frozen source `0520159e2af04a547fd293ee403cb61e87bcb5a7` and the unified execution receipt. These L1 controls are not LM forgetting, retention or Agent-capability scores. Total time across seven components is not this method's latency.

### Same-topic comparison

The Chinese and English [Integral DeltaNet write-ups](../2611.32063-integral-deltanet/README-en.md) were read, with membership in `context-and-state` verified. Integral retains fast delta state plus integrated history and learns how to read both timescales. Unwrite instead maintains the trajectory of a fixed F that never read a record. Integrated history is not a counterfactual; a second state alone supplies no deletion semantics. The L1 results do not rank language capability.

### High-cost full experiments

**Too costly; not reproduced (review DONE)**, terminal `not_reproduced_high_cost`. The matrix spans GLA/GDN 340M, GDN 1.3B, Qwen3.5 4B/9B, TOFU/KVEraser, methods/ranks/intervals, 1K–16K suffixes and forgetting/retention/cost scans. Appendix F also requires warmup, synchronized 5/20-run timing, full float32 GPU products without TF32. One A100/A30 or a Mac does not cover that full campaign. No model/data download, costly estimation probe, invented local full runtime, GPU result, automatic retry/queue or Evolve promotion.

### Sources

Read fixed-v1 byline, Sections 3–4, Figure 2, Appendix F page 53, final-page single/multiple deletion proofs and author `truncate_rows/truncate_worlds/settle`. PDF SHA256 `91fae500a4497a63d8d066b3c813c2d9902902de93f54fe0ea2d653bfcd467b7`. This is not a re-execution of every full-model experiment.
