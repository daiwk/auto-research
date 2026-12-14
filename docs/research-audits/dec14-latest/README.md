# 2026-12-14 论文扫描与 CPU 组件

交付三项 CPU L1 组件，每项附中英说明、原图、四级双语问答和同专题深读。CEMA 来自 12 月 14 日新公告，MAGE 和 OneModel 延续 12 月 11 日核到的论文线索。

| 论文 | 首发与公告 | 本地执行 |
| --- | --- | --- |
| [Google DeepMind MAGE](../../foundation-models/2612.17342-mage-rulers/README.md) | 12 月 10 日首发，11 日公告 | 给定尺子尺寸的似然与固定网格尺度 |
| [高德 CEMA](../../recommendation-components/2612.18101-cema/README.md) | 12 月 11 日首发，14 日公告 | 显式负例抽样与行为加权 InfoNCE |
| [网易云音乐 OneModel](../../recommendation-components/2612.16518-music-onemodel/README.md) | 12 月 10 日首发，11 日公告 | 去重检索奖励、有效组优势与扩展掩码 |

## 来源覆盖与生产证据

12 类官方新公告与近期列表的 24 个回执均解析完整，滚动视图共 **4,955 个公告身份**。两组 Atom 查询完成分页，从 11 月 27 日重叠起点得到 **9,715 个身份**，较 12 月 11 日多观察到 634 个，84 个共有身份的标题或时间有变化。最新公告为 12 月 14 日，Atom 最新观察首发为 12 月 11 日 18:59:59 UTC。查询请求是 lastUpdatedDate，返回标题回显 submittedDate，较早修订的覆盖仍待核实。审查水位为 **2026-11-15**。[来源回执](source-coverage.json) · [Atom 身份索引](metadata-index.json)

CEMA 正文报告五天生产 A/B，各组 9% 首页流量。完整新增召回通道的卡片 PV CTR 提升 2.94%，并报告三个月全量服务。OneModel 正文报告 14 天生产对照，Main Search CTR 提升 0.32%，MusicMind 有效消费率由 28.37% 变为 33.81%。Meta 的 HACE 记为 10 月首发论文在 12 月新观察到的官方源码事件。三篇固定实现之外的线索保留来源证据。[工业证据审查](industry-primary-review.json) · [Google/Meta 来源审查](priority-primary-review.json)

## 执行证据

三组件分别使用 42、43、44 三个种子，在 CPU 上通过九次合成诊断，计时区间共约 0.043 秒。源码冻结证明绑定七个执行文件。完整训练及生产追试已按预算结案，执行所需的模型、数据集、API 调用与 CUDA 路径均为零。[固定范围与成本决定](task-scope.json) · [源码证明](frozen-sources.json) · [原始 CPU 结果](raw-cpu.json)
