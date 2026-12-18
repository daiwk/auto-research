# 元宝搜索：查询特定 Rubric 的文档与集合效用

[English](README-en.md)

> CPU L1：显式子标准覆盖、新鲜度权威加权、质量否决与集合冲突/冗余扣分。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.29115v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.29115v1) · [HTML 正文](https://arxiv.org/html/2612.29115v1) |
| 公司 / 作者机构 | 一作 Yu Lu 署 Tencent Inc.；机构：Tencent Inc.、Wuhan University |
| 首次公开日期 | **2026-12-17 16:47:51 UTC**，arXiv v1，2026-12-18 公告 |
| 原作者代码 | 截至 2026-12-18 固定论文及有界作者仓库检索未找到公开专用源码。 |
| 本地 adapter / key | `adapter: null`, `yuanbao-utility`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/yuanbao_utility.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

供 Agent 回答使用的搜到文档需要提供具体可用证据，逐条相关性排序不能表达互补性与冲突。新版 Yuanbao Search 将查询拆成带权主标准和可独立判断的子标准，统一生成文档标签与集合监督，再训练 retriever、FineGist ranker 和 Gist Selector。

~~~mermaid
flowchart LR
    A["查询 Rubric 与可核验子标准"] --> B["文档覆盖及权威新鲜度"]
    B["文档覆盖及权威新鲜度"] --> C["集合合格覆盖并集"]
    C["集合合格覆盖并集"] --> D["冲突与冗余计数"]
    D["冲突与冗余计数"] --> E["必需标准门槛与效用"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.29115v1#page=5)，版权归原作者所有。Figure 1，PDF 第 5 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\omega_{ik}=\omega_i/K_i,\quad C=\sum_{ik}\omega_{ik}s_{ik},\quad
s_{fresh}=\max(0,1-a/(2\tau_q)),\quad
U_d=v_{qual}\operatorname{clip}(\widetilde C[1-\rho_q(1-s_{fresh})]+b_{auth},0,1).
$$

$$
C^+=\sum_{ik}\omega_{ik}[D^+_{ik}\cap S\ne\emptyset],\quad
P_{con}=\lambda_{con}\sum_{ik}|X_{ik}\cap S|,\quad
P_{red}=\lambda_{red}\sum_{ik}\max(0,|D_{ik}\cap S|-1).
$$

$$
U_{net}=\operatorname{clip}(C^+-P_{con}-P_{red},0,1),\qquad
U_S=\begin{cases}\min(U_{net},\kappa)&\text{missing essential evidence}\\U_{net}&\text{otherwise}.\end{cases}
$$

§3.1.2–3.1.3 Eq. (1)–(9)：必需主标准任一无覆盖时先把文档覆盖封顶 kappa，而权威 bonus 的阈值大于 kappa。年龄到 tau 时新鲜度为 0.5，到两倍 tau 归零；质量否决后效用为零。集合只为满足指定权威、新鲜度及质量的证据支付一次子标准权重，但冲突按所有被选中的矛盾证据逐条计数，冗余按全部匹配证据超过一次的数量计数。净效用裁剪后再检查集合必需项。

### 论文离线与线上效果

固定 v1 §5.2 Table 2：真实元宝搜索 5% 生产流量、14 天 A/B，独立加 utility-aligned retrieval/ranking/selection 对 agent answer GSB 提升 +1.92%/+4.89%/+6.85%，三个单项 p<0.05。完整链路 +11.30%，小于单项之和 13.66%，不同论文版本的线上数字分别记录。本文为新的 arXiv 身份 2612.29115。

## 本地复现与边界

### 数据协议与代码映射

`Rubric` 接收正且归一的主权重、子标准数、必需项索引、权威/新鲜度要求及显式阈值。`DocumentEvidence` 提供文档 ID、匹配和冲突布尔向量、来源 bonus、证据年龄与质量判定。`document_utility` 和 `set_utility` 执行式 (1)–(9)，唯一文档 ID 避免同一文档重复选择。日期未知时须由外部明确给出保守年龄；语义标注和 corroborated value 判定不由局部计分器生成。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.yuanbao_utility import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

在三种子构造的价格/补充信息场景中，只有补充信息的缺必需项文档效用封顶 0.25 且无 authority bonus。两份合格互补文档的集合效用 1，额外放入未合格但重复且矛盾文档后降至 0.75。另测半衰期、质量否决及重复 ID。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§3–5 依赖真实搜索流量、查询特定 rubric 构建、多个 teacher/LLM、FineGist 4B 和 Gist Selector；检索持出组包含 47 万及 380 万 query-document 对，线上还需两周流量。公开固定文稿未提供完整可核验专用源码。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

11 月 17 日另一论文 Yuanbao Rubric Alignment（2611.22503v1）描述由 rubric 导出的召回排序与正向 GRPO、差分蒸馏。当前新稿给出逐文档年龄、权威性、硬否决和逐子标准集合惩罚的细化公式。两稿都用 rubric，但旧核是另一种集合奖励和后训练目标。 [同主题参照](../2611.22503-yuanbao-rubric/README.md).
