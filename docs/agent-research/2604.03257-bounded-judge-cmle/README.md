# CMLE：带裁判误差约束的评估估计

[English](README-en.md)

> CPU L1，CMLE：带裁判误差约束的评估估计 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2604.03257v1) · [PDF v2](https://arxiv.org/pdf/2604.03257v2) |
| 公司或作者机构 | Minghe Shen, University College London；相关机构：University College London, Google DeepMind |
| 原始发布日期 | **2026-03-11 21:48:40 UTC** (arXiv v1)，审查固定 v2 2026-11-19 16:14:08 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `bounded-judge-cmle`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/bounded_judge_cmle.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

人工标签少但便宜 judge 标签大量存在。CMLE 联合估计真实失败率 θ、judge TPR 与 FPR，并用可辩护的区间约束后两者。

~~~mermaid
flowchart LR
    A["配对计数"] --> B["judge-only 计数"]
    B["judge-only 计数"] --> C["联合似然"]
    C["联合似然"] --> D["投影梯度"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2604.03257v2#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
q=\theta t+(1-\theta)f,\quad L=n_1\log\theta+n_0\log(1-\theta)+n_{11}\log t+\cdots+m_1\log q+m_0\log(1-q).
$$

§4 联合似然的第二项通过边际 q 连接两种数据。投影梯度每步把 θ 和误差率投回预设区间；约束错误会引入偏差。

### 论文离线与线上效果

§7 分别比较真实分类器/judge 与合成分布中的 MSE、bias、variance，并在分层扩展中改变标注预算。

## 本地复现与边界

### 数据协议与代码映射

CPU 直接输入 paired 2×2 count 和 judge-only 两类 count，验证解析梯度与有限差分、投影边界及似然增加。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.bounded_judge_cmle import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `estimated_failure_rate` | 0.298225445 |
| `log_likelihood_increase` | 93.6651718 |

analytic_gradient、bounded_judge、likelihood_increase、probability.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

计数上的估计器可廉价运行；论文完整评测使用多种 Qwen/Llama 分类器和 8B Judge 生成人工/代理配对标签，并扫描预算、分层及重复试验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

RankCert 使用同时区间和弱裁判审计给比较部分序；CMLE 为单一失败率及 judge error 做受约束点估计。 [同主题参照](../2612.04061-rankcert/README.md)。
