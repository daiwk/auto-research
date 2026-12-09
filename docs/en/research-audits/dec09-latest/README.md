# December 9, 2026 paper scan and CPU components

<!-- source-sha256: 332b8fd49b966da93e6b13c45e5f0f187901ebc701ed0ab00016a55287ec42e3 -->
[简体中文](../../../research-audits/dec09-latest/README.md)

This intake delivers four CPU L1 components from the December 7–9 announcements. Each paper has paired write-ups, an original figure, four bilingual questions and a topic deep dive. The full training and evaluation campaigns exceed the single-accelerator or local Mac budget, and their cost review is closed.

| Paper | Submission and announcement | Executed component |
| --- | --- | --- |
| [Google self-training sample efficiency](../../../post-training/2612.10086-self-training-efficiency/README-en.md) | Submitted December 6 and announced December 8 | Fixed 8/8 split, reward variance per thousand tokens and IID mixed-group probability |
| [Meta GazeWAM](../../../foundation-models/2612.06653-gazewam/README-en.md) | Submitted December 4, announced December 7 and new assets released December 8 | Reach, object selection and false-reach metrics from given wrist tracks |
| [OSCP](../../../agent-research/2612.13675-oscp/README-en.md) | Submitted December 8 and announced December 9 | Ordered suffix labels, group weights and masked auxiliary loss |
| [Recover, Then Reinforce](../../../post-training/2612.09450-rtr-davpo/README-en.md) | Submitted December 6 and announced December 8 | Long- and short-horizon DAVPO credit from supplied scores |

## Source coverage and production evidence

All 24 receipts from the official new and recent listings in 12 categories parsed completely. Their rolling listings contained **5,114 announcement identities**. Both Atom queries reached their final pages and jointly yielded **7,686 identities** from the November 27 overlap floor. Of these, 1,589 were absent from the prior observation and 154 shared identities changed title or time fields. December 9 was the latest announcement. The latest Atom first submission observed was December 8 at 18:59:59 UTC. The requested filter was lastUpdatedDate and the returned title echoed submittedDate, leaving older revision coverage unresolved. The **November 15, 2026** review watermark remains in place. [Source receipts](../../../research-audits/dec09-latest/source-coverage.json) · [Atom identity index](../../../research-audits/dec09-latest/metadata-index.json)

JD.COM's GRAM-RR reports nine days of production search A/B testing across a total of 5% of live traffic. The full system increased CTR by 0.30% and ad revenue by 1.15%. OPERA reports a joint production video-feed comparison with a 13.36% increase in effective consumption page views. The report's institutional affiliation and precise traffic allocation remain unresolved. Both are recorded as leads for later intake. Versions 2 and 3 of the previously cataloged Shopee ODT paper were withdrawn on arXiv. The latest version says company review is required. The previous local record remains bound to historical v1. [Google source review](../../../research-audits/dec09-latest/google-primary-review.json) · [Meta, industry and withdrawal review](../../../research-audits/dec09-latest/meta-primary-review.json) · [Latest Shopee ODT version](https://arxiv.org/abs/2612.04447v3) · [RTR source review](../../../research-audits/dec09-latest/root-primary-review.json)

## Execution evidence

All 12 CPU diagnostics passed for four components at seeds 42, 43 and 44, taking about 0.060 seconds in the timed region. Synthetic controls cover constant rewards, tied object choices, reversed transitions and zero reliability. The maximum DAVPO difference from the direct sum reference was below 1e-12. The run used small local arrays, with zero model or training-data downloads, model API calls or CUDA paths. [Fixed scope and cost decisions](../../../research-audits/dec09-latest/task-scope.json) · [Eight-file Git proof](../../../research-audits/dec09-latest/frozen-sources.json) · [Raw CPU output](../../../research-audits/dec09-latest/raw-cpu.json)
