# 2026-12-09 论文扫描与 CPU 组件

本轮从 12 月 7 日至 9 日的公告中交付四个 CPU L1 组件。每篇附中英说明、原图、四级双语问答和同专题深读。完整模型训练和评测均超出单卡或 Mac 预算，成本审查已结案。

| 论文 | 首发与公告 | 本地执行 |
| --- | --- | --- |
| [Google 自训练样本效率](../../post-training/2612.10086-self-training-efficiency/README.md) | 12 月 6 日首发，8 日公告 | 8/8 分半，每千 token 奖励方差及独立混合组概率 |
| [Meta GazeWAM](../../foundation-models/2612.06653-gazewam/README.md) | 12 月 4 日首发，7 日公告，8 日释出新资产 | 给定腕部轨迹的接触、目标判定与误触指标 |
| [OSCP](../../agent-research/2612.13675-oscp/README.md) | 12 月 8 日首发，9 日公告 | 保留状态变化顺序的后缀标签、组权重与掩码辅助损失 |
| [Recover, Then Reinforce](../../post-training/2612.09450-rtr-davpo/README.md) | 12 月 6 日首发，8 日公告 | 给定延续评分下的 DAVPO 长短视野信用 |

## 来源覆盖与生产证据

12 类官方公告和近期列表的 24 个回执均解析完整。滚动窗口的两种列表合计 **5,114 个公告身份**。以 11 月 27 日为重叠起点的两组 Atom 查询均分页至末尾，共 **7,686 个身份**，比上轮多观察到 1,589 个，154 个共有身份的标题或时间有变化。最新公告为 12 月 9 日，Atom 最新观察首发为 12 月 8 日 18:59:59 UTC。请求筛选为 lastUpdatedDate，返回标题回显 submittedDate，旧稿修订覆盖仍待核实。审查水位保持 **2026-11-15**。[来源回执](source-coverage.json) · [Atom 身份索引](metadata-index.json)

JD.COM 的 GRAM-RR 正文报告 9 天生产搜索 A/B，试验覆盖总计 5% 线上流量，完整方案 CTR 增加 0.30%，广告收入增加 1.15%。OPERA 披露生产视频流的联合调整对照，有效消费 PV 增加 13.36%，固定版的机构署名与具体流量比例尚待核实。两项进入后续候选记录。上轮收录的 Shopee ODT，arXiv v2、v3 已撤回，最新版本显示仍需公司审查。上轮本地记录继续绑定历史 v1。[Google 来源审查](google-primary-review.json) · [Meta、工业和撤回记录](meta-primary-review.json) · [Shopee ODT 最新版](https://arxiv.org/abs/2612.04447v3) · [RTR 来源审查](root-primary-review.json)

## 执行证据

四个组件分别以种子 42、43、44 执行，12 次 CPU 诊断全部通过，计时区间合计约 0.060 秒。合成负控涵盖常量奖励、并列目标、顺序逆转和零可靠度。DAVPO 三种子与直接求和的最大绝对误差低于 1e-12。运行使用本地小数组，模型和训练数据下载、模型 API 调用、CUDA 路径均为零。[固定范围与成本决定](task-scope.json) · [八文件源码证明](frozen-sources.json) · [CPU 原始结果](raw-cpu.json)
