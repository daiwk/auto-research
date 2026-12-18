# S1-SHAP：概率饱和时的 logit-link 归因

[English](README-en.md)

> CPU L1，S1-SHAP：概率饱和时的 logit-link 归因 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.12521v1) · [PDF v2](https://arxiv.org/pdf/2611.12521v2) |
| 公司或作者机构 | Julien Delaunay, Independent Researcher；相关机构：Independent Researcher |
| 原始发布日期 | **2026-11-09 14:58:53 UTC** (arXiv v1)，审查固定 v2 2026-11-30 14:59:36 UTC |
| 原作者代码 | [作者公开代码](https://github.com/j2launay/jev-decision-models-xai/tree/20b560e67e79fc9c023e3c5e02ae6cf292775f29)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `s1-logit-shap`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/s1_logit_shap.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

Typed decision model 输出概率而非自然语言，概率接近 1 时移除重要特征可能只产生很小变化，导致概率空间归因压缩。

~~~mermaid
flowchart LR
    A["固定 coalition"] --> B["裁剪概率 logit"]
    B["裁剪概率 logit"] --> C["Shapley kernel"]
    C["Shapley kernel"] --> D["端点效率约束"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.12521v2#page=4)，版权归原作者所有。Figure 1，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
v(z)=\log\frac{\mathrm{clip}(p_z)}{1-\mathrm{clip}(p_z)},\quad\pi(z)=\frac{M-1}{\binom M{|z|}|z|(M-|z|)},\quad\sum_i\phi_i=v(\mathbf1)-v(\mathbf0).
$$

§3.3.3 固定 ε=1e−4，对同一 coalition 重新作加权线性代理。空集和全集锚定端点，logit-link 不消除非线性交互。

### 论文离线与线上效果

论文在 Noul e-SNLI 的概率和 log-odds 代理分别报告不同目标的中位加权 R² .028/.333，明确不能当作同目标性能比较。

## 本地复现与边界

### 数据协议与代码映射

CPU 用既有 coalition 及预测概率解受效率约束的最小二乘；未抽取实际模型 token、不查询模型、更不将归因等同因果解释。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.s1_logit_shap import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `logit_total` | 3.2 |
| `probability_total` | 0.25416739 |

logit_additivity、probability_efficiency、saturation_compresses.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

多种 typed/基线模型权重、多个数据集、黑盒 coalition 与扰动查询、模型时延及 bootstrap 评估。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CrossIRT 从外部模型榜单结果估计可迁移测量关系；S1-SHAP 从固定单题 coalition 输出估计局部特征归因。 [同主题参照](../2612.04148-crossirt/README.md)。
