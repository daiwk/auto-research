# Fuxi：角色条件化的深度残差读出

[English](README-en.md)

> CPU L1，Fuxi：角色条件化的深度残差读出 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.09674v1) · [PDF v1](https://arxiv.org/pdf/2612.09674v1) |
| 公司或作者机构 | Yatai Ji, University of Hong Kong；相关机构：University of Hong Kong, Meta |
| 原始发布日期 | **2026-12-06 12:23:24 UTC** (arXiv v1)，审查固定 v1 2026-12-06 12:23:24 UTC |
| 原作者代码 | [作者公开代码](https://github.com/facebookresearch/fuxi/tree/d2b7a5be4655c6b38f5dacf959c28902890148b9)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `fuxi-role`, CPU L1 |
| 本地复现代码 | `src/auto_research/multimodal_models/fuxi_role_residual.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

统一理解与生成模型同用骨干时，token 角色对不同深度信息的需求不同。Fuxi 在深度、宽度、表示三层协调，深度支路按角色学习 source 权重。

~~~mermaid
flowchart LR
    A["深度源集合"] --> B["按角色查询"]
    B["按角色查询"] --> C["RMSNorm key softmax"]
    C["RMSNorm key softmax"] --> D["原值混合"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.09674v1#page=4)，版权归原作者所有。Figure 3，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\alpha_{n,i}^{r}=\mathrm{softmax}_i((q_n^r)^\top\mathrm{RMSNorm}_n(s_i)),\qquad x_n^r=\sum_i\alpha_{n,i}^r s_i.
$$

§4.1 每角色对候选残差源作 softmax；norm 只算匹配分数，混合仍用原值。宽度的 role-pooled MoE 和统一 VAE 为另外两条路径。

### 论文离线与线上效果

§7 评估三层组合对理解和生成的收益，消融在 1.5B 基座控制其它结构。原文同时覆盖图像/视频任务。

## 本地复现与边界

### 数据协议与代码映射

本地给定多层 residual source、token role、角色 query 和 norm gain，按原式算权重及混合；没有训练 MoE、VAE 或完整 Transformer。

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.fuxi_role_residual import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `first_role_source_mass` | 0.945664552 |

role_changes_source、source_axis_normalized、uses_original_values、mixed_by_role.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

统一理解生成骨干，Qwen2.5-1.5B 消融底座，深度/宽度/VAE 联训，预训练全局图像/文本 batch 分别 3,072/1,024，多模型评测。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

DeepCrossAttention 分别用深度历史构造 Q/K/V；Fuxi 深度机制由 token 角色查询残差源并保持原值。 [同主题参照](../../foundation-models/2502.06785-deep-cross-attention/README.md)。
