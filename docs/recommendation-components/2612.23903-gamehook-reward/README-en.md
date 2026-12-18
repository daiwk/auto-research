# GameHook: reward for gameplay-grounded video ads

<!-- source-sha256: 91cec3d557bffddbc9112a2407b4de634c75a0b4276caf8c77aa6c29fdbd7604 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.23903v1) · [PDF v1](https://arxiv.org/pdf/2612.23903v1) |
| Company or author institution | Ruoxuan Xia, University of Science and Technology of China / Kuaishou Technology. Institutions: University of Science and Technology of China, Kuaishou Technology, National University of Singapore |
| Original publication date | **2026-12-15 07:17:04 UTC** (arXiv v1), fixed reviewed v1 2026-12-15 07:17:04 UTC |
| Author source code | The [author project repository](https://github.com/RuoxuanXia/GameHook/tree/63e68d5e9873ba70eadbfb71fc6a962a4916326f) contains examples and website JS; model and training source was not located. |
| Local adapter / key | `adapter: null`, `gamehook-reward`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/gamehook_rewards.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Generated personalized hooks are composed with real gameplay assets. Planning jointly rewards clicks and effective viewing while enforcing script validity.

~~~mermaid
flowchart LR
    A["Gameplay and user group"] --> B["External validity"]
    B["External validity"] --> C["Two reward heads"]
    C["Two reward heads"] --> D["Group advantage"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.23903v1#page=6), PDF page 6, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
R(y)=H(y)(\hat p_{click}(y)+\hat p_{ev}(y))/2,\quad A_i=(R_i-\bar R)/(\mathrm{Std}(R)+\delta).
$$

Section 3.2 uses an external validity check H. Invalid scripts receive zero reward; valid scripts average the two predicted probabilities. Group advantages guide the planning policy.

### Evaluation in the paper

Table 1 reports a ten-day device-randomized experiment with 10% per arm: EVR +6.740%, CTR +3.565%, game DAU +1.863%, returning devices +5.760%, p<.01.

## Local reproduction

### Input contract and code mapping

The CPU code accepts two probabilities and an external Boolean validity result, then computes rewards and group advantages. No video production or reward-model training is performed.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gamehook_rewards import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `valid_best_reward` | 0.6 |
| `invalid_advantage` | -1.33630085 |

invalid_zero_even_high_scores, two_heads_mean, relative_order, constant_group.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

14 million private interaction records train the user reward model; multi-agent script optimization, video generation, TTS, and a ten-day live ads trial. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CutAgent organizes creative genes and video repair. GameHook places gameplay-related script validity before its two-objective reward. [Related paper](../2611.22418-cutagent/README-en.md).
