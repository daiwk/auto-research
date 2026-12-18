# CURE：同用户跨域奖励校准与合组

[English](README-en.md)

> CPU L1，CURE：同用户跨域奖励校准与合组 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.04785v1) · [PDF v1](https://arxiv.org/pdf/2612.04785v1) |
| 公司或作者机构 | Hyeongjun Yun, SK Telecom / KAIST；相关机构：SK Telecom, KAIST |
| 原始发布日期 | **2026-12-03 01:08:22 UTC** (arXiv v1)，审查固定 v1 2026-12-03 01:08:22 UTC |
| 原作者代码 | [作者公开代码](https://github.com/cpark88/CURE/tree/5f2359ba4d18f13940f4c527003f5472470b9365)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `cure-coupled`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/cure_coupled_rewards.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

跨域用户不重叠时，伪跨域反馈比本域真反馈更噪。CURE 让两个 prompt 共享同一历史并先对齐奖励尺度再联合归一化。

~~~mermaid
flowchart LR
    A["同用户两任务"] --> B["跨域矩匹配"]
    B["跨域矩匹配"] --> C["合并组"]
    C["合并组"] --> D["共享相对优势"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.04785v1#page=4)，版权归原作者所有。Figure 3，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
a=\sigma_{in}/(\sigma_{cr}+\epsilon),\quad b=\mu_{in}-a\mu_{cr},\quad\hat r_{cr}=ar_{cr}+b,\quad A=(\hat r-\bar{\hat r})/(\mathrm{Std}(\hat r)+\epsilon).
$$

§3.2.1 本域不变，跨域先均值/标准差校准，然后把两个等量组拼接。常数跨域组被映射到本域均值，仍参与共享归一化。

### 论文离线与线上效果

Appendix I 四臂用户随机试验，CTR 14.07% 对 ML 9.04%，相对 +55.7%；对同样给 rationale 的 GRPO 臂 12.88%，绝对 +1.18pp。

## 本地复现与边界

### 数据协议与代码映射

本地仅对调用者提供的单一用户两组数值奖励做校准/优势计算。没有构造伪用户、训练跨域推荐器或对线上效果作归因。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cure_coupled_rewards import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `joint_advantage_std` | 0.999998775 |
| `flat_cross_advantage` | 0 |

calibrates_mean、calibrates_scale、joint_zero_mean、constant_cross_changes_shared_scale.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

跨领域伪样本生成、多域 LLM SFT/GRPO，以及 2025 年 8–12 月四臂私有生产试验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

KL-MOPD 由初始学生与多教师 KL 确定蒸馏权重；CURE 从同一用户当前 rollout 的矩动态校准跨域。 [同主题参照](../2610.36973-kl-mopd/README.md)。
