# Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.35836v1) · [PDF v1](https://arxiv.org/pdf/2612.35836v1) |
| 公司或作者机构 | Hao Xu · Etsy Inc. |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-21 20:49:32 UTC (arXiv v1) · 2026-12-23 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `etsy-mint` · review-only |
| 本地复现代码 | 未实现，无本地代码目录。 |

## 原始论文总结

### 背景与主要改动

§2–3 用近三个月是否与该类目交互区分活跃与新购物任务。点击、收藏、搜索、加购和购买各自建塔，使用候选类目、历史类目和时间间隔桶多头加权。训练只打开匹配的点击损失，收藏、加购、购买始终学习。推理时融合各任务分数。

~~~mermaid
flowchart LR
    A["行为与时间"] --> B["多头加权"] --> C["任务门控"] --> D["多目标排序"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.35836v1#page=3)第 3 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式(1) a_kh=MLP_h(e_k,e_c,e_c⊙e_k,|e_k−e_c|,e_Tk)，末层 sigmoid。式(2) V_h=Σ_k a_kh [e_k,e_Tk]，无时间轴 softmax。式(3) L=g·L_active+(1−g)·L_new+L_fav+L_cart+L_purchase，活跃类目 g=1。

### 论文离线与线上效果

表1 p4 对照生产 wide&deep 加最近 N 次互动嵌入，次日留出集总体 NDCG@10 相对 +2.75%，新/活跃任务点击分别 +7.24%/+2.21%。去掉时间嵌入或改为单头后总体提升分别为 +2.04% 和 +1.61%。 §4.2 表2 p4，Etsy 手机 HomeFeed 按用户 ID 随机7天，与生产基线比较，活跃/新任务有效点击用户占比分别 +3.95%/+4.16%，高购买意向点击用户占比 +4.55%。首页平均购买率 +0.57%（95% CI −4.5% 至 +5.6%），不显著。中位延迟 38.3 对 37.9 ms，p95 81.7 对 81.1 ms。已部署。

## 本地复现

本地只核对原文，未实现训练或推理路径。

## 同主题比较与边界

MMoE 用门控混合共享专家，MINT 的类目标识决定哪个点击损失参与学习。修改损失掩码并不会自动改变专家路由。

## 高成本完整实验

§4.1 Etsy 私有28天移动首页行为、商品与长期活动预训练嵌入、五塔各三头、多模型网格调参与线上流量复验均需内部资源，单机无法复现完整链路。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
