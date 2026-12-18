# FLEx: extrapolate logits from failed attempts

<!-- source-sha256: f78592d4a96ac65d71b9c35654bf61f28df667242ca1d281be06e375aa20ea95 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.21487v1) · [PDF v1](https://arxiv.org/pdf/2612.21487v1) |
| Company or author institution | Zirui Wang, Meta Superintelligence Labs / UC Berkeley. Institutions: Meta Superintelligence Labs, UC Berkeley, UCLA, University of Southern California, Cornell University |
| Original publication date | **2026-12-14 04:53:26 UTC** (arXiv v1), fixed reviewed v1 2026-12-14 04:53:26 UTC |
| Author source code | [Public author source](https://github.com/facebookresearch/FLEx/tree/a00ac13105e5945203ca5d71eb748c8746376f80); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `flex-failure`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/flex_failure_guidance.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Independent sampling ignores failure history; revision may inherit its biases. FLEx contrasts predictions of one model under clean and failure-conditioned contexts.

~~~mermaid
flowchart LR
    A["Failure history"] --> B["Paired logits"]
    B["Paired logits"] --> C["Extrapolate and mask"]
    C["Extrapolate and mask"] --> D["Next token"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.21487v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
z_{flex}=(1+\lambda)z_c-\lambda z_f,\quad z_c(v)\geq\max_u z_c(u)+\log\alpha.
$$

The reversed Qwen3 coding configuration in Appendix A.5 swaps the extrapolation direction while keeping the clean-context mask. Strength, cutoff and orientation are selected on validation.

### Evaluation in the paper

Section 3 compares solve@k across Qwen3 scales, Granite, Ministral and math/coding/instruction tasks; retaining a subsample of failures supports up to 256 attempts.

## Local reproduction

### Input contract and code mapping

The CPU input is measured clean/failure logits over the same vocabulary. Controls cover zero strength, reversed masking and low-probability exclusion; no model sampling or verifier runs.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.flex_failure_guidance import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `guided_margin` | 1.9 |

zero_strength, extrapolates_away, plausibility_blocks_unlikely, reverse_keeps_clean_mask, formula.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Qwen3 4B through 235B-A22B plus Granite and Ministral, paired forward contexts and up to 256 attempts, multiple benchmarks and post-training. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

React-OPSD restores action-level teacher supervision under reflection markers; FLEx changes test-time token scores using past failed attempts. [Related paper](../2612.07712-react-opsd/README-en.md).
