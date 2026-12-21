<!-- source-sha256: f8ebc02c6c631397f3b5bb94de23d1344f06efc2179f4587a4381a72ef03d6f4 -->
# December 21 latest-paper intake and bounded mechanisms

This intake continues from the December 17 overlap and scans through December 21. Three scheduled discovery runs completed successfully. The arXiv API matrices were exhausted and announcement pages were parsed through December 18. The latest capture contains 620 deduplicated candidates from the December 17 publication day. Candidate counts are recall evidence, not reviewed-paper counts.

The global review watermark remains **2026-12-18**. This is a latest-paper intake with source, cost and implementation evidence. It does not claim a new all-source selection closure.

## Disposition

- Six CPU L1 mechanism diagnostics
- Three high-cost review-only decisions
- Eighteen actual seed diagnostics across seeds 42, 43 and 44
- No model download, dataset download, paid API call or CUDA run

The six implementations cover hybrid retrieval, offline RLVR, recurrent-state compression, agent memory valuation, agent harness liveness and verifier metric auditing. The Meta-authored verifier paper received priority review. A Google-authored chemistry agent, a 27B/31B closed-book reasoning system and a mobile KV runtime were closed as review-only because their published configurations exceed the local bounded budget.

## Evidence

- [Coverage](../../../research-audits/dec21-latest/source-coverage.json)
- [Metadata queue](../../../research-audits/dec21-latest/metadata-index.json)
- [Primary-source receipts](../../../research-audits/dec21-latest/primary-source-receipts.json)
- [Implementation scope](../../../research-audits/dec21-latest/task-scope.json)
- [Verification](../../../research-audits/dec21-latest/verification.json)

## CPU mechanisms

- [AgreRank](../../../recommendation-components/2612.27849-agre-rank/README-en.md)
- [APEX](../../../post-training/2612.28864-apex-projection/README-en.md)
- [ReBasis](../../../foundation-models/2612.27979-rebasis-compression/README-en.md)
- [VAM memory selection](../../../agent-research/2612.29081-vam-memory-selection/README-en.md)
- [Livelock governor](../../../agent-research/2612.29384-livelock-governor/README-en.md)
- [Curse of Corpus audit](../../../post-training/2612.29403-curse-corpus/README-en.md)

Each implementation is an L1 mechanism diagnostic over explicit inputs. The runs do not establish complete model quality, production impact, Agent capability or Evolve eligibility.
