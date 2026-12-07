# December 7, 2026 paper scan and CPU components

<!-- source-sha256: 33b2b1b7eeee72726c5e39266a2d87930ac31203f6291d1e419fe14b60365796 -->
[简体中文](../../../research-audits/dec07-latest/README.md)

This intake adds four CPU L1 components, four paired write-ups with original figures, 16 bilingual questions and four topic deep-dive updates. Cost review closed the full experiments as too costly to reproduce.

| Paper | First public date | Executed component |
| --- | --- | --- |
| [Commitment Tuning / GARL](../../../post-training/2604.25907-commitment-tuning/README-en.md) | April 28, 2026 on arXiv, revisited by Google on December 4 | Tsallis loss, samplewise leave-one-out baseline and answer-path gradient |
| [Mini-Frontier-Lab](../../../agent-research/mini-frontier-lab/README-en.md) | December 6, 2026 from public author evidence, day precision | Frontier-gap, pass@1 and pass@2 aggregation of graded results |
| [GRID](../../../foundation-models/2612.06029-grid-masked-decoding/README-en.md) | December 3 on arXiv, announced December 4 | Modularity denoising, effective resistance and single-step unmasking selection |
| [Ark](../../../foundation-models/2612.06276-ark-attention/README-en.md) | December 3 on arXiv, announced December 4 | Causal readout of the exponential KV cache and recurrent state under supplied hard routes |

## Source coverage

We checked 12 arXiv categories with an overlap starting November 27. All 12 /new listings parsed completely. One /recent listing was truncated. The announcement views contained **5,871 identities**. Both Atom queries paginated to their reported end, yielding **5,148 observed identities**, including 1,309 that were absent from the previous capture. Facts changed for 82 shared identities. The request used lastUpdatedDate, while the feed echoed submittedDate, leaving coverage of older revisions unresolved. December 4 was the latest observed announcement, and 14:13:15 UTC on December 4 the latest observed first submission in Atom. This was a bounded intake. The review watermark remains **November 15, 2026**, with the next overlap still starting November 27. [Source receipts](../../../research-audits/dec07-latest/source-coverage.json) · [Atom identity index](../../../research-audits/dec07-latest/metadata-index.json)

The [Google source review](../../../research-audits/dec07-latest/google-primary-review.json) records why GARL was backfilled and preserves limitations for other leads. The [Meta and industry source review](../../../research-audits/dec07-latest/meta-primary-review.json) distinguishes the production gains in Meta Long Memory, where the control comparison is unavailable, from the offline-only DUL results. Shopee disclosed PDP A/B groups and metrics across six regions and remains a candidate for future intake. SARA is a new code release for an older paper.

## Execution evidence

The [portable source proof](../../../research-audits/dec07-latest/frozen-sources.json) binds eight files at commit `1e4b89db97e15ae44563ef3feb3c748b0d5dd42d`. The [raw CPU output](../../../research-audits/dec07-latest/raw-cpu.json) records all four components at seeds 42, 43 and 44, with 0.054 seconds in the timed diagnostic region. Inputs were small and synthetic. This run used no model or training data downloads, model API calls, training, GPU, production traffic, or Evolve integration. Two earlier runs stopped on runner contract errors before producing batch output. [Execution attempts](../../../research-audits/dec07-latest/execution-attempts.json) · [Fixed intake and cost decisions](../../../research-audits/dec07-latest/task-scope.json)
