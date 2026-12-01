# MultiVerse: separating complete verdicts, behavioral constraints and infrastructure errors

<!-- source-sha256: b8f45fbf7a942a0e1a227b55645580e169128657d1133242b55b4c6e5a3019e4 -->

[简体中文](README.md)

> CPU L1 scoring interface only. Recorded Boolean verdicts are aggregated; no actor, user simulator, LLM judge or simulated service is fabricated.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses](https://arxiv.org/abs/2611.37957v1) |
| Institutions | First author Sohee Yang: Google DeepMind/UCL; Google, Tel Aviv University and MLCommons collaborators, verified on v1 |
| Original public release | Verified arXiv v1:2026-11-27 18:59:57 UTC; announced November30 (cs.AI new, cs.CL cross-list). The PDF internal date and repository creation date do not establish earlier release |
| Author code | [google-deepmind/MultiVerse](https://github.com/google-deepmind/MultiVerse); initial captured commit `81ed0402978340cb57f921771c0acee9e33fe589`; scoring reviewed at `2dbed79133752118d58a3ee367f3fa9f0fbac3c8` (December1) |
| Local key | `multiverse-scoring`; no registered Adapter or Evolve integration |
| Local code directory | [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research), `multiverse_scoring.py` |

## Original paper

### Motivation and mechanism

Thirty-five simulated services and809tools test cross-service delegation across ST/IF/MT/MTIF. Outcome, extra behavioral instructions, clarification and harness choice are separate dimensions. Settings use differently constructed tasks, so score differences are not single-factor causal effects.

~~~mermaid
flowchart LR
 T[Task and public constraints] --> A[Actor and harness]
 U[Restricted user simulator] --> A
 A --> S[Isolated service state]
 S --> V[Assertion and DB judge]
 A --> R[Response and instruction judges]
 V --> C[Complete applicable verdicts]
 R --> C
 E[Infra or incomplete scoring] --> D[Separate accounting]
~~~

<!-- paper-figure:start -->
### Key figure from the paper

[![Fixed-v1 Figure 1: user secrets, actor and verifiers](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.37957v1#page=2)

An author's illustrative task and edited trajectories, not a local actor run. Gold/reference material is evaluator-only. [Provenance](assets/provenance.json). Copyright the original authors.
Image from the [original paper](https://arxiv.org/abs/2611.37957v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Scoring mechanism

Success requires assertion, DB and every applicable verifier to pass. DB is mandatory; final-response applicability follows the reference response; instruction applicability follows real task rubrics. Missing judge output never establishes N/A. Default judging uses three votes; incomplete votes remain incomplete. Actors must not read gold diffs, references, assertions or private user facts.

Fixed-v1§4.5 separates provider/container/verifier failures from avoidable actor failures such as malformed calls, refusals or budget exhaustion. The December1 author summary's explicit-status path admits a row only when assertion and all applicable dimensions have Boolean outcomes. Rate=success/(success+failure); unscored/infra/coverage must remain visible. This complete-case rate is not an unconditional rate over all requests.

### Published evidence

The author campaign has12models×5harnesses×396validation tasks×3runs=71,280scored attempts and400hidden test tasks. Best mean success is70.0%, best open-weight combination52.4%. These are offline simulated author results, not production A/B or local measurements. Restricted users, reference-model task admission and constructed gold paths limit distributional claims.

## Local implementation

### Inputs and mapping

`majority` aggregates three supplied votes; `expected_dimensions` derives applicability from task metadata; `score_record/summarize` preserve complete-case, infra and coverage accounting. No verdict-generation substitute, service executor, natural-language compatibility parser or fake user exists. Diagnostic reference text only determines whether a response judge is needed; there is no evaluated actor.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.multiverse_scoring import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Evidence and boundaries

Tests enumerate all16Boolean combinations, retain a known-false assertion with missing DB scoring as unscored, and reject text/integer Boolean coercion. A fixture with one success among two completely scored cases checks arithmetic only;0.5 is not MultiVerse capability. CPU only, CUDA/MPS rejected, no Evolve promotion.

### Related mechanism

[AgentPerturb](../2610.21624-agent-perturb/README.md) evaluates matched goal-preserving perturbations, retaining requested-pair coverage and unknown bounds. MultiVerse compares harnesses/settings; its complete-case scores do not supply paired robustness or unknown-population bounds. Both must expose missingness.

### Full-campaign cost

**High cost: not reproduced; review DONE.** The71,280attempts additionally require Gemini3.5Flash users, Gemini3.1Pro multi-dimensional three-vote judges, containers and retries. Equal call budgets do not equalize dollars/tokens. No campaign, data/service download, paid API, gold replay or automatic retry is run on one A100/A30 or a Mac.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
