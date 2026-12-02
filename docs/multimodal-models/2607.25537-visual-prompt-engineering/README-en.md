<!-- source-sha256: 433452800e83c11dd4e095bb7f212c60d29467702b0f68a8f78fece842e89d39 -->
# VIPE: optimize the visual prompt without changing the task

[简体中文](README.md)

> `review_only`; retain the existing terminal `not_reproduced_high_cost` decision, review DONE. This is formal documentation/teaching backfill, not reopened experiments, an editor/selection kernel, local metrics or an Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Visual prompt engineering for video models](https://arxiv.org/abs/2607.25537v1); [fixed v1](https://arxiv.org/html/2607.25537v1); [author project](https://visual-prompt-engineering.github.io/) |
| Institutions | Robert Geirhos, Yuxuan Li, Thaddäus Wiedemer, Neha Kalibhat, Zi Wang, Mani Malek, Oyvind Tafjord, Kevin Swersky, Been Kim and Priyank Jaini: all Google DeepMind in the fixed-v1 byline |
| Original publication | First arXiv version: 2026-07-28 10:18:58 UTC. Historical catalog backfill, not a December paper/revision; earlier all-channel releases were not exhaustively searched |
| Author code | The [project](https://visual-prompt-engineering.github.io/) links VPCT data and task resources. VIPE algorithm execution code was not verified in the fixed paper/current project links; data is not algorithm source |
| Local adapter / key | `adapter: null`; `visual-prompt-engineering`; identity `multimodal-models:visual-prompt-engineering`; no operator |
| Local reproduction code | None created; literature review only |

## Original paper summary

### Background and changes

A ball-and-ramp problem may elicit different video-model behavior as a sketch or a realistic scene. VIPE optimizes the input rather than model weights: ideate edits, edit the image, optionally filter for fidelity, generate a video and evaluate the task. Object correspondence, count, layout and task logic must remain intact. Attractive edits that change collisions are not valid task-preserving variants. The claimed contribution is the systematic effect of this intervention, not invention of the borrowed editor or ACE framework.

```mermaid
flowchart LR
 X[Original image and task text] --> I[Ideate logic-preserving edits]
 I --> E[Editor samples image variants]
 E --> F[Optional quality and fidelity filter]
 F --> V[Video generation]
 V --> R[Task autorater]
 R --> A[ACE-only closed-loop feedback]
 A --> I
```

<!-- paper-figure:start -->
### Original paper figure

[![VIPE Figure 1 original example panels](assets/paper-figure-01.png)](https://arxiv.org/html/2607.25537v1#S1.F1)

Original fixed-v1 Figure 1 example bitmap showing abstract/realistic ball trajectories and number sorting; visually reviewed without generative edits. The HTML figure also has separately typeset workflow elements: this bitmap is not a whole-page screenshot, and the Mermaid diagram explains the workflow. Illustrated successes/failures are author examples, not local results. Image from the [original paper](https://arxiv.org/abs/2607.25537v1), copyright belongs to its authors; [provenance and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Equations and search protocol

Section 2 defines samples as image/text pairs $(x_i,t_i)$. Given $k$ reference samples and an ideation instruction, the ideator proposes edit text. The editor samples $m$ candidates for each image; an optional filter scores quality and fidelity to the original:

$$
t_{edit}\sim I(X,t_{ideate}),\qquad v_{i,j}\sim E(x_i,t_{edit}),\qquad v_i^*=\arg\max_{v\in V_i}S(v,x_i).
$$

The fidelity score $S$ is not a task-correctness oracle reading gold answers. Hand-designed realistic VPCT edits use Nano Banana Pro, with Gemini 3.1 Pro choosing among $m=5$ candidates and author checks against inadvertent task simplification. Automated freeform ideation uses Gemini 3.1 Pro, Nano Banana 2 editing and Gemini filtering; its ideator receives **no downstream task feedback**, so it is open-loop.

Section 4.2/Appendix E.2 adapt ACE to add, remove or replace one concept per edit and explore a tree with autorater feedback. Three levels use branching factors $(6,5,3)$; each node generates three reference videos and averages valid binary scores. Successful nodes stop expanding. A learned task-specific constitution guides re-exploration, with some thresholds adjusted by task difficulty, not one universal threshold. String rules do not replace the editor, semantic preservation or task scoring.

### Paper results

Section 3 repeats the VPCT dataset ten times, totaling 1,000 samples with 95% intervals: Veo 3.1 rises from 41.3% to 59.3%; Omni Flash from 56.3% to 67.5%. Unnatural-texture 3D ablations generally do not match realistic edits, supporting that depth alone is insufficient, not a universal causal law for every model/task.

Figure 3's solid bars select the best overall variant among 20 per task/split. Hatched bars use a **per-sample oracle best variant**, an upper bound rather than a deployable selector. Error reduction is not relative accuracy improvement: accuracy 20%→60% changes error 80%→40%, a 50% error reduction.

On VPCT, Section 5 reports 50.0% for 20-video majority voting on original prompts, 59.3% for one video with an already effective VIPE prompt, and 68.0% for VIPE plus 20 votes. Knowing an effective prompt differs from searching for one. Appendix F uses pass rate as a proxy for Maze/RushHour aggregation potential, without implementing a directly applicable majority-vote trajectory/sequence aggregator. Section 8's human scene-consistency ratings rise from 0% abstract to 59% fully realistic; consistency is not task accuracy.

No production online A/B is reported. These are author offline model/API benchmarks under stated protocols, not local measurements.

## Local review

### Data and code contract

No image editing, checkpoints/datasets, video generation, paid model calls, autorater, ACE search or local scores. Only fixed-v1/project evidence and the existing cost terminal are reviewed. No synthetic editing-success fixture stands in for video reasoning; accessible project data does not establish a released execution pipeline.

### Same-topic comparison

Both language versions of [Video models are zero-shot learners and reasoners](../2509.20328-video-zero-shot/README-en.md), in this batch's `generative-visual-task-solving` topic, were read. Zero-shot solving sends a task image/text directly to a fixed-weight video model and extracts answers under task-specific rules. VIPE adds an ideator, image editor and optional filter before generation; ACE also adds closed-loop feedback. Both can leave video-model weights unchanged, but external tool intervention is not pure input-output-demonstration ICL. Fidelity filtering, oracle outcome coverage and deployable selection are distinct. Numbers across different model versions, prompts and scoring protocols are not directly ranked.

### Full campaign and cost

The existing ledger batch `20261021-google-meta-review-and-two-components` already records exact identity `2607.25537` as `deferred`, `review_done=true`, terminal `not_reproduced_high_cost`, with automatic retry disabled. This catalog backfill preserves that closure and does not relabel old review as a new experiment.

Section 4 evaluates 18,160 videos in the automated VIPE experiment. Appendix B gives historical 720p, 8-second Veo 3.1 pricing of about USD 3.20/video and USD 0.40 for five image proposals plus filtering. Thus **18,160 × 3.20 = USD 58,112** estimates only that video component from the paper's historical configuration; editing/filtering and other experiments are additional. It is neither a current quote nor local spending. Cheaper than repeated video sampling does not mean an affordable full campaign.

One A100 or A30, or a local Mac, cannot support the complete multi-model, variant, repetition and editing matrix. **High cost: not reproduced, review DONE.** No model/data downloads, probes, reopened terminal task, automatic implementation queue or capability-ranking metrics.

### Sources

Reviewed fixed-v1 byline, official submission history, Sections 2–6/8–9, Appendix B, E.2 search configuration and F, project links and prior ledger terminal. No exhaustive appendix/revision/earlier-channel audit is claimed. HTML SHA256: `7941d2f1bb74be8efa0cc00a9c597a036e7274b306c7aab981bb04b48b8e0316`. The old review's explicitly labeled paraphrase-receipt hash is not substituted for this raw HTML fingerprint.
