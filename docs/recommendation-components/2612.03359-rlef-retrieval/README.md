# RLEF：冻结索引上的生态反馈奖励

[English](README-en.md)

> CPU L1，RLEF：冻结索引上的生态反馈奖励 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.03359v1) · [PDF v1](https://arxiv.org/pdf/2612.03359v1) |
| 公司或作者机构 | Ziwei Guan, Meta Platforms, Inc.；相关机构：Meta Platforms, Inc., University of Virginia |
| 原始发布日期 | **2026-12-02 08:05:31 UTC** (arXiv v1)，审查固定 v1 2026-12-02 08:05:31 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `rlef-retrieval`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/rlef_retrieval.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

语义 profile 与目标向量接近并不保证目标排名靠前，因此用线上同款索引评估生成文本对真实生态目标的排序。

~~~mermaid
flowchart LR
    A["生成 profile"] --> B["固定候选排序"]
    B["固定候选排序"] --> C["加权 DR-DCG"]
    C["加权 DR-DCG"] --> D["组内中心化"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.03359v1#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
r=\sum_{k}\frac{g(c_k)}{\log_2(k+1)},\quad R=\mathrm{clip}((r-\mu_0)/\max(\sigma_0,10^{-3}),-10,10)-P_{out},\quad A_i=R_i-\bar R.
$$

反馈目标的 gain 归一化，索引内竞争项 gain 为零但能挤后目标。参考 μ=.0682、σ=.012 固定，输出三条约束带显式罚项。Dr.GRPO 只减组均值，不除组标准差。

### 论文离线与线上效果

§6 两轮各 14 天用户随机测试：零样本语义路径 topline +2.1%；随后换 RLEF 并更新候选排序再 +2.79%。第二轮是组合升级。

## 本地复现与边界

### 数据协议与代码映射

CPU 输入完整固定排序、目标权重和外部格式计数，执行 DR-DCG、固定 z 归一化、格式罚项及中心化；不加载生产 encoder、私有日志或策略。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rlef_retrieval import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `rank_reward_gap` | 0.370797033 |
| `format_penalty` | 2.9 |

hard_negatives_displace、fixed_format_penalty、center_without_variance_scaling.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

私有转化与参与日志、冻结生产索引、3,000 SFT 样本、每 seed 8 rollout 和每步 256 rollout、五次训练与两轮 14 天线上实验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Yuanbao Search 将集合效用用于检索、排序与证据选择；RLEF 的奖励来自固定 app 索引中生态反馈加权的目标排名。 [同主题参照](../2612.29115-yuanbao-utility/README.md)。
