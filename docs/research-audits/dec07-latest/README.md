# 2026-12-07 论文扫描与 CPU 组件

本轮收录四项，交付四个 CPU L1 组件、四篇中英说明及原图、16 道双语问答、四项专题深读更新。完整实验均已做成本审查，结论为成本过高，不复现（审查 DONE）。

| 论文 | 首次公开 | 局部执行范围 |
| --- | --- | --- |
| [Commitment Tuning / GARL](../../post-training/2604.25907-commitment-tuning/README.md) | 2026-04-28 arXiv，Google 于 12 月 4 日发文解读 | Tsallis 损失、逐样本去一基线和答案路径梯度 |
| [Mini-Frontier-Lab](../../agent-research/mini-frontier-lab/README.md) | 2026-12-06 可核作者公开来源，日精度 | 已批阅结果的前沿差距、pass@1、pass@2 汇总 |
| [GRID](../../foundation-models/2612.06029-grid-masked-decoding/README.md) | 2026-12-03 arXiv，12 月 4 日公告 | 模块度去噪、有效电阻、单步解掩选位 |
| [Ark](../../foundation-models/2612.06276-ark-attention/README.md) | 2026-12-03 arXiv，12 月 4 日公告 | 给定硬路由时，指数 KV 和递归线性状态的因果读出 |

## 来源覆盖

按 **11 月 27 日**重叠起点查了 12 个 arXiv 类别。12 份 /new 公告解析完整，/recent 有一份分页截断，公告视图合计观察到 **5,871 个身份**。两组 Atom 分页到达终点，观察到 **5,148 个身份**，较上轮新增捕获 1,309 个，82 个共有身份的事实字段有变化。请求过滤器为 lastUpdatedDate，但 feed 回显 submittedDate，旧稿修订覆盖仍未验证。最新公告 12 月 4 日，Atom 最新首发为 12 月 4 日 14:13:15 UTC。本轮是有界选题审查，审查水位仍为 **2026-11-15**。下一轮保留 11 月 27 日重叠起点。[来源回执](source-coverage.json) · [Atom 身份索引](metadata-index.json)

[Google 官方来源审查](google-primary-review.json)记录 GARL 的历史补录及其他来源限制。[Meta 和工业来源审查](meta-primary-review.json)区分了三类证据。Meta Long Memory 已报告生产收益，公开报告缺少可核的生产对照组。DUL 只公开离线实验。Shopee 公开了六个地区的 PDP A/B、指标与对照，后续仍需独立决定是否复现其组件。SARA 记录为历史论文的释码事件。

## 执行证据

[固定源码证明](frozen-sources.json)绑定 `2b5f00f976d99d054e9b1ad52f2fc5c99e0913aa` 的 8 个执行文件。[CPU 原始结果](raw-cpu.json)记录四个组件各运行种子 42、43、44，诊断部分耗时合计 0.037 秒。使用小型合成输入，没有模型或训练数据下载、模型 API、训练、GPU、生产流量验证或 Evolve 集成。两次早期运行在统一接口校验时失败，未形成整批输出。第三次执行通过，独立复核随后发现 Ark 在极端有限线性特征上可能产生 NaN。本次以逐特征对数质量和条件值均值修复，重新冻结并实测。历史产物见[执行记录](execution-attempts.json)。[固定选题与成本决定](task-scope.json)
