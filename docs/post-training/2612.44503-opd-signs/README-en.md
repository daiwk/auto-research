<!-- source-sha256: badd422f0691e39a17cdabe6d50c429c1173b9e920600049d7dd058d6f6685c5 -->
# A Few Advantage Signs Can Make or Break On-Policy Distillation

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44503v1) · [PDF v1](https://arxiv.org/pdf/2612.44503v1) |
| Institution | Yanquan Chen · Nanjing University / Tsinghua University |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 08:46:58 UTC (arXiv v1) · — |
| Author source code | [Signs](https://github.com/NJUNLP/Signs) · HTTP 404 |
| Local adapter / key | `adapter: null` · `opd-signs` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/opd_signs.py` · `tests/test_dec29_signs.py` |

## Paper summary

Two teachers can recommend opposite updates for the same student-sampled token. Signs uses the distance between reference and student log probabilities to locate positions where changing the sign may matter most.

~~~mermaid
flowchart LR
    A["Sample student trajectories"] --> B["Rank reference gaps"] --> C["Flip signs or edit disagreements"] --> D["Update with detached weights"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 7](assets/paper-figure-01.png)

Figure 7 from [page 7 of the paper](https://arxiv.org/pdf/2612.44503v1#page=7). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Algorithm 1 ranks all valid tokens in the batch by absolute unclipped reference advantage and selects the top 20% by default. It flips the selected signs or their complement, or masks or replaces critical disagreements. Random masking and replacement sample all disagreements while matching positive and negative counts separately.

### Offline and online results

Table 1 reports an additional control restricted to critical positions. At math step 200, Macro Avg@16 reaches 50.84% for masking mismatched signs, 40.67% for random positions and 32.33% for matched signs. This table matches counts within the critical set. Algorithm 1 draws controls from all disagreements. The paper reports no online A/B experiment.

## Local reproduction and limits

The CPU implementation covers all four probes, both random controls, unit and clipped weights, detached gradients and averaging over valid tokens. A tiny bigram student resamples and updates twice. No paper model was trained. The authors link https://github.com/NJUNLP/Signs but GitHub API and the project site returned 404 on 2026-12-29, leaving the revision unverified.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.opd_signs import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `valid_tokens` | 240 | 240 | 240 |
| `masked_tokens` | 11 | 8 | 15 |
| `student_update_norm` | 0.02386 | 0.0255661 | 0.0238371 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

Signs compares each teacher’s advantage relative to the student and edits the sign or weight at critical disagreements. CS-OPD identifies a probability deficit on teacher candidates and uses a binary divergence over event mass for negative feedback. The two methods need different levels of detail from the teacher.

## Full experiment

Appendix A.2 uses eight accelerators per run, veRL FSDP and vLLM. Table 7 lists 51,200 math rollouts. Table 23 reports 46.66 GPU-hours for one masked OPD run, outside the local budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
