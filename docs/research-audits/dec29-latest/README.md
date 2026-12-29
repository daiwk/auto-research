# 2026-12-29 论文增量审查

[English](../../en/research-audits/dec29-latest/README.md)

本轮选入 14 篇固定版论文，11 篇完成 CPU 机制验证，3 篇仅审查。所有完整实验均成本过高，不复现（审查 DONE）。逐篇配置和边界见下表链接。

| 论文 | arXiv 首发（UTC） | 本地交付 |
| --- | --- | --- |
| [engram-sql](../../agent-research/2612.41935-engram-sql/README.md) | 2026-12-25 | 仅审查 |
| [solar-ma](../../agent-research/2612.41797-solar-ma/README.md) | 2026-12-25 | CPU L1 |
| [speedcua](../../agent-research/2612.41976-speedcua/README.md) | 2026-12-25 | CPU L1 |
| [opd-signs](../../post-training/2612.44503-opd-signs/README.md) | 2026-12-28 | CPU L1 |
| [sourcekv](../../foundation-models/2612.41824-sourcekv/README.md) | 2026-12-25 | CPU L1 |
| [codia](../../recommendation-components/2612.44930-codia/README.md) | 2026-12-28 | 仅审查 |
| [product-context](../../recommendation-components/2612.44931-product-context/README.md) | 2026-12-28 | 仅审查 |
| [rank1-first](../../foundation-models/2612.41879-rank1-first/README.md) | 2026-12-25 | CPU L1 |
| [sgbc](../../recommendation-components/2612.44833-sgbc/README.md) | 2026-12-28 | CPU L1 |
| [burst-push](../../recommendation-components/2612.44087-burst-push/README.md) | 2026-12-28 | CPU L1 |
| [dga](../../post-training/2612.45238-dga/README.md) | 2026-12-28 | CPU L1 |
| [espot](../../post-training/2612.44975-espot/README.md) | 2026-12-28 | CPU L1 |
| [kpop-combined](../../post-training/2612.42394-kpop-combined/README.md) | 2026-12-25 | CPU L1 |
| [live-opd](../../post-training/2612.42984-live-opd/README.md) | 2026-12-26 | CPU L1 |

## 扫描与覆盖

- 12 月 27–29 日三次定时扫描，四条研究方向各跑两种召回模式。24 份捕获、366 个查询均分页取尽。从 12 月 17 日起按首发、更新或公告重叠，共 2,618 个 ID。与 12 月 26 日索引重叠 2,611 个，新增 7 个，5 个入表。光伏预测、心脏 MRI 分割超出范围。重叠项无更高版本，一项捕获版本更低，三项同版元数据哈希不同，保留历史记录。
- 另按 UTC 提交日 12 月 25–29 日直接查询 cs.LG、cs.AI、cs.IR、cs.CL，14 页合并得到 857 个 ID，其中 7 个与定时扫描重叠。合并后共 3,468 个 ID，较上轮索引新增 857 个。实见首发最晚 12 月 28 日，定时公告最晚 25 日。未观测到公告的日期留空，不能据此断言 29 日没有新稿。
- 官方队列按 URL 去重共 121 条，唯一新增的 Google 技术披露原始日期为 10 月 8 日，出版方 PDF 受限。三家官方组织各核对最近更新的 100 个仓库。Meta Brain Perception Decoder 沿用原有专项范围外结论，Meta 公开目录内容不可用。
- 推荐与广告共核对 20 份固定原文，含 5 份重叠补查。5 份报告生产对照，4 份明确随机分配。Meta 在线随机留出测得一分钟内点击替代 60%，减少 44% 点击损失是离线规则估计。CoDiA 只明确抽样，未据此假定各组随机分配。TENANT 属于重叠补查，保留高成本结论。
- 上述数量是召回和定向审查统计。未完成全部受保护候选和机构来源的逐篇核验。未定项沿用原状态，不自动加入实现队列。[全局选题水位](../../paper-discovery-watermark.json) 保持 12 月 18 日，完整审查仍需从 17 日重叠。

## 本地验证

冻结源码后以 42、43、44 三个种子运行 33 次合成诊断，含导入共 5.69 秒。未下载模型或训练集，未调用付费 API 或 CUDA。结果只验证局部机制，不估算线上增益或整体能力，不参与 Evolve 晋级。复查时从仓库根目录指定新输出路径。

~~~bash
PYTHONPATH=src:scripts python scripts/run_dec29_latest_components.py --output dec29-replay.json
~~~

## 证据

[source-coverage.json](source-coverage.json) · [metadata-index.tsv](metadata-index.tsv) · [arxiv-supplement.json](arxiv-supplement.json) · [index-comparison.json](index-comparison.json) · [official-queue.json](official-queue.json) · [priority-screening.json](priority-screening.json) · [recommendation-screening.json](recommendation-screening.json) · [agent-screening.json](agent-screening.json) · [primary-source-receipts.json](primary-source-receipts.json) · [task-scope.json](task-scope.json) · [review-only-decisions.json](review-only-decisions.json) · [preflight.json](preflight.json) · [frozen-sources.json](frozen-sources.json) · [raw-cpu.json](raw-cpu.json) · [verification.json](verification.json)
