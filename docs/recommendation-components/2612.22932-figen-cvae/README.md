# FiGen：双向条件生成与目标感知聚合

[English](README-en.md)

> CPU L1，FiGen：双向条件生成与目标感知聚合 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.22932v1) · [PDF v1](https://arxiv.org/pdf/2612.22932v1) |
| 公司或作者机构 | Xiaohua Qi, Kuaishou Technology；相关机构：Kuaishou Technology, Unaffiliated |
| 原始发布日期 | **2026-12-14 18:57:03 UTC** (arXiv v1)，审查固定 v1 2026-12-14 18:57:03 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `figen-cvae`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/figen_cvae.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

短视频粗排需要双塔效率又需要细粒度互动。FiGen 在查询到视频和视频到查询两个方向用条件 VAE 生成多样细粒度表示。

~~~mermaid
flowchart LR
    A["条件 Gaussian"] --> B["重建与 KL"]
    B["重建与 KL"] --> C["多 relevance 样本"]
    C["多 relevance 样本"] --> D["目标注意力"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.22932v1#page=4)，版权归原作者所有。Figure 2，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
L_{rec}=\|\hat E-E\|_F^2/(Md),\quad L_{KL}=\frac1{2M}\sum_{ij}(\mu_{ij}^2+\sigma_{ij}^2-\log\sigma_{ij}^2-1),\quad \beta(u)=\beta_{max}\min(1,u/T_{warm}),\quad \tilde E=\sum_c\mathrm{softmax}_c(q^\top k_c/\sqrt d)v_c.
$$

原论文在训练阶段用目标表示和 relevance 条件恢复生成表示，服务阶段按条件从标准高斯抽样，再由目标侧对生成候选加权。

### 论文离线与线上效果

§5 5 天 A/A 后 7 天 A/B，共 20% 等分流量，AQRR -0.151%、VPD +0.232%、Top4 强相关比率 +0.143%；查询塔 12.43→12.60ms。

## 本地复现与边界

### 数据协议与代码映射

本地逐方向计算给定重建向量和高斯参数的 loss，另计算给定投影上的目标注意力。没有训练 CVAE 或生产双塔；两方向调用该公式后由实际训练器求和。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.figen_cvae import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `full_warm_objective` | 0.2 |
| `target_attention` | 0.957928878 |

reconstruction_exact、kl_per_sample、kl_warmup、target_specific_pooling.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

工业 LVS 集约 6.64 亿训练会话、130 亿查询视频对，双塔和生成器联合训练及快手真实搜索流量。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

OmniPreRank 在粗排与精排权重/状态之间复用计算；FiGen 在塔间用条件生成并做轻量目标交互。 [同主题参照](../2611.40289-omniprerank/README.md)。
