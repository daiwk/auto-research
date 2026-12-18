# Task Operators：ICL 注意力的仿射参数

[English](README-en.md)

> CPU L1，Task Operators：ICL 注意力的仿射参数 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2610.01054v1) · [PDF v2](https://arxiv.org/pdf/2610.01054v2) |
| 公司或作者机构 | Guangzhi Xiong, University of Virginia；相关机构：University of Virginia |
| 原始发布日期 | **2026-10-01 04:50:17 UTC** (arXiv v1)，审查固定 v2 2026-11-19 18:52:44 UTC |
| 原作者代码 | [作者公开代码](https://github.com/gzxiong/task_operator/tree/590464fdb62c5de6b93760cd3aa65a4f95070bb6)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `task-operators`, CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/task_operator_replay.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

传统 task vector 常用加性残差描述示例作用。论文把 context softmax mass 与示例 value 明确分成乘性和加性项。

~~~mermaid
flowchart LR
    A["ICL causal attention"] --> B["提取 w、b"]
    B["提取 w、b"] --> C["无 demo head 输出"]
    C["无 demo head 输出"] --> D["线性投影"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2610.01054v2#page=4)，版权归原作者所有。Figure 1，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
u=w u'+b,\quad w=\sum_{i\notin C}\alpha_i,\quad b=\sum_{i\in C}\alpha_i v_i,\quad o=W_O\mathrm{concat}_h(w_hu'_h+b_h).
$$

§3.1 对同一已测 head 精确成立；§3.2 可固定提取的 w,b 并注入新的 zero-shot head，因此不只注入常量向量。

### 论文离线与线上效果

§4 作者用四个 3B–8B LLM 和八个任务验证提取、稀疏化与独立 replay。单 head 恒等式不代表跨输入能力复现。

## 本地复现与边界

### 数据协议与代码映射

CPU 输入已测 causal attention、value 和 context mask，构造 w、b 与 context-masked u'，独立核对投影输出；没有运行 LLM 或读取测试答案。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.task_operator_replay import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `identity_max_error` | 5.55111512e-17 |

affine_identity、headwise_mass、new_head_input.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

四个 3B–8B LLM、八项任务、逐层激活提取、稀疏选择及独立测试。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Unwrite 用反事实线性状态行删除记忆；Task Operators 回放的是 softmax 注意力下的示例作用，不需要假设线性记忆状态。 [同主题参照](../2612.04321-unwrite/README.md)。
