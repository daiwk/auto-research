# BAD：用平稳分布替代显式回退

[English](README-en.md)

> CPU L1，BAD：用平稳分布替代显式回退 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.07775v1) · [PDF v1](https://arxiv.org/pdf/2612.07775v1) |
| 公司或作者机构 | Zhe Li, Zhejiang University；相关机构：Zhejiang University, Alibaba Group, Hangzhou City University |
| 原始发布日期 | **2026-12-04 16:40:27 UTC** (arXiv v1)，审查固定 v1 2026-12-04 16:40:27 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `bad-backtrack`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/bad_backtracking.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

生成式推荐的语义 ID 错在高层前缀时，前向解码难以补救。BAD 训练一个冻结主模型上的回退头，再用解析平稳分布改分。

~~~mermaid
flowchart LR
    A["合法前缀子节点"] --> B["前向概率 p 与回退 q"]
    B["前向概率 p 与回退 q"] --> C["平稳解"]
    C["平稳解"] --> D["原解码器"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.07775v1#page=3)，版权归原作者所有。Figure 2，PDF 第 3 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
Z=1+\sum_v p_v/q_v,\quad \pi_f=1/Z,\quad \pi_v=(p_v/q_v)/Z.
$$

Eq. 7–9 的马尔可夫链从父节点按 p 进入子节点，子节点按 q 返回、其余概率自循环。原文直接用子节点平稳质量替换前向分数，不能把它误作 p(1-q) 或丢掉父节点质量。

### 论文离线与线上效果

§4.2 的 2026-09-16 至 20 日广告实验每臂随机 10% 合格用户，REV +1.26%、CTR +1.03%、GMV +0.42%，作者报告 p<0.05。

## 本地复现与边界

### 数据协议与代码映射

输入合法子节点上归一化的 p 与严格正 q；检查平稳方程、质量守恒及反例排序。没有学习回退头、构造语义 ID 或运行 beam search。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.bad_backtracking import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `parent_mass` | 0.207633588 |
| `corrected_second_score` | 0.610687023 |

stationary、unit_mass、branch_reordered、parent_mass_retained.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

冻结生成式推荐器及回退头、多公开数据集、私有工业集 305.7 万用户/2,995 万交互和广告线上流量。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

GRAM-RR 在检索表示训练中对齐意图 rationale 与点击/负例；BAD 改变生成 ID 解码时每个前缀的子节点分数。 [同主题参照](../2612.12974-gram-rr/README.md)。
