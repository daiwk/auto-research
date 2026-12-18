# Selective RL Transfer：隔离与选取谱更新

[English](README-en.md)

> CPU L1，Selective RL Transfer：隔离与选取谱更新 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2610.08659v1) · [PDF v2](https://arxiv.org/pdf/2610.08659v2) |
| 公司或作者机构 | Suxin Ji, Independent Researcher；相关机构：Independent Researcher, University of Electronic Science and Technology of China, Chongqing University |
| 原始发布日期 | **2026-10-06 16:43:55 UTC** (arXiv v1)，审查固定 v2 2026-12-03 10:01:44 UTC |
| 原作者代码 | 固定论文声明[匿名源码](https://anonymous.4open.science/r/selective-rl)，本轮读取返回 HTTP 401，未验证公开可取源码。 |
| 本地 adapter / key | `adapter: null`, `selective-rl-transfer`, CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/selective_rl_transfer.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

直接把 donor 最终权重插到 VLM 同时带入初始化位移与 RL 更新。论文分离两者，并匹配截断谱更新的 Frobenius 范数。

~~~mermaid
flowchart LR
    A["B/R/V 对齐"] --> B["Δ=R−B"]
    B["Δ=R−B"] --> C["rank-k SVD 与同范数"]
    C["rank-k SVD 与同范数"] --> D["独立 αβ 合成"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2610.08659v2#page=4)，版权归原作者所有。Figure 1，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\Gamma=B-V,\ \Delta=R-B,\quad\hat\Delta_k=\frac{\|\Delta\|_F}{\|P_k\Delta\|_F}P_k\Delta,\quad W=V+\alpha\Gamma+\beta\hat\Delta_k.
$$

§3.2 对各矩阵独立 rank-k 截断后恢复原 Frobenius 范数，保留 source update 大小；§3.3 比较 donor 插值与 α=0 的直接转移。

### 论文离线与线上效果

§4 对三个约 8B VLM 的配对 donor、独立 H1 验证和 H2/H3 冻结测试比较 rank-one、全量和其它谱方向；原文强调不能仅凭压缩能量推断迁移能力。

## 本地复现与边界

### 数据协议与代码映射

CPU 小矩阵 SVD、能量比例及两系数组合，独立验证 norm、rank、初始化位移差；没有加载 donor 权重或选择线上系数。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.selective_rl_transfer import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `retained_energy` | 0.941176471 |
| `selected_norm` | 4.12310563 |

norm_matched、rank_one、energy、composition_isolates_init.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

三个约 8B 视觉模型及对应 donor 权重、逐矩阵分解、完整独立生成评测；Full/Selective 验证搜索单列 3.0 GPU 小时。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Trait Selection Decomposition 从训练梯度解释行为变动；Selective RL Transfer 在端点权重上分开阶段位移与谱方向。 [同主题参照](../2612.04323-trait-selection-decomposition/README.md)。
