# HFE: Separate “right at least once” from “right every time”

<!-- source-sha256: f21512773f5cd378d8e3eef2e92de563687b341ab827e0647a3087c4becef635 -->

[简体中文](README.md)

> `component_only` / L1 CPU evaluator-side mathematics. No evaluated model, LLM judge, real questions or agent is present. This is not an HFE score, capability reproduction or Evolve evidence. The complete campaign is **not reproduced for high cost, review DONE**, without automatic retries.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Humanity’s First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf), the official 2026-11-24 report pinned by the snapshot SHA256 below. No arXiv identity was verified; none is invented. |
| Institution | First author Oran Kelly, Google DeepMind; the byline also includes Google Cloud and Google Research, verified on page 1. |
| Original publication date | **2026-11-24**, on the report cover and [official Google announcement](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/). Day precision only; exact UTC unavailable, `published_at: null`. PDF creation metadata is not publication evidence. |
| Announcement / discovery | Announced 2026-11-24; backfilled from official report/announcement on 2026-11-29, not a new first publication or arXiv announcement that day. |
| Author code | No independently verified author source repository found. The report and announcement link the [public Kaggle question subset](https://www.kaggle.com/datasets/deepmind/hfe-public) and [leaderboard](https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard). Dynamic pages exposed no readable file list; a possible bundled harness was not verified. “Not verified” does not mean “definitely not released.” |
| Local adapter / key | `adapter: null`; key `hfe`; `auto_research.foundation_models.hfe.diagnostic`. |
| Local reproduction code | `src/auto_research/foundation_models/hfe.py`; `tests/test_nov29_hfe_components.py`. |

## Original paper summary

### Motivation and main changes

One success does not establish consistency across repeated calls and surface variants. HFE groups elementary tasks into four-prompt families: one seed and three variants preserving sub-ability, logic and difficulty, **not necessarily the answer**. The final 136 families contain 544 prompts: 316 text-and-image and 228 text-only, across 20 subcategories. 112 prompts/28 complete families are public; 432 prompts/108 families remain private.

The authors developed a taxonomy from shared failure cases, authored new tasks and required calibration models to fail at least once. 315 five-prompt families underwent a three-of-four-human correctness filter, ambiguity/reference QA and variant standardization, leaving 136 four-prompt families. Humans answered seeds only, not repeated trials of every variant. This adversarially selected collection exposes blind spots; it is not an estimate of failure prevalence in ordinary requests.

```mermaid
flowchart LR
 A[New seeds and task-preserving variants] --> B[Calibration failures and human QA]
 B --> C[136 four-prompt families]
 C --> D[Six zero-shot single-turn responses per prompt]
 D --> E[Isolated judge checks reference answers]
 E --> F[Prompt any-success and all-correct estimators]
 F --> G[Joint family reliability and gap]
```

<!-- paper-figure:start -->
### Original paper figure

[![HFE Figure 3: capability ceiling, prompt reliability and family reliability for one model](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf#page=7)

Original image from the [paper](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf#page=7), page 7 **Figure 3**, with the complete figure and caption; only unrelated prose/whitespace was cropped, followed by visual inspection. [Provenance and hashes](assets/provenance.json). Values are the authors’ Gemini 4 Carbon high-effort results, not local measurements. Copyright **©2026 Google. All rights reserved**; the public dataset’s CC-BY-4.0 license does not license the paper figure. 图片来自[原论文](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf#page=7)，版权归原作者所有。
<!-- paper-figure:end -->

### Core equations

Each prompt has $n=6$ sampled responses and $c$ correct responses; the primary setting is $k=4$. Eq. 1 uses **without-replacement combinatorial estimators**, not $(c/n)^k$:

$$
P_{\mathrm{any}}(c)=1-\frac{\binom{n-c}{k}}{\binom nk},\qquad
P_{\mathrm{all}}(c)=\frac{\binom ck}{\binom nk},\qquad pass@1=c/n.
$$

A binomial coefficient is zero if its upper argument is below $k$. Eq. 2 for a four-prompt family $f$ is:

$$
family\ pass@k(f)=1-\prod_{j=1}^{4}(1-P_{\mathrm{any}}(c_{fj})),\qquad
family\ pass^{k}(f)=\prod_{j=1}^{4}P_{\mathrm{all}}(c_{fj}).
$$

The former requires **any one** success among $4k$ draws, not one success for every variant. The latter requires all $k$ draws for each of the four prompts to be correct. The Family Reliability Gap is their difference, computed per family before macro-averaging. `family pass^1` isolates one-draw variant invariance. Bootstrap whole families, not individual correlated variants. Table 4 uses a special Wilson interval for saturated family ceilings. Local code provides only explicitly configured family-clustered percentile bootstrap, not that Wilson column; a degenerate interval does not establish certainty.

### Reported offline and online results

At the highest tested reasoning settings in Table 4’s 18-model comparison, GPT-6.2 Astra obtains pass@1 **97.8%±1.5** and family pass^4 **92.4%±4.3**; Gemini 4 Neon obtains **96.8%±1.5** and **85.8%±5.8**. Both family ceilings are 100%. These are the paper’s 95% interval half-widths and configurations, not local measurements; overlapping intervals do not establish a significant rank difference. Family gaps across 18 models range from 7.6 to 80.1 percentage points.

In §4.6 two model judges attribute 73% and 72% of wrong answers to visual perception. Both judges are also evaluated models; manual spot checks are not comprehensive human causal annotation. In §4.3, increasing Gemini 4 Carbon effort from low to high changes Math/Algorithmic family reliability from 55.1% to 97.5%, versus 66.8% to 69.9% for Vision. More reasoning does not resolve every perception failure. No production online A/B or tool-agent workflow evaluation is reported.

## Local implementation and limits

### Data contract and code mapping

`prompt_metrics` implements Eq. 1; `family_metrics` Eq. 2; `summarize_families` macro-averages complete four-prompt families; `family_cluster_intervals` resamples whole families with replacement. Callers supply correctness counts already independently established on the evaluator side, with integer $0\le c\le n$. The module has no questions, reference answers, generator, automated judge or answer selection. An evaluated actor must not read gold; there is no evaluated actor in this run.

Neither public questions nor the private holdout were downloaded. Explicit n/k values can test the equations; only the default 6/4 matches the main paper setting. The bootstrap RNG, default 2000 replicates and linear percentile interpolation are local operational settings absent from the report, not a bitwise reproduction of its confidence intervals.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.hfe import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_nov29_hfe_components.py -q
```

### Checks, negative controls and boundaries

Diagnostic input contains correctness counts for four **teaching-control families**, not fabricated model outputs. For example, `[5,6,6,6]` yields family ceiling 1 and all-correct floor 1/3; `[0,6,6,6]` still has ceiling 1 but floor 0. This illustrates metric semantics, not model quality. Seeds change only bootstrap resampling of the same controls; three seeds are not independent capability trials.

Independent tests exhaust small without-replacement subsets and four-prompt joint events, including zero/perfect cases, a failed variant, multiply-before-average, permutation invariance and whole-cluster resampling. They reject bool/fractional/out-of-range counts, incomplete families, invalid n/k, non-CPU devices and invalid seeds. CPU mathematics needs no GPU receipt.

HFE passed every check on CPU seeds 42/43/44 using frozen source `f3318a8a1c801103a16138d460e80adee0558a32`. The [curated component results](metrics/component-cpu-seeds42-44.json) and [raw run](../../research-audits/nov29-latest/raw-cpu.json) retain per-seed checks and source fingerprints. The **measured total of approximately 0.0087 seconds** covers both HFE and APEX CPU components, each with three seeds; it is not HFE-only timing. This measures small mathematical kernels, not model evaluation, the complete HFE campaign or GPU performance.

### Same-topic comparison

We read [ProEval](../2604.23099-proeval/README.md), also in `evaluation-and-evidence`. ProEval builds a GP prior from other models’ historical item scores, actively selects the next observation and estimates overall performance. HFE defines joint repeated-call and variant reliability over complete task families, without active selection. Selecting only failure-prone families and averaging changes HFE’s estimand: failure discovery is not representative population scoring. Both local entries are explicit evaluator-side mathematics, without measured model evaluation or call savings.

### Full-campaign cost decision

§3.3 requires 544 prompts×6 responses=3264 generations per configuration; Table 4’s 18 configurations total 58,752. Appendix Table A1 includes 29 models/52 reasoning configurations, totaling **169,728 generations**, plus LLM grading, failure attribution and cross-judge audits. §4.7 fits 2PL IRT on 84,864 outcomes from an earlier 26-configuration release-selection pool; these are not simply added to the total because overlap is unspecified.

432 prompts are private, and multiple closed models/effort settings depend on paid APIs; one A100/A30 or a Mac cannot replace these services and holdout. Exact total fees/time are unreported; no dollar or GPU-hour estimate is invented. The complete campaign is **not reproduced for high cost, review DONE**: `not_reproduced_high_cost`, `full_experiment_review_done=true`. No model/dataset download, paid calls, exploratory run, automatic retry or implementation queue. The small-integer CPU kernel is a separate bounded delivery, not a reopening of the full campaign.

### Source verification

Official 28-page report snapshot SHA256: `85e79e40d23a12f8834e6f3e8608cf698388b4a9aa9570a13ce2548ff0623ba5`. Main text and appendix were read; equations pp. 6–8, costs pp. 8/16/23, complete Figure 3 caption visually checked. The URL has no revision number, so date and content hash pin the reviewed snapshot; it is not called “v1.” The official Google announcement dates and directly links the report. Exact UTC and author-code availability remain unverified rather than inferred from reposts. This is a historical official-report backfill discovered 2026-11-29, without advancing the repository review watermark or claiming exhaustive coverage.
