# CAP-AND-TRACK：由明确拒绝反馈跟踪容量

[English](README-en.md)

> CPU L1，CAP-AND-TRACK：由明确拒绝反馈跟踪容量 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.24891v1) · [PDF v1](https://arxiv.org/pdf/2611.24891v1) |
| 公司或作者机构 | Benjamin Novotny, Meta；相关机构：Meta |
| 原始发布日期 | **2026-11-18 18:34:10 UTC** (arXiv v1)，审查固定 v1 2026-11-18 18:34:10 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `cap-track`, CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/cap_track_dispatch.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

固定 dispatch rate 会随实例弹缩和 token mix 变化而失效。CAP 快速返回容量拒绝，TRACK 在域级别依据标记的 429 与成功量调速。

~~~mermaid
flowchart LR
    A["成功/429 计数"] --> B["容量域控制器"]
    B["容量域控制器"] --> C["乘性调速"]
    C["乘性调速"] --> D["安静/冻结门"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.24891v1#page=4)，版权归原作者所有。Figure 1，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
f=n_{429}/(n_s+n_{429}),\quad r'=r\times\{1.03,0.99,0.85,0.5\}
$$

§4.3 成功+429 分母，拒绝率 ≤2% 时增加 3%；≤50%、≤65%、更高的切减比分别 .99、.85、.5。§5 低于目标速率 75% 时禁止上爬，冻结期间保持速率。

### 论文离线与线上效果

论文 Meta 生产最多约 16,000 请求/秒，经历九次 fleet resize；比较静态限速、受控回放与真实运行。

## 本地复现与边界

### 数据协议与代码映射

本地只对已有域级计数和显式冻结状态计算下一目标速率，无真实网关、租约、排队或负载压测。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.cap_track_dispatch import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `rate_after_severe_cut` | 71 |

increase_at_target、quiet_gate、three_cut_tiers、frozen_or_no_signal.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

六个生产工作负载峰值合计超过 4,000 加速器及外部预留容量，另有线上 A/B 和回放。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

LoopCache 优化模型内部草稿和 KV 路径；CAP-AND-TRACK 优化跨请求发送速率。两者可在不同服务层独立验证。 [同主题参照](../2611.24301-loopcache-interface/README.md)。
