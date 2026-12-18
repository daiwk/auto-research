# LoopMap：相机与图像 latent 的自适应停机

[English](README-en.md)

> CPU L1，LoopMap：相机与图像 latent 的自适应停机 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.10865v1) · [PDF v1](https://arxiv.org/pdf/2612.10865v1) |
| 公司或作者机构 | Linfei Pan, Meta Reality Labs；相关机构：Meta Reality Labs, Carnegie Mellon University |
| 原始发布日期 | **2026-12-07 11:26:33 UTC** (arXiv v1)，审查固定 v1 2026-12-07 11:26:33 UTC |
| 原作者代码 | [作者公开代码](https://github.com/facebookresearch/loopmap/tree/6db89eaa097da4bb112fb213dc67e4c71d6359be)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `loopmap-stop`, CPU L1 |
| 本地复现代码 | `src/auto_research/multimodal_models/loopmap_stopping.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

循环式 SfM 在难场景需要多轮推理，容易场景可以提前停。LoopMap 用相邻 latent 变化确定实际轮数，无需每轮解码几何。

~~~mermaid
flowchart LR
    A["循环 latent"] --> B["相机 RMS 和图像 RMS"]
    B["相机 RMS 和图像 RMS"] --> C["阈值/上限"]
    C["阈值/上限"] --> D["选择末轮"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.10865v1#page=1)，版权归原作者所有。Figure 1，PDF 第 1 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\epsilon(u,v)=\sqrt{\|u-v\|_2^2/d},\quad\delta_k=\operatorname{mean}_{camera}\epsilon+\operatorname{mean}_{image}\epsilon,\quad stop\iff k=K_{max}\lor(k\ge2\land\delta_k<\gamma).
$$

§3.5 排除 register token，两个集合分别求每 token RMS 的均值再相加。Appendix C 通过单独的校准 train/validation replay 选择 γ=.2、Kmax=32。

### 论文离线与线上效果

Appendix C 校准验证表 γ=.2 的 Pose AUC@5=72.9，平均 10.3 轮；固定 12 轮 AUC@5=72.6。原文校准场景与报告数据范围有交集。

## 本地复现与边界

### 数据协议与代码映射

只消费已提供的 consecutive camera/image token 数组，验证双均值、严格阈值及最大轮数；没有生成图像状态或测量 SfM 精度。

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.loopmap_stopping import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `latent_change` | 0.15 |

sum_of_means、first_eligible_two、strict_threshold、cap.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

已训练 VGGT 系骨干及大规模多视角循环后训练；阈值校准使用早期 128-view checkpoint 对 8,400 图像组记录全部 32 轮。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

SCALE4D 面向时空轨迹和米制尺度读出；LoopMap 针对多视角重建的同一 latent solver 自适应迭代数。 [同主题参照](../../foundation-models/2611.35119-scale4d/README.md)。
