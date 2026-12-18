# FLEx：从失败上下文反向外推 logits

[English](README-en.md)

> CPU L1，FLEx：从失败上下文反向外推 logits 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.21487v1) · [PDF v1](https://arxiv.org/pdf/2612.21487v1) |
| 公司或作者机构 | Zirui Wang, Meta Superintelligence Labs / UC Berkeley；相关机构：Meta Superintelligence Labs, UC Berkeley, UCLA, University of Southern California, Cornell University |
| 原始发布日期 | **2026-12-14 04:53:26 UTC** (arXiv v1)，审查固定 v1 2026-12-14 04:53:26 UTC |
| 原作者代码 | [作者公开代码](https://github.com/facebookresearch/FLEx/tree/a00ac13105e5945203ca5d71eb748c8746376f80)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `flex-failure`, CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/flex_failure_guidance.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

重复采样忽略之前的错误，直接把失败放进新上下文又可能保留其偏差。FLEx 对同一模型的干净/失败条件预测做对比。

~~~mermaid
flowchart LR
    A["失败历史"] --> B["两路固定 logits"]
    B["两路固定 logits"] --> C["外推与干净门控"]
    C["外推与干净门控"] --> D["下一 token"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.21487v1#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
z_{flex}=(1+\lambda)z_c-\lambda z_f,\quad z_c(v)\geq\max_u z_c(u)+\log\alpha.
$$

Appendix A.5 的 Qwen3 coding 反向配置互换外推方向但仍用 clean mask。λ、α 和方向应基于独立验证集冻结。

### 论文离线与线上效果

§3 在 Qwen3 多规模、Granite、Ministral 和数学/代码/指令任务检查 solve@k；作者将历史子采样扩展到 256 次尝试。

## 本地复现与边界

### 数据协议与代码映射

CPU 输入同一词表已测的 clean/failure logits；覆盖零强度、反向 mask 和低概率屏蔽。没有生成历史、模型 sampling 或 verifer。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.flex_failure_guidance import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `guided_margin` | 1.9 |

zero_strength、extrapolates_away、plausibility_blocks_unlikely、reverse_keeps_clean_mask、formula.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Qwen3 从 4B 到 235B-A22B，另含 Granite、Ministral；每步双上下文前向、最多 256 次尝试、多基准与后训练。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

React-OPSD 在反思标记下恢复动作级教师监督；FLEx 在测试时改变下一 token 预测，由之前失败提供对比。 [同主题参照](../2612.07712-react-opsd/README.md)。
