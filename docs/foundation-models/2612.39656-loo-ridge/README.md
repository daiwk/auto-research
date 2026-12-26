# Calibration Without a Calibration Set: Analytic Leave-One-Out Temperature Scaling for Ridge Classifiers

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.39656v1) · [PDF v1](https://arxiv.org/pdf/2612.39656v1) |
| 公司或作者机构 | Farhad Pourkamali-Anaraki (University of Colorado Denver) · Nisar R. Ahmed (University of Colorado Boulder) |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-23 18:15:10 UTC (arXiv v1) · 2026-12-24 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `loo-ridge` · CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/loo_ridge.py` · `tests/test_dec26_loo_ridge.py` |

## 原始论文总结

### 背景与主要改动

岭分类器的最高分可选对类别，直接 softmax 后却可能低估置信度。作者用训练集内部的留一预测联合选择正则强度与逆温度，再把尺度乘入全量拟合权重。

~~~mermaid
flowchart LR
    A["训练特征"] --> B["三角求解"] --> C["留一选参"] --> D["缩放全量权重"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1.1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.39656v1#page=3)第 3 页图 1.1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 3.5–3.10 用训练 Gram 加正则后的 Cholesky 因子 L 求杠杆值 hᵢ = ‖L⁻¹xᵢ‖²。留一分数为 (sᵢ − hᵢyᵢ)/(1 − hᵢ)。逐档最小化留一负对数似然，无需构造完整帽子矩阵。

### 论文离线与线上效果

表 4.2 的 AIDERv2 配 Swin-V2-T，准确率 0.9740，NLL 0.0891。表 4.4 的 EuroSAT 配 ViT-B/16，准确率 0.9602，NLL 0.1294。线上 A/B 未报告。

## 本地复现

fit_calibrated_ridge 使用 36 行五维合成训练特征，九档正则，逆温度局部限定在 0.01 到 100。以逐行删点重拟合校验解析解。没有读测试集或抽取图像特征。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.loo_ridge import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `regularization` | 10 | 100 | 0.0001 |
| `inverse_temperature` | 8.34713 | 16.0795 | 4.00356 |
| `loo_nll` | 0.507012 | 0.686465 | 0.695731 |
| `unit_scale_loo_nll` | 0.899355 | 1.03668 | 0.887942 |
| `max_refit_error` | 2.22045e-16 | 1.52656e-16 | 6.66134e-16 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

Fuse-Verifiers 从多验证器分数中估计潜在正确性。岭分类校准有可见训练标签，但每个样本的校准分数必须排除它对拟合的直接影响。留一似然用于选参，最终泛化仍需独立测试。

## 高成本完整实验

§4 在 AIDERv2 和 EuroSAT 上处理 16,723 与 27,000 张图像，需四个预训练骨干、九种正则强度和多组线性探针对照。头部求解适合 CPU，完整图像及权重下载和多臂实验超出本批预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
