# From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.35210v1) · [PDF v1](https://arxiv.org/pdf/2612.35210v1) |
| 公司或作者机构 | Kaifeng Guo (City University of Hong Kong) · Yu Rong (Kuaishou Technology) |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-21 16:57:39 UTC (arXiv v1) · 2026-12-22 |
| 原作者代码 | [KDD2027-S2TPO](https://github.com/Applied-Machine-Learning-Lab/KDD2027-S2TPO) · [`7f8a378ac81e4dff6fa97ebbb8489d799f7d043c`](https://github.com/Applied-Machine-Learning-Lab/KDD2027-S2TPO/commit/7f8a378ac81e4dff6fa97ebbb8489d799f7d043c) |
| 本地 adapter / key | `adapter: null` · `s2t-po` · review-only |
| 本地复现代码 | 未实现，无本地代码目录。 |

## 原始论文总结

### 背景与主要改动

§3.2–3.5 用自助采样训练的评论家集成对同一请求的候选整页估值，扣除分歧惩罚后在组内标准化。固定其他商品，将一个商品的语义 ID 从全 PAD 依次恢复。各步价值差提供局部贡献，页内中心化后叠加到等分的页面优势。训练用逐 token 裁剪目标与前向 KL，线上无需评论家。

~~~mermaid
flowchart LR
    A["整页估值"] --> B["恢复语义码"] --> C["中心化差分"] --> D["策略更新"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.35210v1#page=4)第 4 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式(7) Q=mean(Q_c)−β std(Q_c)。式(9) A_w=(q_w−μ)/(σ+ε)。式(10)–(13) Δ_l=q_l−q_(l−1)，各项求和即整条路径的端点价值差。Ã=A_w/(NL)+(Δ−页内平均Δ)/Z。式(24) Z=2 max(10⁻⁸, actor批次平均|Δ|)，全页 token 优势之和为 A_w。式(15)–(16) 使用裁剪的概率比及 KL 正则。

### 论文离线与线上效果

表2 p7 对各设置最强基线，KuaiSim 的 KR-Pure、KR-1K、KR-27K Total Reward 依次 +2.38%、+2.82%、+3.94%，Agent4Rec 的 MovieLens、Beauty Exit Page 分别 +3.46%、+1.69%。 §4.7 pp8–9 表5，快手设备级等流量随机7天，同检查点、同链路，现网 GRPO 生成召回为对照，小游戏和小说阅读器广告主价值分别 +2.56% 和 +9.36%，曝光 +0.65% 和 +0.83%，成本 +0.54% 和 +0.62%。2026年9月已完成多广告场景全量上线。

## 本地复现

本地只核对原文，未实现训练或推理路径。

## 同主题比较与边界

Sort-Gen 沿生成前缀预测累计点击和支付，S2T-PO 固定其余商品后恢复语义码，用差分分摊整页优势。两种前缀的干预对象不同。

## 高成本完整实验

表1及§4.2 采用两张48GB L20、8个评论家、8页候选、6商品/页、4级 SID，KR-27K 逾3.22亿条交互，KuaiSim 每种子200条完整轨迹，Agent4Rec 用 GPT-5.4。多轮训练、接口调用和私有流量复验超预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
