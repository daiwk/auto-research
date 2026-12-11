# December 11, 2026 paper scan and CPU components

<!-- source-sha256: adc4d0129628411a3f8d9e2d49ab9df1a225c6030058f8410a81765dd58d1eb2 -->
[简体中文](../../../research-audits/dec11-latest/README.md)

This intake delivers four CPU L1 components. Each has paired write-ups, an original figure, four bilingual questions and a topic deep dive. GRAM-RR carries forward a verified December 9 production lead. Cox-OPD is pinned to the v2 revision announced December 11. Cost review is closed for all four full training or evaluation campaigns.

| Paper | Submission and announcement | Executed component |
| --- | --- | --- |
| [Google DeepMind in-context continual learning](../../../agent-research/2612.16519-in-context-continual-learning/README-en.md) | Submitted December 10 and announced December 11 | Pseudo-regret decomposition of supplied actions and posterior payoffs for passive rock-paper-scissors |
| [AnyContrast](../../../foundation-models/2612.11604-anycontrast/README-en.md) | Submitted December 7 and announced December 8 | Forward contrastive objectives for different negative pools and a graded ranking loss |
| [JD.COM GRAM-RR](../../../recommendation-components/2612.12974-gram-rr/README-en.md) | Submitted December 8 and announced December 9 | Retrieval alignment and relative preference losses from given intent and item embeddings |
| [Cox-OPD](../../../post-training/2612.12553-cox-opd/README-en.md) | Submitted December 8 and announced December 9, with v2 announced December 11 | Survival weights and the clipped objective on fixed rollouts |

## Source coverage and production evidence

All 24 official new and recent listings parsed completely across 12 categories, with **4,936 announcement identities**. The two Atom queries reached their last pages from the November 27 overlap floor and returned **9,081 identities**. The current capture adds 1,395 to the December 9 inventory, and titles or timestamps changed for 189 shared identities. The latest announcement was December 11. The latest first submission observed in Atom was December 10 at 18:59:59 UTC. The requested filter was lastUpdatedDate and the feed title echoed submittedDate. Coverage of older revisions remains unresolved. The review watermark is **November 15, 2026**. [Source receipts](../../../research-audits/dec11-latest/source-coverage.json) · [Atom identity index](../../../research-audits/dec11-latest/metadata-index.json)

GRAM-RR reports a nine-day request-randomized A/B experiment across 5% of live search traffic in total. The full system raised CTR by 0.30% and ad revenue by 1.15%. The production comparison covers retrieval and ranking as a package. The local results cover the retrieval losses. Two production controls from NetEase Cloud Music's OneModel are recorded as leads for later intake. [Industry evidence](../../../research-audits/dec11-latest/other-primary-review.json) · [Google source review](../../../research-audits/dec11-latest/google-primary-review.json) · [Meta source review](../../../research-audits/dec11-latest/meta-primary-review.json) · [Cox-OPD source review](../../../research-audits/dec11-latest/root-primary-review.json)

## Execution evidence

All 12 CPU diagnostics passed at seeds 42, 43 and 44 for the four components. The timed region took about 0.082 seconds. Small synthetic arrays exercise additive decomposition, negative exclusion, score order and prefix accumulation. The source review downloaded paper and figure files. Execution did not require models, datasets, APIs or CUDA. [Fixed scope and cost decisions](../../../research-audits/dec11-latest/task-scope.json) · [Git source proof](../../../research-audits/dec11-latest/frozen-sources.json) · [Raw CPU output](../../../research-audits/dec11-latest/raw-cpu.json)
