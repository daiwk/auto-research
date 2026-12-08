# December 8, 2026 paper scan and CPU components

<!-- source-sha256: fa3c1b433c17c91a8257262274b44e566bee32580d6a407be05f7ce5aefeb279 -->
[简体中文](../../../research-audits/dec08-latest/README.md)

This intake prioritizes a newly announced Google DeepMind paper, Meta's latest official reports and code events, and the previously verified Shopee production comparison. The fixed scope contains four CPU L1 components, paired write-ups and original figures, 16 bilingual questions and four topic deep-dive updates.

| Paper | Submission and announcement | Executed component |
| --- | --- | --- |
| [Google DeepMind AI Agents Can Self-Govern](../../../agent-research/2612.07908-peer-governance/README-en.md) | Submitted Dec 4, announced Dec 7 | Offline vote counts, deadlines and eligibility for fixed juries |
| [Shopee industrial reranking](../../../recommendation-components/2612.04447-shopee-odt/README-en.md) | Submitted Dec 2, announced Dec 4 | ODT cached-context attention and selected-item KV append |
| [ReActOPSD](../../../post-training/2612.07712-react-opsd/README-en.md) | Submitted Dec 4, announced Dec 7 | Routing of prevalidated hints and fixed-token distillation loss and derivative |
| [Function-coordinate endpoint forecasting](../../../foundation-models/2612.07984-function-coordinate-forecast/README-en.md) | Submitted Dec 4, announced Dec 7 | CLR, perplexity-calibrated weights and remaining displacement transfer |

## Source coverage

The overlap still begins November 27. Official new and recent listings parsed completely for 12 categories. The recent view covers five rolling announcement dates. The combined views contain **5,241 announcement identities**. The two Atom queries paginated to their reported end and yielded **6,097 identities**, including 949 absent from the previous capture. Titles or timestamps changed for 81 shared identities. December 7 was the latest observed announcement, and 15:27:53 UTC on December 6 the latest observed first submission in Atom. The request used lastUpdatedDate and the feed title echoed submittedDate, leaving older revision coverage unresolved. The November 15, 2026 review watermark remains in place. [Source receipts](../../../research-audits/dec08-latest/source-coverage.json) · [Atom identity index](../../../research-audits/dec08-latest/metadata-index.json)

Shopee discloses a one-week controlled production comparison on product-detail pages across six regions with regional order and GMV results. A separate Philippines experiment switches ODT. The regional gains apply to the reranking package. The local attention calculation measures a smaller scope. Other Meta and Google leads are recorded with their evidence limits. The full experiments exceeded the local budget, and cost review is closed. [Google source review](../../../research-audits/dec08-latest/google-primary-review.json) · [Meta and industry source review](../../../research-audits/dec08-latest/meta-primary-review.json) · [Fixed scope and cost decisions](../../../research-audits/dec08-latest/task-scope.json)

## Execution evidence

The [portable Git proof](../../../research-audits/dec08-latest/frozen-sources.json) binds eight execution files at commit `e8f9acf11cf17be0ba7f9444bae1facaa2ed36e1`. The [raw CPU output](../../../research-audits/dec08-latest/raw-cpu.json) covers seeds 42, 43 and 44 for all four components, with 0.063 seconds in the timed diagnostic region. Only small synthetic inputs were used. Independent review identified overflow when centering constant extreme logits. We added a regression, froze the corrected source and reran the batch. [Execution history](../../../research-audits/dec08-latest/execution-attempts.json) retains the earlier result. The run had no checkpoint or training-data downloads, model API calls, GPU, training, deployment or Evolve promotion.
