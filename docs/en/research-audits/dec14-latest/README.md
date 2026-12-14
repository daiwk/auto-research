# December 14, 2026 paper scan and CPU components

<!-- source-sha256: c315e20b3efe198cdd6263e03fbcb2e0dc5262de27358a9dc3018e3d75a97655 -->

[简体中文](../../../research-audits/dec14-latest/README.md)

Three CPU L1 components are delivered with paired write-ups, original figures, four bilingual questions per paper and topic deep dives. CEMA comes from the December 14 announcements. MAGE and OneModel carry forward leads observed on December 11.

| Paper | Submission and announcement | Executed component |
| --- | --- | --- |
| [Google DeepMind MAGE](../../../foundation-models/2612.17342-mage-rulers/README-en.md) | Submitted December 10 and announced December 11 | Likelihood and fixed scale grid over supplied rulers |
| [AMAP CEMA](../../../recommendation-components/2612.18101-cema/README-en.md) | Submitted December 11 and announced December 14 | Explicit negatives and behavioral weighted InfoNCE |
| [NetEase Cloud Music OneModel](../../../recommendation-components/2612.16518-music-onemodel/README-en.md) | Submitted December 10 and announced December 11 | Deduplicated retrieval reward, valid-group advantages and expansion masking |

## Source coverage and production evidence

All 24 official new and recent listing receipts parsed completely for 12 arXiv categories, totaling **4,955 announcement identities** across the rolling views. Both Atom queries reached their last page from the November 27 overlap floor and returned **9,715 identities**. The capture adds 634 relative to December 11 and 84 shared titles or timestamps changed. The latest announcement was December 14. The latest first submission observed in Atom was December 11 at 18:59:59 UTC. The request used lastUpdatedDate and the feed title echoed submittedDate, leaving older revision coverage unresolved. The review watermark is **November 15, 2026**. [Source receipts](../../../research-audits/dec14-latest/source-coverage.json) · [Atom identity index](../../../research-audits/dec14-latest/metadata-index.json)

CEMA reports a five-day production A/B with 9% of homepage traffic per arm. The complete added channel raised card impression-level CTR by 2.94%, and the paper reports three months at full traffic. OneModel reports 14-day production comparisons, with Main Search CTR up 0.32% and MusicMind Effective Consumption Rate rising from 28.37% to 33.81%. Meta's HACE is a December source event for a manuscript first published in October. Leads outside the three implementations have separate source records. [Industry evidence](../../../research-audits/dec14-latest/industry-primary-review.json) · [Google and Meta source review](../../../research-audits/dec14-latest/priority-primary-review.json)

## Execution evidence

Three components passed nine synthetic CPU diagnostics at seeds 42, 43 and 44. The timed region took about 0.043 seconds and the source proof binds seven execution files. Cost review is closed for full training and production trials. Execution required zero model or dataset downloads, APIs or CUDA paths. [Fixed scope and cost decisions](../../../research-audits/dec14-latest/task-scope.json) · [Git source proof](../../../research-audits/dec14-latest/frozen-sources.json) · [Raw CPU output](../../../research-audits/dec14-latest/raw-cpu.json)
