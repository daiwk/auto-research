# Recursive self-improvement (RSI)

<!-- source-sha256: 8f325c508c706e54ded5d7f3bdcb147cb1b7226655a4da7883bef80ffcb0c845 -->

[简体中文](../../evolution/recursive-self-improvement.md)

RSI is a **cross-domain research topic**, not a seventh directory of implementations. It asks whether a system can use failures and validation results from one round to improve the next model, agent harness, training data, or research strategy. Papers and adapters stay in [foundation models](../foundation-models/README.md), [LLM post-training](../post-training/README.md), or [agents](../agent-research/README.md). This page explains how they can form auditable multi-round loops.

## What counts as RSI?

```mermaid
flowchart LR
  A["Version k: Model, harness, or research strategy"] --> B["Execute and log failures"]
  B --> C["Propose traceable improvements"]
  C --> D["Independent validation and cost check"]
  D -->|Accept| E["Version k+1 inherits the change"]
  D -->|Reject| A
  E --> B
  E --> F["Final isolated test and OOD audit"]
```

A model writing a reflection is not enough. **Persist the change**, **inherit it** in the next round, and **validate it** under fixed-budget external feedback. Keep rejected proposals and failure traces. Within-question correction is useful but is not by itself research-level RSI. Running code generated from an unimplemented paper is also not the RSI path here.

| Object of improvement | Local entry point | Not established |
|---|---|---|
| Model architecture, parameters, and training recipes | [Directed evolve](../model-evolution.md), [executable operator constraints](../evolution-operators.md) | Automatically implementing arbitrary newly retrieved papers |
| LLM weights and post-training data | [Post-training evolve](../auto-research.md), [Recursive OPSD diagnostic](../../reproductions/2609.30652-recursive-opsd/README-en.md) | Paper-scale recursive learning gains or models independently rewriting training algorithms |
| Agent harnesses, memory, and tool policies | [Agent evolve](../agent-research/capability-benchmark.md), [long-running research controller](research-portfolio.md) | Reliable self-improvement on unknown real-world tasks |
| Research process | [Proposals and negative-result memory](../research-platform-p1.md) | Unsupervised modification of executors, evaluators, or safety boundaries |

## Papers and evaluation leads

The entries below distinguish local mechanisms from candidates still to review. An external paper is not a local reproduction.

### December 18: task revisions, symbolic proof progress and prompt stagnation

[ArtRL](../../agent-research/2612.21970-artrl-online/README-en.md) proposes task revisions during RL from all-pass or all-fail groups, checks both reference-solution success and untouched-workspace failure with an independent verifier, and rejects stale revision signals. The local component exercises the group trigger and admission contract. Real policy training and environment rewriting are cost-closed.

[ProofEvolve](../../agent-research/2608.26334-proofevolve/README-en.md) computes partial verified closure on kernel-accepted AND-OR structures and reuses kernel-checked schemas across targets. Its CPU recursion calculates frontier gain. Cross-target proof improvement requires real Lean verification and held-out targets.

[Google AIRA](../../recommendation-components/2612.19625-aira-retail-ads/README-en.md) admits offline prompt changes by blind win rate and requests structural rewriting after three misses. Local code exercises score-state circuit breaking and disclosed scoring arms, with the full MAD process and proprietary online rule outside the component. All three supply L1 mechanism evidence in this batch with Evolve promotion false. [Batch audit](../research-audits/dec18-latest/README.md)

### December 11: adaptation and successor validation

[In-context continual learning](../../agent-research/2612.16519-in-context-continual-learning/README-en.md) contrasts traces with and without change-point information, retained context and a Bayesian reference to decompose pseudo-regret under changing distributions. The local scores can reveal a cost of stale context or an advantage with the opposite sign. A claim of recursive improvement also requires a persistent change inherited by the successor and validated on independent tasks. [Batch evidence](../research-audits/dec11-latest/README.md)

### December 9: training supervision and persistent improvement

[OSCP](../../agent-research/2612.13675-oscp/README-en.md) derives ordered future state changes from successful trajectories as policy-training supervision. [Google self-training sample efficiency](../../post-training/2612.10086-self-training-efficiency/README-en.md) estimates reward variance per thousand generated tokens with an independent half split. The local executions use supplied changes and masked loss for OSCP and supplied sample outcomes for the statistical estimator. Persistent improvement still requires training, inheritance by a successor and independent evaluation. [Batch evidence](../research-audits/dec09-latest/README.md)

### December 4: rule improvement, runtime improvement and capability certification differ

