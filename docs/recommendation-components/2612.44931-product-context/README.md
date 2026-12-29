# The Company You Keep: Modeling Product Context for Search Advertising Image Generation

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44931v1) · [PDF v1](https://arxiv.org/pdf/2612.44931v1) |
| 公司或作者机构 | Wenhong Huang · Sun Yat-sen University / JD.COM / Guangdong Provincial Key Laboratory of Information Security Technology |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 14:38:06 UTC (arXiv v1) · — |
| 原作者代码 | [Context_Aware_Gen](https://github.com/JD-GenX/Context_Aware_Gen) · [`180b137842a0f40869e19ddcf08e151e18418c65`](https://github.com/JD-GenX/Context_Aware_Gen/commit/180b137842a0f40869e19ddcf08e151e18418c65) |
| 本地 adapter / key | `adapter: null` · `product-context` · review-only |
| 本地复现代码 | 未实现，无本地代码目录。 |

## 原始论文总结

### 背景与主要改动

同一件商品有哪些值得突出的卖点，取决于旁边出现的商品。作者将历史同屏商品汇总到目标商品层面，用共享的竞争信息生成广告图并比较多张候选。

~~~mermaid
flowchart LR
    A["聚合历史同屏商品"] --> B["提取竞争特征"] --> C["规划并渲染候选"] --> D["按排序反馈更新规划"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44931v1#page=3)第 3 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

图 2 中 CMM 用目标商品和四个可学习查询提取竞争特征。规划 CCS 采样四套方案，固定的扩散模型渲染，固定的排序 CCS 预测名次。式 12–13 用组内标准化的名次奖励更新规划策略。

### 论文离线与线上效果

表 5 报告京东搜索广告七天随机分流，覆盖相同的 1 万件商品，合计超过 100 万次曝光。完整模型 CTR 9.04%，CAIG 为 8.41%，相对提升 7.49%。去掉 CCS 引导的 GRPO 为 8.84%，生成端不接入 CMM 为 8.86%。

## 本地复现

本地仅核对固定原文、作者仓库与实验成本。未下载模型、训练上下文模块、渲染广告或开展线上实验。独立的名次换算无法验证上下文信息是否改善了选图。

## 同主题比较与边界

MAPS 用个人历史和反馈调整分镜脚本。这里聚合的是同屏商品，直接影响商品级规划和候选排序。同一张图可面向多个请求复用。

## 高成本完整实验

第 5 页在四张 B200 上依次用约 12、10、24、22 小时训练，包含扩散渲染与 GRPO。第 4 页的上下文依赖 14 天京东搜索日志，线上验证还需真实搜索广告流量。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
