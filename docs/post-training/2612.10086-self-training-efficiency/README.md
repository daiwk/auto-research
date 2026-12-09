# 样本效率自训练：按生成 token 衡量难度前沿

[English](README-en.md)

> CPU L1 离线统计核。实现论文的 8/8 分半方差每 token 估计和独立伯努利混合组概率。完整采样与判分实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Sample-Efficient Self-Training and Self-Play for Large Language Models，固定 v1](https://arxiv.org/abs/2612.10086v1) · [全文](https://arxiv.org/html/2612.10086v1) · [PDF](https://arxiv.org/pdf/2612.10086v1) |
| 公司 / 机构 | 一作 Deep Shah 与共同作者 Nehal Kathrotia 均署名 Google，Mountain View |
| 首次公开日期 | **2026-12-06 23:01:15 UTC**，arXiv v1；12 月 8 日为 arXiv 公告日 |
| 原作者代码 | 固定 v1、题名和作者的定向检索中未找到本论文作者公开实现。§VIII-D 表示计划发布完整 rollout 数据、审计日志和评估集，复核时未核到该批作者制品。 |
| 本地 adapter / key | `adapter: null`，方法键 `self-training-efficiency`，完整标识 `post-training:self-training-efficiency` |
| 本地复现代码目录 | `src/auto_research/post_training/self_training_efficiency.py` 和 `tests/test_dec09_self_training_efficiency.py` |

## 原始论文总结

### 背景与主要改动

同样是删去一个题目的 rollout，节约的生成 token 数取决于题目难度和生成长度。论文提出按生成 token 分析自训练各阶段的信号与成本，并以固定 rollout 库检验两个假设。第一项在独立分半下考察每 token 奖励方差与通过率的关系。第二项考察不同评审模型的误判是否相关。本地实现聚焦第一项的单次分半估计。

```mermaid
flowchart LR
 R[每题十六条离线记录] --> A[A 半用通过数分箱]
 R --> B[B 半测奖励方差和生成长度]
 A --> S[按 A 半分箱汇总 B 半]
 B --> S
 S --> T[平均方差除以平均输出 token]
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 1，分半方差每千 token 与生成长度比](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.10086v1#page=8)

图片来自[原论文](https://arxiv.org/pdf/2612.10086v1#page=8)第 8 页的 Figure 1。裁出图和完整图注，版权归原作者所有。论文为 CC BY 4.0。[提取记录](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§VIII-B 将每题 16 条 rollout 随机拆成不重叠的 A、B 两半，每半 $h=8$。按 A 半通过率 $p_A$ 分箱。对同一箱的题目，只从 B 半取通过率 $p_B$ 和平均输出长度 $L_B$，估计每千 token 的奖励方差代理量：

$$
\text{score}(p_A)=1000\frac{\operatorname{mean}\left[\frac{h}{h-1}p_B(1-p_B)\right]}{\operatorname{mean}[L_B]}.
$$

这里是两项均值相除。逐题先除长度再平均会给短题不同权重，重复使用 A 半则会把分箱依据带入方差估计。§II-C 和 §VIII-B 也讨论 $1-p^8-(1-p)^8$，它是独立同分布伯努利条件下取到至少一个成功及一个失败的概率，与图 1a 的方差代理量分别计算。

### 论文离线与线上效果

固定 v1 Figure 1 和 Table III 在静态库上报告，混合结果组的每条输出比全对组长 1.50–2.63 倍。基于分半的主指标上，三个生成器均未检出高于 0.50 的通过率箱有更好表现，Gemini 3.5 Flash 的点估计峰值在 0.625。研究还在同题内测得评审模型之间的误判相关性。本结果来自离线分析，未测在线 RLVR 收益、反复自训练或生产 A/B。

## 本地复现

### 数据协议与代码映射

`split_half_frontier` 接收 16 列布尔或 0/1 整数结果、对齐的非负整数输出 token 数和逐题的 8/8 布尔划分。输入应为固定历史记录，并由调用方事先独立划分。空箱不输出，已有样本但 B 半平均 token 数为零时拒绝计算。`mixed_group_probability` 直接计算八条独立伯努利 rollout 的混合结果概率。组件不抽取答案，也不执行模型或评估任务。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.self_training_efficiency import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec09_self_training_efficiency.py -q
```

### 结果、负控与边界

21 项专项测试覆盖箱中两项均值相除、A 半 token 数隔离、同序重排、常量奖励、近零混合概率和输入校验。[三种子 CPU 机制指标](metrics/component-cpu-seeds42-44.json)使用四道合成题、固定半组计数与长度。种子只更换每题列顺序。未执行论文的 500 次题目 bootstrap、自训练流程、模型采样、评审协议或验证集选参。该代理量仅验证数值合同，未测能力提升、GPU 吞吐或 Evolve。

### 同主题比较与边界

[DAPO](../2503.14476-dapo/README.md)在线收集训练 rollout，动态筛除零方差组，并对保留的 token 做策略更新。本论文先用 A 半推断难度，再用 B 半估计每生成 token 的可用奖励方差。方差代理量能揭示预算按题计数时的偏差，但不能替代策略损失或证明采样策略改善最终能力。

### 完整实验与成本决定

§VIII-A/D 的静态试验使用 592 道筛选后题目、22,605 条有效 rollout、三种生成器和三种评审模型。生成器关闭思考，最大生成 8,192 tokens。评审分析以 704 条冻结记录为输入，涉及模型 API 的预览或内部端点。作者发布承诺尚不能替代本轮可验证输入，单张 A100/A30 或 Mac 也无法覆盖原始模型和采样规模。**成本过高，不复现（审查 DONE）**。未下载模型、任务或 rollout 数据，也未付费调用 API。