[REAL](../../recommendation-components/2612.03806-real-labeling/README-en.md) uses human-reviewed errors to revise industry relevance rubrics over multiple rounds. The local scope is confusion-cell and external-validation patch bookkeeping, not rule generation or labeling-model training. [X-Harness](../../agent-research/2611.34778-x-harness/README-en.md) optimizes a robotic agent's runtime and resource use. Its new code release is not a new first publication; the complete VLM/robotics campaign is too costly and not reproduced, with literature-only intake here.

[RankCert](../../agent-research/2612.04061-rankcert/README-en.md) is an acceptance-side statistical component: false-positive audits, contamination budgets and partial orders distinguish certified conclusions from abstention. The local fixed predictable betting and Hoeffding kernels do not authenticate A1/A3/A4 or reproduce every interval method. These three works concern rule versions, runtimes and certification respectively. A local score does not establish complete recursive improvement; this batch claims neither executable Evolve promotion nor persistent improvement on unknown tasks. Full high-cost campaigns are terminally not reproduced; see the [batch delivery](../research-audits/dec04-latest/README.md).

### December 2: reuse evaluation cost, not unverified conclusions

[BranchCert](../../agent-research/2611.41181-branchcert/README-en.md) compares programs with a parent using paid-cell caching, shared random without-replacement prefixes and bidirectional mixture confidence sequences over integer total differences. Predictions and ranges must be frozen before the round's random reads. Cache reuse does not permit changing statistical assumptions after inspecting results. The local scope is binary-cell callbacks and certificate arithmetic, without program proposals, LLM evaluation or executable Evolve promotion.

[No Reset](../../post-training/2611.41417-no-reset/README-en.md) provides a separate boundary: carrying conversation or state across tasks is not inherited, verified research improvement. Its complete30B multi-scenario Seq-RL campaign is too costly and not reproduced; this batch only reviews its method and cost. An executable reward formula would not establish persistent-agent capability. The [batch delivery](../research-audits/dec02-latest/README.md) distinguishes CPU mechanisms, an evidence interface and literature-only records.

### December1: acceptance, statistical assumptions and proof audit have distinct limits

[TAME](../../agent-research/2611.40416-tame/README-en.md) gates updates with a mean margin and per-category start/record anchors. Its local boundary only computes gates and bounds from external scores; it does not authenticate iid or secrecy. [HybridCertified](../../post-training/2611.41071-hybrid-certified/README-en.md) reuses panels under preallocated-child and iid binary parent-selection assumptions, using exact McNemar and endpoint-preserving stopping. CPU reanalysis of fixed author outcomes is not new model learning, nor does its finite-sample guarantee transfer automatically to correlated task clusters.

[IDS](../../agent-research/2605.23109-ids/README-en.md) co-evolves code and proof: type-checking a partial state is not a closed, nonvacuous proof. Its complete Rocq/LLM/cluster campaign is high-cost and not reproduced. The existing [FUSE](../../agent-research/2609.17496-fuse-evaluator/README-en.md) record now includes public author code, without implying new local model or full-environment execution. No executable Evolve promotion or continual self-improvement capability is claimed. See the [December1 delivery and source limits](../research-audits/dec01-latest/README.md).

### November30: derived state needs validation after memory changes

[Memory Descendant](../../agent-research/2611.35443-memory-descendant/README-en.md) distinguishes memory entries from conclusions derived from them. Updating cached text after a parent changes does not establish downstream validity. The local component checks certificate sufficiency, value agreement and topological repair on explicit Boolean DAGs only. It does not infer real causality from LLM text or integrate with unified Evolve. This is a multi-round state-integrity component, not evidence of continual self-improvement capability.

[SWE-sweep](../../agent-research/2611.35250-swe-sweep/README-en.md) offers an external reference for autonomous bug discovery and repair. Finding a patch does not establish inherited cross-task research capability. Its complete strong-model and repository-container matrix is high-cost and not reproduced; this batch adds its formal identity and bilingual research material only. No model calls or agent-capability promotion occurred.

### 2026-11-29: prompt-data selection is not reliability acceptance

[APEX](../../agent-research/2606.11459-apex-prompt/README-en.md) classifies development-set lineage histories into Easy/Hard/Mixed and prioritizes discriminative examples for mutation and selection budgets. The local component only handles item IDs, numeric feedback and caching plans, without generating prompts or calling a model. Undefined sparse denominators are explicit caller inputs, never filled from test data; it is not a unified Evolve operator. The paper first appeared in June and is a historical method backfill here.

