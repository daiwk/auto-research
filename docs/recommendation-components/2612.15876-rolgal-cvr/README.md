# RoLGaL：CVR 软标签的时序护栏

[English](README-en.md)

> CPU L1，RoLGaL：CVR 软标签的时序护栏 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.15876v1) · [PDF v1](https://arxiv.org/pdf/2612.15876v1) |
| 公司或作者机构 | Xiaoli Gao, Meta；相关机构：Meta |
| 原始发布日期 | **2026-12-09 22:47:24 UTC** (arXiv v1)，审查固定 v1 2026-12-09 22:47:24 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `rolgal-cvr`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/rolgal_labels.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

持续广告训练中的伪转化或迟延反馈可能覆盖稳定偏好。方法先做一阶高斯观测的贝叶斯恢复，再用慢时变参考判定高风险标签。

~~~mermaid
flowchart LR
    A["噪声观测"] --> B["贝叶斯软 posterior"]
    B["贝叶斯软 posterior"] --> C["log-odds 风险门"]
    C["log-odds 风险门"] --> D["辅助标签"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.15876v1#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
y^*=\sigma(\operatorname{logit}(p)+(2y_{obs}-1)/(2\sigma^2)),\quad r=\mathbf1[|\operatorname{logit}(y^*)-\operatorname{logit}(g)|>\tau],\quad y^a=(1-r)y^*+r(cg+(1-c)y^*).
$$

§4 的 risky 样本按 c 混合 guardrail；标准 c=1 时直接用参考值。调整只用于辅助头，原主任务保持校准标签。

### 论文离线与线上效果

§5.5 全球 12 天线上 A/B，主要营收相关指标 +0.23% ±0.18%，p<0.05，作者称无新增推理时延。

## 本地复现与边界

### 数据协议与代码映射

本地输入已给定观测、先验、guardrail 和方差/阈值，稳定计算 posterior 与风险门；未训练广告模型或估计这些输入。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rolgal_labels import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `soft_posterior` | 0.518866712 |
| `risky_adjusted` | 0.1 |

bayes_posterior、risk_gate、guardrail_only_risky、soft_trust.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

私有广告 CVR 持续训练、生产 guardrail 预测与全球流量 12 天 A/B；公开离线噪声实验只覆盖部分场景。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

COTTI 在常态/促销视图间做偏好去偏，且上线时调整冻结 logit；RoLGaL 的修正位置是训练辅助标签。 [同主题参照](../2611.22597-cotti/README.md)。
