<!-- source-sha256: 38c6c66de1e449d36711145afb6397138895c981ccfb38839931c1a108a75bee -->

# TSD: a reward gap does not explain trait-rate changes by itself

[简体中文](README.md)

> component_only / l1_mechanism, CPU mathematics, not model capability. The full RL matrix is **not reproduced for cost (review DONE)**. No Evolve or automatic retries.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2612.04323v1](https://arxiv.org/abs/2612.04323v1); [fixed v1](https://arxiv.org/html/2612.04323v1) |
| Authors / institutions | First author Teun van der Weij, Apollo Research; coauthor institutions include OpenAI, Anthropic and Redwood Research |
| Original publication | **2026-12-02 18:48:01 UTC**, arXiv v1, not the November header or announcement |
| Author code | [ApolloResearch/rl-dynamics](https://github.com/ApolloResearch/rl-dynamics/tree/52f5aaf2b2b4080501f7f15cc1ea65ecb3613dae), commit 52f5aaf2b2b4080501f7f15cc1ea65ecb3613dae; MIT with third-party terms |
| Local adapter / key | adapter: null; `trait-selection-decomposition` |
| Local code | src/auto_research/post_training/trait_selection_decomposition.py; tests/test_dec04_trait_selection_decomposition.py |

## Original paper summary

### Background and defining changes

Higher mean reward for a trait does not determine its change after an update. TSD splits first-order probability change on an independent readout into a between-class reward gap times gradient transfer, plus within-class reward variation. Shared parameters and conditional confounding can contribute to the latter. Selection is not an established causal effect of exhibiting the trait.

<!-- paper-figure:start -->
### Original paper figure

![Original TSD Figure 6](assets/paper-figure-01.png)

Image from the [original paper](https://arxiv.org/html/2612.04323v1#S3.F6), fixed-v1 Figure 6, preserved as the unchanged original PNG. Copyright remains with the original authors; the paper is CC BY 4.0. [Provenance](assets/provenance.json); complete original caption in [caption.txt](assets/caption.txt). The illustration is not local evidence.
<!-- paper-figure:end -->

### Core equations

For one training prompt, vanilla SGD and fixed rewards, $\psi_i=\nabla_\theta\log\pi_\theta(y_i)$, $z_i\in\{0,1\}$:

$$
\widehat g_{ro}=\frac{\sum_j(z^{ro}_j-\bar z^{ro})\psi^{ro}_j}{N_{ro}-1},\quad
\widehat g_{tr}=\frac1{N_{tr}}\sum_i(z^{tr}_i-\bar z^{tr})\psi^{tr}_i.
$$
$$
\widehat S=\eta(\bar R_1-\bar R_0)\widehat g_{ro}^{\top}\widehat g_{tr},\quad
\widehat W=\eta\widehat g_{ro}^{\top}\frac1{N_{tr}}\sum_i(R_i-\bar R_{z_i})\psi_i.
$$

Algorithm 1 uses Nro−1 for readout covariance. Training and readout must be independent. S and W can each be sample-biased; their sum exactly recovers the sampled centered-SGD update projected onto the readout-gradient estimate, not necessarily finite-step probability change. Empty training classes use S=0 and globally centered W. Sum prompt-specific gap×transfer products under fixed sampling probabilities, not separately pooled means.

### Paper findings

The authors study open Olmo-3.1-32B RL, an internal approximately 50B model and controlled Qwen3.5-4B experiments. Reinforcement gaps alone can predict the wrong direction; S+W better describes investigated changes. The company experiment supports a diversity trend favoring transferable strategies, not a general scaling law. No production A/B is reported. Model findings are not rerun locally.

## Local reproduction

### Data contract and code mapping

decompose takes actual per-completion log-policy gradients, labels, rewards and independent readout gradients. It does not invent gradients or substitute rewards. Shared storage is rejected, but independence is a caller obligation. Only simplified SGD is implemented, not AdamW, GRPO clipping, KL or asynchronous generation. categorical_scores supplies true e_y−p derivatives for a tiny policy, not an LLM-gradient importer. No checkpoint, trait judge, rollout, gold access or model update.

~~~bash
PYTHONPATH=src python -c 'from auto_research.post_training.trait_selection_decomposition import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_trait_selection_decomposition.py -q
~~~

### Checks and limits

Tests cover score finite differences, enumerated readout-estimator unbiasedness, unequal batches, empty classes, constant rewards, reward shifts and prompt-specific products. Zero gap can coexist with nonzero W. [Formal three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) bind frozen source 0520159e2af04a547fd293ee403cb61e87bcb5a7 and passed checks. Seeds change tiny-policy sampling, not full training or model capability. CPU only, no Evolve.

### Same-topic comparison

The reviewed peer [Regularized Score Centering](../2611.21791-regularized-score-centering/README.md) corrects the behavior expectation of learner scores and adds reverse-KL control: a training-gradient estimator. TSD attributes trait-change pressure using existing scores. Reward centering is neither RSC score centering nor TSD. Finite-gradient checks prove no reasoning gain.

### Full-campaign cost decision

Fixed-v1 §§4–6 use 150 steps of 32B LoRA RL, four problems×16 rollouts per update plus readout/per-sample gradients; there are additional 4B, ten-company, multi-run/diversity experiments and unavailable approximately 50B internal models. Generation, backpropagation, stored/recomputed gradients and multiple arms are expensive for one A100/A30 or a Mac. This is source-configuration assessment, not local timing. **Not reproduced for cost (review DONE)**: no weights/tasks, paid calls, probes or automatic queues.

### Source review

Reviewed fixed-v1 §3, Algorithm 1, §4/§6 settings and author README. HTML SHA256: 278a60a6a109235947340587ce47c67f37a3eee67d04be97da8b962ead9ba994. One large-PDF retrieval timed out; partial bytes are not a full-source fingerprint. Complete HTML Figure 6 is used. No exhaustive discovery or every-page claim.