[HFE](../../foundation-models/hfe/README-en.md) shows why next-round acceptance cannot only mean one success among retries: all four variants succeeding on four draws each is different from any success among16 draws. Its local count-statistics kernel measures no model. Changing questions, measuring less or changing a mathematical score does not establish self-improvement. The November24 report's complete multi-configuration evaluation and APEX's full optimization matrix remain high-cost, not reproduced, review DONE.

[Verified Quantum Wiki](../../agent-research/2611.09822-verified-quantum-wiki/README-en.md) now has readable author Lean libraries, specifications and discovered solutions; its earlier current-source claim is corrected. This is not local proof verification. Author-reported large-memory Comparator runs and multi-team search remain high-cost and not reproduced. The local scope is still an admission rule after trusted external verification, without an automatic restart.

### 2026-11-28: evolving objectives versus programs under a fixed objective

[Habitats](../../agent-research/2611.31160-habitats/README-en.md) keeps environment dynamics fixed while evolving reward programs paired with trained policies. All-policy-by-all-reward cross-fitness distinguishes behavioral diversity. AlphaEvolve instead searches programs under a human-specified evaluation objective. Changing objective text without policy training and external execution does not establish new behavior.

The local implementation is only the paper-defined CPU cross-fitness, niche-survival and SQ/BD/GC arithmetic, with upstream normalization differences documented. There is no Planner/Mutator, policy training or executable Evolve loop. The complete multi-environment/method/seed campaign is not reproduced for high cost, review DONE. First released November23, this historical identity was resolved by a newly added author citation, not a new release today.

### November23: Experience selection and recursive co-evolution evaluation

[From Acting to Learning](../../agent-research/2611.27159-acting-to-learning/README-en.md) studies which past experiences should support the next learning round. The local component only scores explicit external gradients with optimizer-aware features, deduplicates selections, and implements global/quota scheduling. It generates no trajectories, trains no student, and does not let an agent autonomously change its research strategy. Experience selection is a data-side loop component, not completed continual self-improvement.

[CoEvoBench](../../agent-research/2611.27116-coevobench/README-en.md) separately evaluates a research agent and the target system it modifies. Its upstream toy-researcher lifecycle fixture is not real RSI. The complete multi-domain, multi-researcher campaign with four GPUs and24hours per run is high-cost, not reproduced (review DONE). Local delivery is bilingual documentation, original figures and evaluation limits, without an executable Evolve operator or fabricated capability metric.

### November 21: Change research observations, not the acceptance target

[Sage-Evolve-Preview / AdaObs](../../agent-research/2611.26132-sage-evolve/README-en.md) separates a fixed anchor from the current active observation. After a plateau, it refines diagnostics, adds a harder tier of the same task, then adds a related task, while retaining the fixed anchor regression bound. Failure memory concerns a concrete gap/configuration, not a permanent ban on an entire lever. Changing observations resets the EMA history; scores on different scales must not be subtracted directly.

The local CPU component accepts explicit validation scores and implements marginal returns and first-feasible proposal selection. It does not execute an LLM researcher, data generation, SFT or a unified Evolve chain. The complete 35B/64-H200 campaign is high-cost, not reproduced, review DONE. Inclusion here does not establish sustained self-improvement.

### November 13: Historical autonomous-research and algorithm-discovery backfills

These papers first appeared in 2025–2026, not in a new announcement today. The [delivery and source boundaries](../research-audits/nov13-history-repair/README.md) separate local components from complete systems:

- [ScientistTwo](../../agent-research/2609.19644-scientist-two/README-en.md) proposes ideas using both successful and failed experiments and strictly compares successor versions. [MLE-STAR](../../agent-research/2506.15692-mle-star/README-en.md) uses executed ablations to locate code blocks for two-level refinement. Locally the former has bounded CPU control only, and the latter is a method/cost reference. Neither supplies scientific capability or unified Evolve integration.
- [ERA](../../agent-research/2509.06503-era-flat-puct/README-en.md) and [AlphaEvolve](../../agent-research/2506.13131-alphaevolve/README-en.md) search by scores from executed programs. Local ERA supplies flat-PUCT arithmetic only. The original AlphaEvolve runtime is not released, and an invented archive is not substituted for it. Their full scientific/production matrices are not reproduced because of cost (review DONE).
- [DS-STAR](../../agent-research/2509.21825-ds-star/README-en.md) append/backtrack is **within-task plan correction**, not automatically transferable cross-task RSI. Local work checks control flow driven by external semantic judgments; the commercial Agent is not run, without inventing expensive training.
- [EnvHarness](../../agent-research/2608.19880-envharness/README-en.md) adapts environment scaffolds to policy weaknesses, an environment-side part of a learning loop. Local wrappers include neither EnvRigger nor policy learning; composable reset/step is not completed self-improvement.

