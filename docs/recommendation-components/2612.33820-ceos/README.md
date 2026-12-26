# Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.33820v1) · [PDF v1](https://arxiv.org/pdf/2612.33820v1) |
| 公司或作者机构 | Shuli Wang · Meituan |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-21 01:38:10 UTC (arXiv v1) · 2026-12-22 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `ceos` · CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/ceos.py` · `tests/test_dec26_ceos.py` |

## 原始论文总结

### 背景与主要改动

用户没点本次曝光也可能在别处下单。CEOS 在转化骨干上并列训练点击与未点击两类订单头，使跨入口订单也能更新共享表示，线上仍沿用点击路径。

~~~mermaid
flowchart LR
    A["曝光与任意入口订单"] --> B["点击与条件订单头"] --> C["分解一致性训练"] --> D["点击路径打分"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.33820v1#page=2)第 2 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 2–4 中 c 表示点击概率，w₁、w₀ 为给定点击与否的下单概率。全域订单概率为 c·w₁ + (1−c)·w₀，线上只用 c·w₁。点击、两个条件订单和分解一致性四项损失的权重为 1、1、0.5、0.3。

### 论文离线与线上效果

未点击样本上的辅助头离线 AUC 为 0.7436。§4.5 表 4 对现网 ESMM 做 5% 对 5% 用户分流，预热一天后观测七天。A/B/C 三业务收入相对提升 2.3%/4.1%/3.9%，归因 GMV 提升 6.6%/3.8%/5.2%，后者不代表增量 GMV。

## 本地复现

ceos_loss 在八行合成曝光上隔离梯度路径。关闭分解项后只置换未点击订单，再关闭辅助项做负控。另用完整目标执行一次 SGD，并检查 serving_score 不读辅助头。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.ceos import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `shared_gradient_delta_l2` | 0.347597 | 0.166225 | 0.276353 |
| `loss_before` | 1.88157 | 1.92264 | 1.9627 |
| `loss_after` | 1.87171 | 1.91714 | 1.94315 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

ESMM 从全曝光预测点击和点击后转化的联合事件。CEOS 保留相同的线上乘积，但未点击域的真实订单能经共享骨干更新点击订单头所依赖的特征。要定位来源，需先关闭分解项。

## 高成本完整实验

§4 的三个私有场景每天约 3,000 万、40 万、17 万次曝光，持续 30 天。三骨干多种子训练与线上归因均超出单机预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
