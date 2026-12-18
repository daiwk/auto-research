# ProofEvolve：形式证明 DAG 的闭合度与持续积累

[English](README-en.md)

> CPU L1：外部已核 AND-OR DAG 的闭合度和反事实前沿增益。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2608.26334v1) · [固定正文 PDF](https://arxiv.org/pdf/2608.26334v1) · [HTML 正文](https://arxiv.org/html/2608.26334v1) |
| 公司 / 作者机构 | 一作 Wenqian Ye 署 University of Virginia / Meta AI；机构：University of Virginia、Meta AI |
| 首次公开日期 | **2026-08-26 19:15:27 UTC**，arXiv v1，本轮未重新核到原公告日期 |
| 原作者代码 | [公开作者代码](https://github.com/facebookresearch/proofevolve/tree/f684acd849771dc3a56d160d44017461aac984d6)。公开仓库创建于 2026-12-17T02:46:29Z，固定源码与 README 已核。 |
| 本地 adapter / key | `adapter: null`, `proofevolve`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/proofevolve_closure.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

单个完整证明的成功/失败无法给未闭合证明提供细粒度反馈。ProofEvolve 以 Lean kernel 接纳的 proof constructor 和子义务形成 AND-OR DAG。LLM 提议分解、修复和 schema 重组，archive 以结构描述符保存不同策略；已经闭合的子图可以抽象为跨题可复用 schema。

~~~mermaid
flowchart LR
    A["当前目标与已核 DAG"] --> B["LLM 提议及 Lean kernel 验收"]
    B["LLM 提议及 Lean kernel 验收"] --> C["AND-OR 闭合度与前沿增益"]
    C["AND-OR 闭合度与前沿增益"] --> D["策略 archive"]
    D["策略 archive"] --> E["跨目标 schema 库"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2608.26334v1#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\rho(e)=\frac{1}{|ch(e)|}\sum_{u\in ch(e)}\rho(u),\qquad
\rho(s)=\begin{cases}1&\text{closed}\\0&\text{open leaf}\\\max_{e\in out(s)}\rho(e)&\text{otherwise}\end{cases},
$$

$$
\rho(D)=\rho(r),\qquad \Delta_D(s)=\rho_D^{[s\mapsto1]}(r)-\rho_D(r).
$$

§4.2 Eq. (8)–(13) 对合取子义务等权聚合，在替代边间取最大值。已闭合状态得 1，开放叶为 0；正权重及 DAG 归纳使根值为 1 与闭合等价。若将一个开放前沿的值反事实固定为 1，再重算根值，就得到调度增益。论文 archive 同格严格择优、以闭合度 softmax 选父体。

### 论文离线与线上效果

§5.1 Table 1 使用同一 Claude Opus 4.8 与匹配预算，ProofEvolve 在 PutnamBench、IMO-LeanProofBench 和 CombiBench 的 solve rate 为 71.2%、53.3%、49.0%，平均 57.8%；LEAP 平均 50.5%，CombiBench 为 50.0%。每个成功证明另由 Lean 核核验。此为离线形式证明结果。

## 本地复现与边界

### 数据协议与代码映射

`verified_closure` 接收已经过外部核验的有限声明图，空子集边表示闭合证明，完全没有边表示开放叶。拒绝未声明子状态、重复合取子项及循环；用 Fraction 精确均值，避免浮点数把很接近 1 的未闭合状态四舍五入成 1。`frontier_gains` 重算可达开放叶的反事实根增益。本地不生成 Lean 证明，也不访问作者的已证目标答案。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.proofevolve_closure import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

构造一条半闭合合取边和一条开放替代边，根值 0.5。任一未证叶的反事实根增益 0.5；外部宣告闭合一个叶后才得到 1。共享子图、循环与缺失节点在单测中另外核对。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§5.1 使用 Claude Opus 4.8 API、Lean/Mathlib、三套完整数学基准的并行尝试和核验；作者开源模型托管最大并行 224 张 B200。论文 8 月首发，Meta 官方仓库 12 月 17 日创建并公开已验证证明。完整闭环按成本结案。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

AlphaEvolve 通过可执行评测给程序候选打分和演化；ProofEvolve 针对形式目标保留 Lean 核接纳的义务图，局部得分来自证明结构。外部程序分数和本地有理数闭合度各有明确语义。 [同主题参照](../2506.13131-alphaevolve/README.md).