### Earlier update: November 5, 2026

The following three papers were announced on 2026-11-04; their detail pages retain the respective original v1 dates. Meta² provides a boundary comparison between task-local edits and transferable guidance, while Continual AutoResearch is a protocol for evaluating retained experience. Inclusion here does not mean all three have a complete local RSI implementation.

- [Meta²](../../agent-research/2611.05139-meta-square/README-en.md): Freezes an offline Meta-Skill and makes bounded KEEP/EVOLVE decisions at checkpoints within one environment and trajectory. Concrete edits apply only to the current task; evolution guidance, not the final harness, transfers across tasks. Local work covers only CPU state-lifetime and feedback-isolation contracts, without an LLM evolver or Meta-Skill learning. Full multi-model/API experiments are not reproduced because of cost (review DONE). Meta² is not a Meta-company paper.
- [Continual AutoResearch](../../agent-research/2611.05108-continual-autoresearch/README-en.md): Pairs persistent and reset sessions/workspaces, separately measuring initialization, the best-so-far curve under budget and actual final selection. Finding a good candidate earlier is not automatically a better final outcome. Local work covers only post-run CPU scoring and pairing protocols, not autonomous research, and does not expose hidden scores to evaluated agents. The full multi-task, multi-model research matrix is not reproduced because of cost (review DONE).
- [RSI-Dojo](../../agent-research/2611.03698-rsi-dojo/README-en.md): Filters executable training environments and trajectories that satisfy both process and outcome criteria, then fine-tunes post-training agents to internalize research procedures in model weights. The complete 9B/35B-A3B matrix with five-to-ten-hour task budgets is not reproduced because of cost (review DONE). This is documentation only, with no local runtime, training results or capability metrics; environment registration or threshold filters do not stand in for completed training.

