# 2026-12-11 论文扫描与 CPU 组件

本轮交付四个 CPU L1 组件，每篇附中英说明、原图、四层双语问答和同专题深读。GRAM-RR 接续 12 月 9 日已核实生产对照的候选，Cox-OPD 使用 12 月 11 日公告的 v2。四篇的完整训练或评测已按资源成本结案。

| 论文 | 首发与公告 | 本地执行 |
| --- | --- | --- |
| [Google DeepMind 上下文持续学习](../../agent-research/2612.16519-in-context-continual-learning/README.md) | 12 月 10 日首发，11 日公告 | 给定行为轨迹的伪遗憾分解和被动猜拳后验收益 |
| [AnyContrast](../../foundation-models/2612.11604-anycontrast/README.md) | 12 月 7 日首发，8 日公告 | 不同负例池的前向对比目标及有序评分损失 |
| [京东 GRAM-RR](../../recommendation-components/2612.12974-gram-rr/README.md) | 12 月 8 日首发，9 日公告 | 给定意图、商品向量的检索对齐和相对偏好损失 |
| [Cox-OPD](../../post-training/2612.12553-cox-opd/README.md) | 12 月 8 日首发，9 日公告，11 日公告 v2 | 固定轨迹的生存权重和裁剪目标 |

## 来源覆盖与生产证据

12 类官方近刊和新公告的 24 个列表均解析完整，合计 **4,936 个公告身份**。以 11 月 27 日为重叠起点的两组 Atom 查询均分页至末尾，合计 **9,081 个身份**，比 12 月 9 日多观察到 1,395 个，189 个共有身份的标题或时间变化。最新公告为 12 月 11 日，Atom 最新观察首发为 12 月 10 日 18:59:59 UTC。请求用 lastUpdatedDate，返回标题回显 submittedDate，旧稿修订覆盖仍待核实。审查水位为 **2026-11-15**。[来源回执](source-coverage.json) · [Atom 身份索引](metadata-index.json)

GRAM-RR 论文报告 9 天、总计 5% 搜索流量的请求级随机 A/B，完整系统 CTR 增加 0.30%，广告收入增加 1.15%。该对照覆盖整个检索和排序系统，本地数值结果只覆盖检索损失。另核实网易云音乐 OneModel 的两个生产对照，记录为后续候选。[工业证据审查](other-primary-review.json) · [Google 来源审查](google-primary-review.json) · [Meta 来源审查](meta-primary-review.json) · [Cox-OPD 来源审查](root-primary-review.json)

## 执行证据

四组件各用 42、43、44 三个种子在 CPU 上运行，12 次诊断全部通过，计时区间约 0.082 秒。使用合成小数组检验分解的可加性、负例排除、评分顺序和前缀累计等边界。下载的论文和原图用于核对来源，执行无需模型、数据集或 API。没有 CUDA 执行路径。[固定范围与成本决定](task-scope.json) · [源码证明](frozen-sources.json) · [CPU 原始结果](raw-cpu.json)
