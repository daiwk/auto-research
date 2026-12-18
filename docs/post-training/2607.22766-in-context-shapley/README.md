# 一阶 ICL Shapley：有向样本影响图

[English](README-en.md)

> CPU L1，一阶 ICL Shapley：有向样本影响图 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2607.22766v1) · [PDF v2](https://arxiv.org/pdf/2607.22766v2) |
| 公司或作者机构 | Yunting Song, Google；相关机构：Google |
| 原始发布日期 | **2026-07-24 03:31:44 UTC** (arXiv v1)，审查固定 v2 2026-10-08 20:38:14 UTC |
| 原作者代码 | [作者公开代码](https://github.com/google-research/in-context-data-valuation/tree/23fee36290d30b5ec7f1b32d8f10aee7ac2d7038)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `in-context-shapley`, CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/in_context_shapley.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

样本作为示例可能改善或伤害近邻预测。作者以 one-shot 与 zero-shot loglik 差构建有向 kNN 图，近似多示例 Shapley。

~~~mermaid
flowchart LR
    A["目标与示例边"] --> B["likelihood 差"]
    B["likelihood 差"] --> C["入/出均值"]
    C["入/出均值"] --> D["局部标准化和独特性"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2607.22766v2#page=3)，版权归原作者所有。Figure 1，PDF 第 3 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\Delta LL_{ij}=LL_{probe}(i,j)-LL_{base}(i),\quad e_i=\operatorname{mean}_{j\in N_{in}(i)}\Delta LL_{ij},\quad\delta_i=\operatorname{mean}_{m\in N_{out}(i)}\Delta LL_{mi},\quad OOK_i=1-|N_{out}|/|N_{in}|.
$$

§3.2 用目标的入邻居加自身作局部 z-score；无出边的 δ 无定义并排除负影响筛选。高 OOK 代表稀有位置，应与破坏性样本分开判断。

### 论文离线与线上效果

附录 A.2 HH-RLHF 全集 160,800 条，一阶估计 9.69 A100 GPU 小时，加 8,500 对 Gemini 仲裁；原文再验证下游 DPO。

## 本地复现与边界

### 数据协议与代码映射

CPU 测量输入为有向邻接、固定 zero/one-shot likelihood；直接计算 e、δ、局部 z 与 OOK，零方差/无出边标记无定义。模型评分及仲裁另属完整实验。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.in_context_shapley import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `anchor_outgoing` | -2 |
| `isolated_ook` | 1 |

directed_influence、isolated_undefined、passive_active_not_equal、local_z.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

HH-RLHF 160,800 条，每条 16 次 Qwen3.5-9B 前向；四卡合计 9.69 A100 GPU 小时、8,500 次 Gemini 仲裁及 DPO 下游重训。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

FEAST 以训练历史与当前聚类分配 rollout 预算；此法用固定预测影响识别有害或稀有数据，从而给数据策展独立证据。 [同主题参照](../2611.33827-feast/README.md)。
