<!-- source-sha256: 88167139aa5f2642a00fcab1e1ca4d61576423e419fe561518ec58ff65b08f79 -->
# Generative visual task solving

[Chinese](../../multimodal-models/visual-task-solving.md)

Video models can output perception, transformation, and reasoning answers as pixels, rather than only generate attractive content. This direction belongs under multimodal models. It overlaps with world modeling, but producing a task answer does not necessarily involve action conditioning or closed-loop control.

## Four routes, not one capability leaderboard

| Route | Paper | Intervention | Local evidence |
| --- | --- | --- | --- |
| Contextual examples | [Video ICL, November29,2026](../../multimodal-models/2611.40122-video-icl/README-en.md) | Input-output examples for frozen models; no parameter updates | CPU color transforms, explicit query regions, and statistical evaluators; no generated videos |
| Visual prompt engineering | [VIPE, July28,2026](../../multimodal-models/2607.25537-visual-prompt-engineering/README-en.md) | External editing/filtering changes the visual representation; ACE can use task feedback | Literature and cost review; no tool-loop implementation |
| Trained task adaptation | [GenCeption, July10,2026](../../multimodal-models/2607.09024-genception/README-en.md) | Supervised post-training converts a video backbone into single-step perception | Literature and cost review; no backbone training |
| Zero-shot solving | [Video Zero-Shot, September24,2025](../../multimodal-models/2509.20328-video-zero-shot/README-en.md) | Task images and text directly prompt a frozen video generator | Literature and cost review; no Veo calls |

All four complete campaigns are **not reproduced because of cost (review DONE)**, without automatic retries. A CPU evaluator does not reproduce a proprietary model's ICL capability. Ground-truth oracle best-of-N is an evaluation bound, not a deployable selector. Paper scores from different models, tasks, raters, and sampling budgets are not directly ranked.

## Earlier related work

This is a bounded review of eight historical leads, not an exhaustive history. Three papers in the table above are historical formal backfills; the remaining references have distinct states:

| Work | Relation | Catalog state |
| --- | --- | --- |
| [Frozen Forecasting, July18,2025](../../multimodal-models/2507.13942-frozen-forecasting/README-en.md) | Future trajectories and distributional evaluation on frozen features, not example-conditioned video learning | Already formally catalogued; linked only |
| [From Generation to Generalization, June8,2025](https://arxiv.org/abs/2506.07280v1) | Few-shot LoRA adaptation of video diffusion requires parameter updates | External reference only; no new local implementation or reproduction claim |
| [Video Diffusion Transformers are In-Context Learners, December14,2024](https://arxiv.org/abs/2412.10783v1) | Example conditioning and task adaptation; the title does not establish update-free ICL | External reference only |
| [Video In-context Learning, July10,2024](https://arxiv.org/abs/2407.07356v1) | Earlier autoregressive demonstration continuation and scaling | External reference only |
| [Video Prediction Models as Rewards for Reinforcement Learning, May23,2023](https://arxiv.org/abs/2305.14343v1) | Latent video likelihood as an RL reward: a different use, not ICL | External boundary reference only |

The [related-paper audit](../../research-audits/video-icl-backfill/related-paper-review.json) records fixed versions, first-publication timestamps, affiliations, and source fingerprints. External references are not implemented catalog entries or automatic delivery work.

## Reading and reuse

- [Topic learning card](../learning/paths/multimodal-models/generative-visual-task-solving.md): parameter updates, input information, and scoring boundaries.
- [Cross-paper deep dive](../learning/deep-dives/multimodal-models/generative-visual-task-solving.md): interventions, evidence, and cost across the four papers.
- [Local Video ICL component](../../multimodal-models/2611.40122-video-icl/README-en.md): caller-supplied RGB arrays and errors only; no video-model invocation or Evolve capability ranking.

## Why this backfill was needed

Video ICL metadata had been captured, but no formal catalog entry or substantive review closure existed. An unchanged v1 or earlier capture cannot justify skipping it. Source deduplication, formal cataloguing, method review, component execution, and full-campaign status are now explicitly separated, with an accounting gate for manual capture-only exclusions.

Two other historical Google priority leads and one domain-eligibility lead remain explicitly open. They are not completed papers in this topic and do not advance the repository-wide watermark. The [bounded audit](../../research-audits/video-icl-backfill/capture-vs-catalog-audit.json) and [follow-up inventory](../../research-audits/video-icl-backfill/open-followups.json) retain their reasons.
