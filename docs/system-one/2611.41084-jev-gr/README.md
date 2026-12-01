# Jev-GR: Autoregressive Semantic ID Prediction with a Decision LLM for Generative Recommendation

[English](README-en.md)

> L1 CPU机制组件；不是完整模型能力复现，不进入Evolve晋级。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2611.41084v1](https://arxiv.org/abs/2611.41084v1) |
| 一作所属机构/公司/学校 | Jingyu Li，Tianjin University；合作者详原文首页 |
| 首次公开日期 | 2026-11-30T12:48:11Z（arXiv v1）；公告日期本轮未核，非猜测 |
| 原文开源代码 | 固定v1/arXiv与本轮有界作者源码检索中未找到已核实专属仓库；不等同确认从未发布。 |
| Adapter | 无完整adapter；CPU组件 `jev-gr` |
| 本地复现代码 | [`src/auto_research/foundation_models/jev_gr.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/foundation_models/jev_gr.py) |

## 原始论文总结

### 背景与主要改动

Jev-GR把决策模型改为按catalog生成商品语义ID，并通过结构限制降低无效输出。虽然应用是推荐，作者来自高校、固定v1没有生产A/B；本轮按System One/JEV决策模型应用收录，不把它当工业线上证据例外，也不与工业收益混排。

### 核心公式

catalog trie每个prefix的合法子节点集合为C(p)。仅在有多个合法子节点的位置计入分叉数F_i：

$$
L=\frac1B\sum_i\frac{-\sum_t\log P(y_{i,t}|p_{i,t})}{\max(1,F_i)}.
$$

单子节点的条件概率为1，log概率为0。先逐样本平均再batch平均，不能把所有样本的分叉token混成一次全局均值。解码先对全部合法子节点softmax，再去掉只包含已见商品的分支，保留原累计路径log概率；过滤后重新归一化会改变未见商品之间的排序。

同一语义码发生碰撞时给所有商品路径统一追加suffix，非碰撞商品也追加确定性suffix以保持等深度；不能只延长碰撞组。

### 论文离线结果

§5.2/Table1在Industrial数据报告Recall@20 .0893（SASRec .0721），Tools .0453（TIGER .0349）。均为作者公开离线协议，不是本地测量、生产A/B或我们已经加载2B模型的证据。论文没有报告线上部署，本页不补造。

## 本地复现

### 数据协议与代码映射

`Catalog`校验等长整数semantic codes并显式处理碰撞；`Catalog.beam`接受调用方提供的prefix logits，先合法归一化再过滤seen；`fork_loss`执行Eq9且拒绝singleton非零log概率。CPU诊断只用三个商品和显式教学logits，并实际反向loss；语义码、文本表示与分数都不是预训练模型输出。

### 结果与负控

独立负控比较全部叶路径概率和合法beam，覆盖已见集合改变但未见概率不被重归一化、统一suffix、逐样本分叉平均与大相等logit数值稳定性。没有文本编码器、RQ-kmeans、OpenJev前向、LoRA训练、全量catalog评测或Evolve晋级；L1算子成功不证明推荐能力。

<!-- paper-figure:start -->
### 原论文关键图

[![jev-gr 原论文 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41084v1)

原论文Figure 2，完整图例及图注已目视核对；[提取坐标、许可与SHA](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.41084v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

## 运行、成本与复现边界

§5.1/§5.5使用Qwen3.5-2B文本编码器与OpenJev2B、LoRA r8/alpha16；单RTX4090训练64.1/106.5分钟，测试约2小时32分/4小时29分，还需多臂消融与预处理。完整实验成本过高，不复现（审查DONE），不先下载或探跑。

本地统一执行[冻结命令与预检](../../research-audits/dec01-latest/preflight.json)，不下载模型、不训练完整网络、不调用API，CPU42/43/44仅检查机制。[三seed结构化指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码与原始结果，不作为能力排行。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.jev_gr import diagnostic; print(diagnostic(42, device="cpu"))'
```
