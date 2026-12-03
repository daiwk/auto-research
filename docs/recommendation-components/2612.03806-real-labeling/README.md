# REAL：证据驱动标注与验证约束的 Rubric 演化

[English](README-en.md)

> CPU L1 仅覆盖 Eq6 的 confusion-cell 选择和 Algorithm1 的外部验证 subset 选择。无知识库、LLM 分析/判别/复核或规则生成，不是完整 REAL 标注能力。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance，固定 v1](https://arxiv.org/abs/2612.03806v1)；[固定 HTML](https://arxiv.org/html/2612.03806v1)；[PDF](https://arxiv.org/pdf/2612.03806v1) |
| 公司 / 作者机构 | 一作 Yuansu Hao：Harbin Institute of Technology；首页脚注写明工作于 Kuaishou Technology 实习期间完成。其余作者 Yi Lu、Li Wang、Xialong Liu、Peng Jiang 署 Kuaishou Technology；不是 Google 论文 |
| 原始首次公开日期 | **2026-12-02 13:17:15 UTC**，arXiv v1 |
| 原作者开源代码 | 固定论文及其链接未找到本方法专属执行代码；MSRD/WANDS 数据仓库、Qwen/其他模型链接不是 REAL 源码，不声称穷尽所有渠道 |
| 本地 Adapter / 方法键 | `adapter: null`；方法键 `real-labeling`（域限定身份 `recommendation:real-labeling`）；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/reproductions/real_rubric_components.py`；`tests/test_dec04_industrial_components.py`（共享工业核专测） |

## 原始论文总结

### 背景与主要改动

REAL 把搜索相关性标注分成证据分析、判断、低置信度复核和跨批次 rubric 修订。知识库含 query 历史 top-5 点击视频、视频 dense caption 和版本化规则；Query/Item Analyzer 独立分析，避免候选反过来塑造 query 意图、或 query 诱导视频内容描述。Judge 使用原始输入、分析证据和适用行业规则输出四级相关性、理由与置信度。视频 caption 是模型生成的补充证据，须与可见帧一致，不直接当事实。

最低两档置信度触发 selective counterfactual verification：固定 query/item，逐个检查其他 label 是否有证据与适用规则支持；Final Judge 在初判和通过核验的 alternatives 之间裁决。这里的 counterfactual 指替代标签审查，不是干预实验或因果效果估计。跨批次则从人工核查错误中诊断/聚类模式，按支持数选至多三种模式生成候选规则，在独立 validation 上选择，而非直接把错误标签暴露给待评 Judge。

```mermaid
flowchart LR
 K[点击历史 caption 版本化rubric] --> A[独立Query与Item分析]
 A --> J[Judge标签 理由 置信度]
 J --> V[低置信度替代label证据复核]
 V --> L[最终标签训练teacher再蒸馏student]
 J --> E[人工核查错误 按行业与混淆格聚类]
 E --> P[最多三项候选规则]
 P --> S[固定validation 单项非退化后subset比较]
 S --> K
```

<!-- paper-figure:start -->
### 原论文关键图

[![Figure 1：REAL 判断、复核和规则演化](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.03806v1#page=5)

固定 v1 第 5 页 Fig.1 三面板和完整图注直接裁取、已目视核验，无科学内容修改。[来源、裁切坐标与 SHA256](assets/provenance.json)。版权归原作者，图中完整系统不等于本地已实现。
<!-- paper-figure:end -->

### 核心公式与选择合同

对行业 g 的 reference label y、prediction $\hat y$ 的非对角混淆格，Eq6：

$$
w_{g,y\rightarrow\hat y}=n_{g,y\rightarrow\hat y}|y-\hat y|.
$$

每个行业分别选未被排除、非空的最高分格，不是全局按错误数量取一格。本地返回全部最高分并列，因为原文没有指定这一层 tie-break。Algorithm1 在已由外部 Agent 生成并通过静态检查的至多三项 patch 上，令

$$
a_g(S)=\operatorname{Acc}(\mathcal R_t\oplus S,\mathcal D_{val,g}),\quad
\mathcal Q^+=\{p:a_g(\{p\})\ge a_g(\varnothing)\},\quad
S^*\in\arg\max_{S\subseteq\mathcal Q^+}a_g(S).
$$

只组合 singleton 非退化的 patch；组合分数必须实际验证，不能把单项收益相加。分数相同优先更少改动；剩余同大小平局本地返回所有解。只有严格优于 baseline 才采用，否则该 confusion cell 进入下一轮排除集。`select_validated_patches` 为明确的外部证据合同，要求全部 subset 的 `(correct,total)` 来自同一个固定 validation 切分；数字相同本身不能证明来源相同，调用方仍需保证案例身份/配置固定。

### 论文离线与线上效果

§V-A/TableII：KVAS 私有 6,000 对，公共 MSRD/ESCI/WANDS 各按 seed42 抽 1,000 对；REAL accuracy 为 .754/.861/.581/.707。KVAS 对 HIERA .658 提高 9.6 pp；MSRD 对 LLM-Blender .754 提高 10.7 pp。Acc 使用 exact paired McNemar，F1/kappa 使用 5,000 次 query-cluster paired bootstrap，按 dataset/metric 做 Bonferroni 校正。是作者统一协议的结果，不是本地数值核分数。

§V-D 的 rubric 演化在固定 6,000 对 KVAS 上、关闭 SCV，四轮从 .670 到 .745；这不直接证明适应未来时间分布变化。公共数据的 development/validation/test 在 item 层面隔离，development 6,000 对产生错误，validation 3,000 对比较候选。反馈与评价来源不可混用。

§V-E 下游实验固定 H 个人工标注样本，处理组额外加入 10H 个 REAL 标签，固定同一 Qwen3.5-9B checkpoint 和 5,000 对 held-out 集；在 H=5,000–50,000 的五档预算下提高 3.18–5.18 pp。**这控制了人工预算，但总训练样本量从 H 增到 11H，不能隔离“标签质量”与“数据扩量”的作用。**

线上 REAL 位于离线标注链路，不在请求时评分广告。新增标签继续训练 9B teacher，再蒸馏到在线 BERT student；两组 student 架构、输入特征及 serving pipeline 相同。Kuaishou 搜索广告 11 天 A/B，production BERT control 占 26.92% 流量，REAL-updated teacher 蒸馏 student 占 13.46%；广告收入 **+1.11%**。各组 top-8 结果抽 1,000 query–ad 对人工标注，label0/1 bad-case rate **下降 3 个百分点**，不是相对下降 3%。原文未披露线上显著性区间/p 值，不能补造。该实验支持整条新增标签/teacher更新/蒸馏干预，不独立归因某个 Agent 或本地 selector。

## 本地复现

### 数据协议与代码映射

`select_confusion_cells` 只接收外部 `(industry,human_reference,prediction)` 离线反馈及排除格，执行 Eq6；`select_validated_patches` 只比较外部已验证 subset 的整数计数。没有 Analyzer、Judge、Review/Final Judge、反馈语义聚类、rubric 生成/应用、视频知识库、9B teacher 或 BERT 蒸馏。输入 gold label 只属于隔离反馈/评估簿记，不进入被评 Agent，因为本核根本不执行被评 Agent。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.real_rubric_components import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_industrial_components.py -q
```

### 结果、负控与边界

共享工业专测覆盖本核的分行业加权格、排除/平局、先剔除负 singleton、严格改善、全三 patch 组合、切分总数不一致与不完整证据拒绝。独立审查另用 100 组随机计数与穷举 oracle 对照通过；它们仍是 L1 簿记，不是 100 次能力实验。[CPU seed42/43/44 结构化机制指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码 `0520159e2af04a547fd293ee403cb61e87bcb5a7` 和统一执行回执；不把 fixture count gain 写成标注准确率或 Agent 能力提升，也不把七组件合计时间当作本方法时延。CPU-only，无 CUDA、GPU 验证声明或 Evolve 晋级。

### 同主题比较与边界

实读同属 `retrieval-matching` 的 [Yuanbao rubric 中英正文](../2611.22503-yuanbao-rubric/README.md)。元宝用 query-specific utility rubric 对齐召回、排序和集合选择的训练信号；REAL 根据标注错误修订行业 grade rubric，并通过 validation 选择规则版本。两者都使用 rubric，但可变对象、反馈来源和训练目标不同：REAL subset accuracy 选择不是元宝的 set reward/GRPO 或较差轨迹蒸馏，局部核也不能比较搜索效果。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**，终态 `not_reproduced_high_cost`。§V-A 使用 Qwen3.5-9B 判断、Qwen3.6-27B 复核/演化、多模型 baselines；KVAS 四轮各约 10,000 人工复核反馈，另有公共 development/validation 与私有点击/caption。§V-E 披露标注生产两台服务器、每台八张 V100，约 50,000 labels/day；还需多档 9B 微调、teacher→BERT 蒸馏和 11 天真实流量。单 A100/A30 或 Mac 不承担完整矩阵，不下载模型/数据，不探跑估价；没有本地完整时长/成本测量，也不自动重试或进入实现队列。

### 原文审读与来源

实读固定 v1 首页、§III–IV、Algorithm1、§V-A–E 与表格；Fig.1 三面板和完整图注目视核验。HTML SHA256 `40ae912e24164a088b553ebb4a1a14cd394656b95cd2bf3385ae1dd1605d879b`，PDF `509f1166f796fb3a459201ad8a32bfc419539c3936f02cb078031d4c408b0331`。不声称逐例复核所有人工标签或重跑生产 A/B。