- [DiscernMem](../../agent-research/2610.36652-discernmem/README-en.md): Paired replay distinguishes scope from content problems. Repairs must preserve parent-memory and no-memory baselines; a new version resets old effect evidence. Local work covers CPU measurements and versioning, not LLM repair or a real memory environment.
- [RuHarness](../../agent-research/2610.36826-ruharness/README-en.md): Co-evolves rubrics and harnesses, choosing rules with a conservative utility quantile over a six-cell joint posterior and updating only after independent validation. Local work covers the statistical frontier and gates, not a full self-evolving agent.
- [Google Sleep](../../foundation-models/2606.03979-sleep-lti/README-en.md): Offline consolidation transfers fast memory to expandable slow modules. Local work implements only the LTI reward, not dream generation, LoRA training, or recursive learning.
- [ImageRSI](../../agent-research/2610.32120-image-rsi/README-en.md): Grows experience with real image generation, independent verification and repair, and paired acceptance, then trains a judge. Documentation only; the full generation/API/training loop is too costly and not reproduced (review DONE). Score arithmetic is not a judge.
- [RSI-Opt](../../agent-research/2610.32026-rsi-opt/README-en.md): A coding agent changes an optimizer and inherits improvements through actual multi-task training. Documentation only; high-cost search is not reproduced. The paper's held-out lineage and archive-propagation concerns are preserved.
- [HarnessMM](../../agent-research/2610.32813-harnessmm/README-en.md): Reduces duplicate calls with auditable event dependencies and callback-boundary certificates. Documentation only; no full native harness matrix and no fabricated physical-call receipt.
- [OPST](../../post-training/2610.32770-opst/README-en.md): Self-generation, verification, and an EMA teacher create multi-round self-training. Local work covers unambiguous gates, externally supplied divergence reduction, and EMA. The PDF's inconsistent divergence weights were not silently corrected. No full self-improvement or evolve integration claim.
- [Harness²](../../agent-research/2610.14224-harness2/README-en.md): With a fixed model and shared initial harness reset for each task, runs Propose–Probe–Compose and retains improvements backed by execution controls. The local parallel/sequential controller, anonymous artifact selection, and same-domain memory ran 96 real Python probes. Deterministic editor and selector stand-ins do not establish model-backed open-world RSI, and there is no evolve integration. The complete model/API benchmark is too costly and not reproduced (review DONE).
- [Harmony Harness](../../agent-research/2610.15150-harmony-harness/README-en.md): Multi-objective decomposition preserves function–safety trade-offs while evolving tools, skills, and logic at general and environment-specific scopes. Documentation only. Multi-configuration model runs, repeated container builds, and exploit execution are too costly and not reproduced. Not a local evolve operator.
- [SEER](../../agent-research/2610.04109-seer-forecasting/README-en.md): Retrieves, filters, and stores causal experience for forecasting, waiting for feedback maturity before updating in training backtests and freezing memory on test. Documentation only. Closed models, web retrieval, and full backtesting are not reproduced; temporal isolation is not evidence of forecast capability.
- [RSIFlow](../../agent-research/2610.21791-rsiflow/README-en.md): Executes a frozen parent, M/H/A callback interventions, paired acceptance, and failure retention. The numeric fixture fixes the meta-program; it is not autonomous large-model training or unified evolve integration.
- [Terminal-RSI](../../agent-research/2610.22192-terminal-rsi/README-en.md): Implements observation-skipping TB-GAE, chunked continuation, and FDR/SPR rewards. Full 27B training is not reproduced. Main-table gains are not attributed to TB-GAE without confirmation it entered that checkpoint.
- [Athanor](../../agent-research/2610.21055-athanor/README-en.md): Documentation of autonomous post-training research. Its 32-GPU, 104-hour campaign is **too costly and not reproduced (review DONE)**. Not a local research executor.
- [Self-Refine](../../agent-research/2303.17651-self-refine/README-en.md) and [Reflexion](../../agent-research/2303.11366-reflexion/README-en.md): Within-task correction and cross-episode language memory are loop components. Improvement of later versions needs isolated evaluation.
- [Recursive Self-Improvement via On-Policy Distillation](../../reproductions/2609.30652-recursive-opsd/README-en.md): A dynamic teacher and student share updated weights. A small-budget Qwen diagnostic exists; the three-seed control did not show gains, and the paper's training/evaluation protocol is incomplete locally.
- [Video-RSI](../../agent-research/2609.37950-video-rsi/README-en.md): Diagnoses failures through active video investigation, then admits inheritable harness changes through accuracy–visual-cost Pareto gates. The local admission protocol runs; the full video environment is not reproduced.
- [FrugalEvo](../../agent-research/2610.03675-frugalevo/README-en.md): A stronger model proposes strategies and a weaker model codes. Fixed costs and external geometry checks decide which programs to retain. A standalone real-checkpoint path exists, without unified evolve or cross-request prefix KV caching.
- [Sentry](../../agent-research/2610.02994-sentry/README-en.md): Retrieves prior experience on failure and writes memory only after outcome-blind recovery validation. The local run uses real Qwen and read-only document tools, with a frozen test playbook. Recovery is not final answer accuracy; browser and software engineering results are not reproduced.
- [RRSI](https://arxiv.org/abs/2609.24972): Regularizes harness proposals and selection, emphasizing OOD capability and token costs. **Awaiting review; no local adapter.**
- [RSIBench-Data](https://arxiv.org/abs/2607.25886): Fixes the post-training stack and measures whether feedback helps an agent improve data strategies. **Evaluation candidate under review; not integrated locally.**
- [RSIPO](../../reproductions/2610.15772-rsipo/README-en.md): Co-evolves skills and policy, using isolated replay controls to estimate skill gains and reliability-weighted OPD/RL. **Paper interpretation and cost review complete; high-cost reproduction and acceptance deferred.** Not an executable evolve operator.
- [LoOPSD](../../reproductions/2610.18162-loopsd/README-en.md): Searches recurrent layer paths for a self-teacher, then alternates online distillation with search. **Cataloged; full multi-round training deferred.** No verified recursive capability gains.
- [MemCon](../../agent-research/2607.13591-memcon/README-en.md): A low-cost memory controller and persisted learned state are implemented. This is an inheritable RSI component; a local UCB feedback loop is not general self-evolution.

## Acceptance protocol

Log the initial version, each round's change and provenance, training and inference budgets, validation decisions, failed candidates, final isolated test, OOD and regression sets, and cost. Preserve **best-so-far** and final-round curves. An intermediate peak must not hide final degradation, and vice versa. Fix data revisions, model starts, seeds, and tool budgets across methods. Evaluated agents must not read gold answers or test feedback beyond what the protocol permits.

Apply the [discovery audit](../paper-discovery-audit.md) and domain paper contract before classifying a new item as evidence only, standalone adapter, or executable composition of implemented operators. This page explains and groups entries without duplicating detail pages, metric files, or bypassing CUDA evidence.
