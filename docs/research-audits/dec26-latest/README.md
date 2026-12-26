# 2026-12-26 论文增量审查

[English](../../en/research-audits/dec26-latest/README.md)

从 12 月 17 日重叠召回，核对 12 月 22–26 日的五次定时扫描。四轨各含提交窗口和迟到索引两种模式，共 40 份捕获，610 个查询分页取尽。按 UTC 首发、更新或公告至少一项落入重叠区间筛选，每个 arXiv 身份保留捕获到的最高版本，合并来源和公告日。6,825 个身份中 4,282 个的 arXiv 首发在 12 月 17–24 日，另 2,543 个为更早稿件。最后观察到的公告日是 12 月 25 日。

这些数值是召回量。官方队列按 URL 合并为 120 条，可能存在旧文和重复身份。Meta 公开目录直接访问受限。未入选且无单独核对记录的候选保留原状态。[选题水位](../../paper-discovery-watermark.json)维持 12 月 18 日，下一轮全窗口从 12 月 17 日重叠。

## 本轮交付

| 论文 | arXiv v1 | 处置 |
| --- | --- | --- |
| [regional-sandbox](../../recommendation-components/2612.30146-regional-sandbox/README.md) | 2026-12-18 | CPU L1 |
| [rolt-action](../../agent-research/2612.30082-rolt-action/README.md) | 2026-12-18 | CPU L1 |
| [inferential-distance](../../foundation-models/2612.33079-inferential-distance/README.md) | 2026-12-20 | CPU L1 |
| [ceos](../../recommendation-components/2612.33820-ceos/README.md) | 2026-12-21 | CPU L1 |
| [cs-opd](../../post-training/2612.36722-cs-opd/README.md) | 2026-12-21 | CPU L1 |
| [calibflow](../../foundation-models/2612.38977-calibflow/README.md) | 2026-12-23 | CPU L1 |
| [loo-ridge](../../foundation-models/2612.39656-loo-ridge/README.md) | 2026-12-23 | CPU L1 |
| [scalpel-edit](../../recommendation-components/2612.40698-scalpel-edit/README.md) | 2026-12-24 | CPU L1 |
| [unimixer-v2](../../recommendation-components/2612.34300-unimixer-v2/README.md) | 2026-12-21 | 高成本结案 |
| [s2t-po](../../recommendation-components/2612.35210-s2t-po/README.md) | 2026-12-21 | 高成本结案 |
| [etsy-mint](../../recommendation-components/2612.35836-etsy-mint/README.md) | 2026-12-21 | 高成本结案 |

Google 区域沙盒和 Meta RoLT 均在 12 月 18 日首发、21 日公告。推断距离论文一作署 Bar-Ilan University，Google 为合作者。CATWILD 沿用已有高成本终态。AutoHoney 的机构页面早于 arXiv 首发。UniMixer-V2 于 21 日首发，本次读的是 24 日修订的 v3。推荐轨定向核查 13 份固定原文，6 份有真实流量对照。Meta DiffROS 的生产排序键用于离线构造，未见量化在线对照。

## 验证边界

8 个低成本机制各执行 42、43、44 三个种子，共 24 次合成 CPU 诊断。原始回执的 3.44 秒包含导入时间。采用冻结代码与控制输入，不估计生产收益、模型能力或 Evolve 资格。11 篇的完整实验均按原文配置评估为成本过高，不复现（审查 DONE）。未下载模型或训练集，未调用付费 API 或 CUDA。三篇仅审查项目不参与自动重试。

复查时在仓库根目录使用下列命令，选择未使用的输出路径。

~~~bash
PYTHONPATH=src:scripts python scripts/run_dec26_latest_components.py --output dec26-replay.json
~~~

## 证据

[source-coverage.json](source-coverage.json) · [metadata-index.tsv](metadata-index.tsv) · [official-queue.json](official-queue.json) · [google-priority.json](google-priority.json) · [meta-priority.json](meta-priority.json) · [recommendation-screening.json](recommendation-screening.json) · [primary-source-receipts.json](primary-source-receipts.json) · [task-scope.json](task-scope.json) · [review-only-decisions.json](review-only-decisions.json) · [preflight.json](preflight.json) · [frozen-sources.json](frozen-sources.json) · [raw-cpu.json](raw-cpu.json) · [verification.json](verification.json)
