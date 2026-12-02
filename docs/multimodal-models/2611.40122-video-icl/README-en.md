# Video ICL: visual task learning from context with fixed video-model weights

<!-- source-sha256: 899b7ebccfb6a2edd4af850d79b1261f73649eb9f7166bccc032e352272579b1 -->

[简体中文](README.md)

> Historical coverage backfill. CPU `l1_mechanism` prompt-metadata/evaluation components only, not a video generator, task capability or deployable selector. The full commercial API campaign is high cost: not reproduced, review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Video models are in-context learners, arXiv 2611.40122v1](https://arxiv.org/abs/2611.40122v1); [fixed v1](https://arxiv.org/html/2611.40122v1); [author project](https://video-in-context-learning.github.io/) |
| Authors / institution | Andreas Hochlehnert, Thaddäus Wiedemer, Paul Hayes, Thomas Kipf, Been Kim and Robert Geirhos; all six Google DeepMind in the fixed-v1 byline; the first two are joint leads |
| Original publication | **2026-11-29 22:34:50 UTC**, arXiv v1. December1 is the category announcement and the PDF header's typesetting date, not a replacement for first publication. December2 is this historical backfill |
| Author code | No method execution repository found in the inspected fixed paper/current [project links](https://video-in-context-learning.github.io/). Demonstrations and an author's personal GitHub do not establish complete code release; no global absence claim |
| Local adapter / key | No full adapter; `video-icl`, identity `multimodal-models:video-icl`; no Evolve integration |
| Local reproduction code | [multimodal_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/multimodal_models), module `video_icl.py`; `tests/test_video_icl.py` |

## Original paper summary

### Motivation and changes

The paper supplies task text, an image/video query and visual examples to off-the-shelf Gemini Omni1.1 and Seedance2.5, without weight updates, adapters or architecture changes. Its operational ICL criterion is reduced task error with context, not identification of an internal learning mechanism. Examples may disambiguate formats or help execute rules; shot trends alone do not fully separate task recognition from task learning.

Section3 explores32 feasible combinations of editing/inpainting/extension/generation and separate-file, spatial or temporal layouts. Zero-shot text already specifies the color rule. More examples in a fixed720p grid reduce query resolution and may interfere; common evaluation resolution does not remove generation-time pixel-budget differences.

```mermaid
flowchart LR
 T[Task text and demonstrations] --> G[Fixed-weight commercial video model]
 Q[Image or video query] --> G
 G --> V[Repeated generated videos]
 V --> R[Explicit query region only]
 R --> E[Task-specific scoring and paired-query statistics]
 E --> O[GT oracle evaluation bound only]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure1: examples and chromatic-task scaling](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40122v1#page=2)

Image from the [original paper](https://arxiv.org/pdf/2611.40122v1#page=2); copyright belongs to its authors. Figure1 and its complete caption were directly rendered/cropped from fixed-PDF page2 and visually checked, not redrawn. [Provenance, crop and SHA256](assets/provenance.json). Videos, intervals and power-law fits are author results, not local CPU metrics.
<!-- paper-figure:end -->

### Equations and statistical contract

Chromatic scramble v1 (Eq.1) defines an8-bit RGB target:

$$
r'=255-b,\qquad g'=g,\qquad b'=(r+128)\bmod256.
$$

Appendix E.1 additionally specifies v2 as $(r,(b+128)\bmod256,255-g)$ and v3 as $((g+128)\bmod256,255-r,b)$. These produce targets, not model predictions. I2I uses50 OpenImages nature images; V2V uses the first50 eligible DAVIS2017 videos after excluding clips containing minors, clipped to24 frames. Demonstrations are sampled without replacement from the other49 queries, never the query scene itself.

Appendices B/E.1 score only the query region, removing context/prefixes and repeated tail padding. Settings share the smallest common resolution through Lanczos downscaling. I2I uses the query region's final frame and RGB/255:

$$
e_{I2I}=100\frac{\operatorname{MSE}(\hat I,I)}{\operatorname{MSE}(I_{orig},I)},\qquad
e_{V2V}=\frac{100}{24}\sum_{t=1}^{24}\frac{\operatorname{MSE}(\hat I_t,I_t)}{\operatorname{MSE}(I_{orig,t},I_t)}.
$$

V2V averages framewise ratios, not pooled MSE ratios. No-op equals100%, a correct target0%, and errors may exceed100%. Unbounded errors pool queries/attempts with IQM, trimming25% from each tail. Bounded[0,1]/binary errors use ordinary means. Missing API generations require completion reporting, not silent success. Reported completion ranges are85.3%–100% for Omni and90.9%–100% for Seedance; the authors check that100% imputation preserves trends. The local kernel neither drops nor imputes missing values implicitly.

The95% intervals use9,999 query-cluster bootstrap draws: resample the same query IDs jointly over all $C$ shot conditions, retaining all attempts. With $d_k^{(b)}=\hat y_k^{*(b)}-\hat y_k$ and $\bar d^{(b)}=C^{-1}\sum_jd_j^{(b)}$:

$$
\tilde y_k^{*(b)}=\hat y_k+\sqrt{\frac C{C-1}}\left(d_k^{(b)}-\bar d^{(b)}\right).
$$

Use2.5/97.5 percentiles, clipping only binary intervals to[0,1]. These centered intervals target comparisons between shot conditions, not independent-attempt marginal uncertainty. Power-law fits use positive shots only in log2 space. Figure1's two-sided flat-slope test uses a query-bootstrap slope standard error; it is not production A/B or significance on every task.

### Published evidence

In Table1 I2I, one shot improves over zero shots in31/32 formats; four shots further improve over one in28/32 I2I and20/32 V2V formats. Figure1B reports −5.9% relative error per doubling of shots, $R^2=0.86$, $p<0.001$, not a universal5.9-percentage-point improvement.

Section4 tests normals, depth, pose, object segmentation, mazes, physical simulation, VBVR-Pro and cellular automata. Most tasks have a context setting better than zero-shot, but depth gains are smaller, VBVR-Pro intervals still overlap zero-shot at five shots, and some curves are U-shaped. VBVR-Pro uses model-specific interaction formats, not fully matched prompts for model ranking. The authors acknowledge performance below specialized systems. Appendix D's separate Wan2.1 continuation-scoring result is197/198,99.49%, with exact two-sided binomial $p<0.001$ against chance1/3; it is not this CPU kernel or a local video-ICL model. No production online A/B is reported.

Section5/Appendix F's oracle best-of-N uses GT: normalize each query by its own no-op MSE, average subset minima, then take the **mean across queries, not IQM**. More context steepens BoN curves in the studied controlled tasks, termed superadditive scaling. Deployment still requires a separate verifier without GT; the bound does not establish that such a verifier finds the best video.

## Local reproduction

### Data contract and mapping

| Function | Preserved definition and limit |
| --- | --- |
| `chromatic_scramble` | Exact uint8 v1/v2/v3 target transforms; no model |
| `QueryRegion` / `extract_query_region` | Explicit caller-supplied half-open time/row/column bounds; reject overflow, never infer packing/prefix/padding |
| `lanczos_downscale` | Explicit common width/height, downscale only; no automatic alignment |
| `normalized_mse` | I2I final frame;24-frame aligned V2V framewise ratios; reject zero denominators rather than invent epsilon |
| `aggregate_errors` | IQM requires flattened count divisible by4 because source rounding is unspecified; bounded/binary means accept arbitrary nonempty counts |
| `query_cluster_ci` | Joint query resampling and Morey adjustment; revalidate IQM count after every ragged resample;9,999 draws by default |
| `oracle_best_of_n_bound` | At most10 supplied MSE attempts/query; exact enumeration of at most252 subsets; bounds only, no chosen index/video or deployable policy |

No commercial generator, video decoder, complete prompt packer, dataset sampler, semantic scorer, slope-significance code or Wan model is supplied. The caller supplies real query metadata, common resolution and alignment. CPU-only rejects CUDA/MPS and requires no GPU validation. Neither color transforms nor synthetic errors establish video ICL. GT is isolated to an evaluator-only function, never an evaluated agent/model or Evolve operator.

### Controls and results

The54 unit tests cover color boundaries, explicit copy/crop, final-frame I2I, framewise V2V (teaching62.5%, versus pooled40%), IQM versus binary means, an independent Morey numerical oracle, ragged attempts, subset enumeration/normalization order and rejection of missing/NaN/out-of-bounds/zero-baseline/wrong-device inputs. CPU seeds42/43/44 at frozen commit `f910f6a8f3bcf2e4cd55d8a8bf8ee92f776d6695` pass all six controls, taking0.0766 seconds total in the shared runner, not video-model latency: teaching no-op100%, exact0% and oracle n=4 mean30%, using199 bootstrap draws for the small diagnostic (public function default9,999). [Three-seed L1 metrics](metrics/component-cpu-seeds42-44.json) and the [shared raw receipt](../../research-audits/video-icl-backfill/raw-cpu.json) bind the frozen sources. These small-array controls are not generation success rates or model gains. No separate component timing, capability ranking or Evolve promotion is claimed.

### Same-topic comparison

Within `generative-visual-task-solving`, [Video zero-shot](../2509.20328-video-zero-shot/README-en.md) uses closed Veo generation without input-output demonstrations; this paper tests contextual adaptation with unchanged weights. [GenCeption](../2607.09024-genception/README-en.md) changes weights through post-training, while [VIPE](../2607.25537-visual-prompt-engineering/README-en.md) edits inputs: distinct adaptation axes, not matched capability evidence merely because all emit pixels. The zero-shot Chinese/English write-ups were read for the primary comparison. Its pass@10 coverage and this paper's oracle MSE bound are neither deployable selectors nor the same scoring unit.

### Full-campaign cost

**High cost: not reproduced, review DONE**, terminal `not_reproduced_high_cost`. Appendix F Figure4 alone uses50 queries×10 attempts×10 positive shots=5,000 Omni videos. Extended Figure11 uses about5,500 Omni videos (approximately USD3,000) and2,000 Seedance videos (approximately USD8,000) per dataset, before other task/format/control matrices. Appendix A reports historical VideoArena rates of USD9.64/generated minute for Omni and USD40.82 for Seedance, while actual Seedance Replicate billing is USD58.06/minute. Experiments ran in October–November2026 at720p/24fps. These are not current quotes, local spending or inferred local GPU-hours.

One A100/A30 or a Mac does not fund the full API campaign. Paid calls, weight/data downloads and full-model experiments remain zero. Only small-array CPU controls are implemented, without automatic retry, capability ranking or an automatic full-implementation queue.

### Sources and coverage

Read fixed-v1 page1, Sections2–6, Appendices A–C, D's results/scoring definitions, E.1 and F; not every generated video or all task appendices was re-evaluated. PDF SHA256: `9449ec8956e560a15939c73659e632b3627570333e97aa0f87514c0a85edef3f`; HTML: `c00c701efabbdf8d799cf14e794b95511b335926950ff91f813728162a07d04f`. December1 metadata capture was not formal intake. This closes that historical coverage gap, not a December2 first release, revision or code release.
