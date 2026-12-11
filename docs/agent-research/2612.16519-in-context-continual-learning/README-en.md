# In-context continual learning: accounting for regret after a change

<!-- source-sha256: bb0f4de3aae82489250a938491fa9547ea92e6cffbbcb1e8d0eff4dbb5af37d3 -->

[简体中文](README.md)

> CPU L1 offline diagnostic for paired passive-game pseudo-regret and segment-only Bayesian payoffs in exogenous rock–paper–scissors. The full multi-model campaign was too costly to reproduce. Cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Dissecting In-Context Continual Learning Under Passive and Active Non-Stationarity, fixed v1](https://arxiv.org/abs/2612.16519v1) · [Full text](https://arxiv.org/html/2612.16519v1) · [PDF](https://arxiv.org/pdf/2612.16519v1) |
| Institutions | First author Jiuqi Wang lists Google DeepMind and the University of Virginia, with the work done during a Google DeepMind internship. The five coauthors list Google DeepMind. |
| Original publication | **2026-12-10 10:43:08 UTC**, arXiv v1. The cover and arXiv bulletin are dated December 11. |
| Author code | No public author implementation found in fixed v1 or targeted title and author searches |
| Local adapter / key | `adapter: null`, method key `in-context-continual-learning`, full identity `agent-research:in-context-continual-learning` |
| Local code | `src/auto_research/agent_research/in_context_continual_learning.py` and `tests/test_dec11_in_context_continual_learning.py` |

## Original paper

### Motivation and changes

After a regime change, a model may miss the transition, anchor on old information, or learn too slowly within the new segment. The paper pairs conditions on the same nonstationary bandit or exogenous rock–paper–scissors game to separate these effects. Self $S$ replays the model's own change reports. Oracle $O$ keeps the complete history and corrects only replayed change labels, so the true change can influence the next decision. Fresh $F$ retains the system prompt and starts each new context with $O$'s change-round turn. Bayes $B^*$ acts under the same segment-only information boundary. A separate endogenous game lets the opponent respond to the agent's actions.

```mermaid
flowchart LR
  S[Self S] -->|Correct replayed cues| O[Oracle O]
  O -->|Remove pre-change turns| F[Fresh F]
  F -->|Use segment-only Bayesian decisions| B[Reference B*]
  M[Shared exogenous payoffs] --> R[Compare four action traces]
  S --> R
  O --> R
  F --> R
  B --> R
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 2, paired counterfactual conditions and pseudo-regret decomposition](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.16519v1#page=4)

Figure 2 and its full caption were cropped from page 4 of the fixed-v1 PDF. Copyright belongs to the original authors. The paper is licensed CC BY 4.0. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Section 3.1 Eq. (3) evaluates each action using its true expected payoff, removing direct noise from sampled rewards. For condition $q$ choosing $a_t^q$ at round $t$, cumulative pseudo-regret is $R_q=\sum_t[\max_a\mu_t(a)-\mu_t(a_t^q)]$. Subtract adjacent conditions to get

$$
R_S-R_{B^*}=(R_S-R_O)+(R_O-R_F)+(R_F-R_{B^*}).
$$

The terms account for detection and reaction, the effect of stale history, and the within-segment learning gap. They retain their signs. On synthetic paired traces, $R_O-R_F<0$ means the condition keeping the old history incurred lower regret. The per-round maximum uses the true distribution. $B^*$ decides from available observations and receives the true change cue one round late.

Appendix B Eq. (4) uses opponent probability triples in increments of 0.1, summing to 1, with a best-response payoff at least 0.2 above the runner-up. There are 27 equally weighted prior profiles. Given observed current-segment rock, paper, and scissors counts $n$, profile $y$ has posterior weight proportional to $\exp(\sum_k n_k\log y_k)$. Multiplying the posterior predictive move probabilities by the payoff matrix gives the three expected action payoffs. Under full feedback, the next opponent observation is independent of the agent's action, so maximizing the one-step expected payoff is Bayes-optimal for the informed reference. [Fixed v1, §3 and Appendices B and D](https://arxiv.org/html/2612.16519v1#S3)

### Published evidence

In fixed-v1 §3.2, the strongest uncued bandit baseline BOCPD–Gittins had a regret gap of 13.6 against Bayes. GPT‑6 Astra scored 15.3 and statistically matched it. The paper observed stale-history interference in the tested frontier models and found that passive strength was an unreliable predictor in the endogenous game. These were controlled model evaluations with simulated games. The paper reported no production A/B test. [Fixed v1, §3–§4](https://arxiv.org/html/2612.16519v1#S3)

## Local reproduction

### Data contract and code mapping

`counterfactual_regret` scores Eq. (3) from one game's expected payoff matrix and four aligned $S/O/F/B^*$ action-index traces. `exogenous_rps_profiles` enumerates the exact prior and uses integer tenths for the margin filter. `exogenous_rps_bayes_scores` takes observed segment-only counts in rock, paper, scissors order and subtracts the maximum log-likelihood before normalization. The caller owns cue timing and supplies only observations available before the decision. The diagnostic uses synthetic inputs and runs no model, game generator, cue intervention, or external call.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.in_context_continual_learning import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec11_in_context_continual_learning.py -q
```

### Results, controls, and limits

Twenty targeted tests cover prior support, the exact 0.2 margin, comparison to direct likelihoods, underflow control with large counts, signed terms, and input validation. The [three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) use synthetic traces and only vary their ordering. The diagnostic reaches zero decomposition error and preserves a negative synthetic stale-history term. This checks the arithmetic and input contract. It provides no measures of model capability, parameter selection, CUDA performance, or Evolve.

### Comparison within the topic

[HarnessBandit](../2609.13739-harness-bandit/README-en.md) chooses harness training allocations from learnability, transferability, and exploration signals. This paper holds the environment fixed across paired traces and varies cue accuracy or retained history to explain model performance. Choosing where to spend a training batch and explaining regret on current traces require different evidence.

### Full experiment and cost decision

Fixed v1 evaluates 20 models via Vertex AI and provider APIs. The passive suite uses 100 bandit and 50 exogenous rock–paper–scissors games of 15 segments each, averaging 505 and 516 rounds respectively, with three LLM history conditions. The endogenous batch ablation uses sets of ten 500-round games across model endpoints. The authors' closed endpoints have no equivalent the available single A100, A30, or Mac could run. Total API spending is undisclosed. **The full campaign was too costly to reproduce. Cost review is complete.** The local run used no model or game download and made no API calls. [Fixed v1, §2 and Appendices A and F](https://arxiv.org/html/2612.16519v1#A1)
