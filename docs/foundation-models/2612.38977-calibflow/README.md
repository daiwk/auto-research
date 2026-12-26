# CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.38977v1) · [PDF v1](https://arxiv.org/pdf/2612.38977v1) |
| 公司或作者机构 | Yan Hong (Ant Group) · Ziheng Peng (Renmin University of China) · Yujie Zhou (Shanghai Jiao Tong University) |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-23 12:23:15 UTC (arXiv v1) · 2026-12-24 |
| 原作者代码 | [Uni-merge](https://github.com/inclusionAI/Uni-merge) · [`b96a0a972cb6e31450fe37e6120e4df589bb5230`](https://github.com/inclusionAI/Uni-merge/commit/b96a0a972cb6e31450fe37e6120e4df589bb5230) |
| 本地 adapter / key | `adapter: null` · `calibflow` · CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/calibflow.py` · `tests/test_dec26_calibflow.py` |

## 原始论文总结

### 背景与主要改动

合并同一基座上的专家时，权重差能表明哪些方向变了，提示激活则说明哪些方向常用。CalibFlow 根据两者的一致性选择混合比例，再用一次试算重新分配专家权重。

~~~mermaid
flowchart LR
    A["专家增量与激活"] --> B["混合度量"] --> C["等权试算"] --> D["重启加权谱流"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.38977v1#page=3)第 3 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

算法 1 将单位迹的更新 Gram 与激活 Gram 混为各域度量。令 H 为加权曲率、R 为加权驱动项，演化满足 dD/dt = R − DH。两遍都从专家增量之和出发，时长为 tₛ·输入宽度/(专家数 + 基座权重)。基座只增加曲率。

### 论文离线与线上效果

表 2 的六个 Qwen3.5-9B 专家实验中，保留率与吸收率分别为 97.81% 和 96.99%，WUDI 为 96.61% 和 95.53%。线上 A/B 未报告。

## 本地复现

calibflow_layer 输入单层增量与预给定 Gram，按试算相对误差的对数和中位绝对偏差调权，检查零时长、共同零空间及单方向解析解。模拟 BF16 舍入，以 FP32 求解，不加载任何检查点。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.calibflow import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `pilot_first_mode` | 0.753087 | 3.76543 | 5.27161 |
| `final_first_mode` | 0.775822 | 3.87911 | 5.43075 |
| `weight_sum` | 2 | 2 | 2 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

DoReMi 以代理模型相对参考的超额损失调节后续训练数据比例。CalibFlow 的误差来自已训练专家的单层试算，权重改变第二遍的曲率和驱动项，不安排新的训练样本。

## 高成本完整实验

表 2 合并六个 9B 专家并评测 25 项任务。附录 A 的四专家单卡冷回放已达 3,765.48 秒、峰值 75 GB，完整多组模型下载与评测超出预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
