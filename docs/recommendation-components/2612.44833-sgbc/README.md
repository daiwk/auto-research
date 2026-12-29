# SGBC: A Stackelberg Game for Bidding and Charge Correction

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44833v1) · [PDF v1](https://arxiv.org/pdf/2612.44833v1) |
| 公司或作者机构 | Luzhan Yuan · JD.com |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 13:22:37 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `sgbc` · CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/sgbc.py` · `tests/test_dec29_sgbc.py` |

## 原始论文总结

### 背景与主要改动

广告主先出价，结算模块观察分配和基础收费后才能调整价格。调整会影响后续可用预算，两种策略须结合整条投放轨迹评估。

~~~mermaid
flowchart LR
    A["竞价并观察分配"] --> B["结算后计算残差"] --> C["逐策略筛最优响应"] --> D["按累计福利决策"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44833v1#page=4)第 4 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 1 对每个广告主的累计期望价值应用预算上限。式 16 将基础收费乘以修正动作得到修正量。式 17–21 先按残余失配和调整代价求跟随者最优响应，若并列则选对领导者福利最高的一项，再比较出价策略。

### 论文离线与线上效果

第 6 页 RQ1 报告七天按活动 ID 桶随机分流，30% 用 BR-SGBC，其余合格流量用 JD-BP。平台收入相对提升 1.52%，社会福利提升 1.02%，两者 p 均为 0.01。约束满足率提高 0.52 个百分点，随后作者报告全量上线。

## 本地复现

本地在有限策略集和合成轨迹上计算福利与跟随者损失，采用对角映射与欧氏范数，再精确枚举乐观最优响应。未训练 BR-SGBC 的双 Transformer 或 PPO，未验证动态福利界和线上收益。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.sgbc import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `leader` | 2 | 2 | 2 |
| `follower` | 3 | 3 | 3 |
| `mean_welfare` | 4.58939 | 4.48033 | 4.50814 |
| `mean_correction_loss` | 0.13167 | 0.130492 | 0.141122 |
| `zero_correction_loss_same_leader` | 1.23284 | 1.24368 | 1.3496 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

SWAG 把七日窗口计划注入当前出价。SGBC 还把拍卖后的实际分配交给结算策略，修正只改变收费和后续状态，不能改写当轮分配。

## 高成本完整实验

附录 D.2 的线上训练使用超过十亿次曝光机会的私有轨迹，两个因果 Transformer 合计约 2000 万参数，单次训练在一张 H100 上约 12 小时，还需真实活动分桶实验。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
