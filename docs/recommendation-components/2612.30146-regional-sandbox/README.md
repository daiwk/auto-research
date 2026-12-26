# Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.30146v1) · [PDF v1](https://arxiv.org/pdf/2612.30146v1) |
| 公司或作者机构 | Yi Wu (Google) · Klemen Kloboves (Google DeepMind) |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-18 06:38:07 UTC (arXiv v1) · 2026-12-21 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `regional-sandbox` · CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/regional_sandbox.py` · `tests/test_dec26_regional.py` |

## 原始论文总结

### 背景与主要改动

保留一个相对封闭地区的所有观看记录，可以在缩小数据规模时保住同一视频的共同观众。论文保留生产架构与特征，线上消费流式数据，离线复用预处理快照。

~~~mermaid
flowchart LR
    A["时间流"] --> B["整区与等量随机"] --> C["配对变化"] --> D["同号率与窗口噪声"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.30146v1#page=3)第 3 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§3、§6 固定区域后保留区内全部行，与全局等行数随机样本比较。对齐最后 12 小时的 AUC 差值后，方向一致率为两侧差值同号的配对数除以总对数。A/A 在各窗口内部先去均值，再合并方差。

### 论文离线与线上效果

图 2 中 29 项改动的方向命中数为区域 24、随机 19，表 4 噪声分别为 0.95 和 1.60 bps。§4 在同一区域与全量生产模型做三臂线上 A/B，等量随机组满意互动显著下降约 5%，区域组仅报告中性，未给精确抬升。

## 本地复现

sample_streams 对 25 个局部目录按时间取样。共同观众比例是本地结构检查，重复观看不增加独立人数。用已知窗口偏移检验合并噪声，无排序训练或调度 Agent。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.regional_sandbox import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `regional_share` | 0.04 | 0.04 | 0.04 |
| `regional_shared_fraction` | 1 | 1 | 1 |
| `sampled_shared_fraction` | 0.166667 | 0.0833333 | 0.0833333 |
| `aa_noise_bps` | 1 | 1 | 1 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

Effective Training Time 分解训练流水线的时间损耗。区域沙盒还需检验缩小后的数据能否预测生产变化。若用户跨区观看占主导，保留单一区域也可能截断共看关系。

## 高成本完整实验

原文 §4–6 需私有短视频流量、生产排序集群、四个窗口各六次 A/A，以及 29 项生产改动配对回测。区域训练仍用生产一半的加速器，单机无法取得同等数据与在线对照。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
