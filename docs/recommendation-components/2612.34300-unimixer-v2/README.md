# UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v3](https://arxiv.org/abs/2612.34300v3) · [PDF v3](https://arxiv.org/pdf/2612.34300v3) |
| 公司或作者机构 | Mingming Ha · Kuaishou Technology |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-21 08:40:20 UTC (arXiv v1) · 2026-12-22 · v3 2026-12-24T07:40:04Z |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `unimixer-v2` · review-only |
| 本地复现代码 | 未实现，无本地代码目录。 |

## 原始论文总结

### 背景与主要改动

§4–6 先用各 token 独立的局部矩阵在通道间混合，再为每个通道配置独立的全局矩阵跨 token 混合。nUniMixer-Seq 在每一层将隐状态间的固定混合与查询原始历史的交叉注意力结合。UI 变体让用户侧仅读用户信息，候选侧同时读两侧，从而在同一请求中复用用户计算。

~~~mermaid
flowchart LR
    A["特征分词"] --> B["局部混合"] --> C["全局混合与历史"] --> D["排序分数"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.34300v3#page=1)第 1 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式(7)–(8) H_i = z_i W_local^(i)，Y_:j = (H_:j^T W_global^(j))^T。§4.2 权重按列 BallNorm(v)=v/max(1,||v||₂)，隐状态按嵌入维归一。式(17) MixCross 对全局混合权重与 softmax(QK^T/√d) 的拼接逐行施加 BallNorm，再与纵向堆叠的 H 和行为值向量相乘。

### 论文离线与线上效果

§7.2 表2，4个公开数据集17项任务中两种模型合计13项 AUC 最优。表3 快手广告留存 AUC，UniMixer 0.751121，4层 nUniMixer 0.754199。推送快手 CTR AUC，TokenMixer-Large 0.85029，nUniMixer-Seq 0.85090。 §7.5 p16 线上广告 nUniMixer 对照 UniMixer，文中分给 UniMixer 的流量为 5.48%，测试9天，D1–D30 累计活跃天数 +4.775%，无新增推理 GPU。推送 nUniMixer-Seq（5.88% 流量）对照 TokenMixer-Large，10天 DAU +0.063%，推理资源 +9%。两者均已全量部署。摘要 UI 变体单机 QPS +45% 是独立服务比较。

## 本地复现

本地只核对原文，未实现训练或推理路径。

## 同主题比较与边界

与 HSTU 逐点因果聚合相比，UniMixer-V2 的局部和全局矩阵分别绑定 token 与通道，序列版另读原始历史。评估用户侧复用还要单独检查信息流方向。

## 高成本完整实验

§7.1 pp13–14 公开4个数据集用16 GPU，工业训练40 GPU，广告一年超过7亿条，推送120天超过8亿条。私有日志和线上流量不可得，原始训练规模超出单卡。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
