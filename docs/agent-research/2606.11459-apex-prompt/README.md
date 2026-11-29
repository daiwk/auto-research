# APEX：谱系驱动的数据分层与评测预算计划核

> `component_only`、L1 CPU机制诊断；不生成提示、不执行LLM或judge，不是完整APEX或Evolve能力。完整实验**成本过高，不复现（审查 DONE）**，不自动重试。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection](https://arxiv.org/abs/2606.11459v1)，方法与结果固定于[v1 PDF](https://arxiv.org/pdf/2606.11459v1) |
| 公司/作者机构 | Fei Wang、Si Si、Inderjit S. Dhillon：Google；Cho-Jui Hsieh：UCLA，按固定PDF第1页署名 |
| 原始发布日期 | **2026-06-09 21:22:06 UTC**，arXiv v1；不是2026-11-29新首发 |
| 原作者开源代码 | **未找到作者APEX实现仓库**（核查2026-11-29）；固定全文、arXiv及Google详情未提供可核实方法源码。论文链接的APO/GEPA仓库是基线，不是APEX源码 |
| 本地 Adapter / key | `adapter: null`；`apex-prompt`；`auto_research.agent_research.apex_prompt.diagnostic` |
| 本地复现代码 | `src/auto_research/agent_research/apex_prompt.py`；`tests/test_nov29_apex_prompt.py` |

### 历史补录与来源差异

[Google目录详情](https://research.google/pubs/apex-efficient-prompt-optimization-with-dynamic-data-selection/)使用别名“APEX: Efficient Prompt Optimization with Dynamic Data Selection”，摘要称平均提升15.1%；固定v1标题及Table1分别为Gemini的**11.2个百分点**与Gemma的**6.8个百分点**。本页采用固定论文，不融合冲突数字、不猜未公开版本。目录页面日期也不能覆盖arXiv首发时间。

该URL已在本库Nov27原始目录捕获中出现；Nov18的`google-source-review.json`甚至已记录其`2606.11459`身份并按历史日期分流，但当时明确未做方法审查、未接收目录条目。本轮补的是**历史方法审查与受限组件**，不是新目录增量、首次发现身份或从无变化近期池凑出的新文。证据定位见[本轮主源记录](../../research-audits/nov29-latest/apex-primary-review.json)。全局审查水位不因此推进。

## 原始论文总结

### 背景与主要改动

同一提示谱系的候选往往在许多样本上全对或全错，全部重测浪费预算；随提示改进，哪些错误可修、哪些样本可区分候选也会改变。APEX不更新模型权重，而是用稀疏历史成绩动态分层：Mixed-Fail优先用于外部LLM批评/变异，Mixed-unknown必须进入候选比较，再用正负配额检查修复与回退。Easy/Hard只是近期观测的一致性，不是永久难度或因果可修复性证明。

```mermaid
flowchart LR
 H[开发集稀疏谱系历史] --> V[逐样本最近k个有效结果]
 V --> B[Easy Hard Mixed × 当前缓存0 1 unknown]
 B --> M[未使用Mixed-Fail优先 其次Hard-Fail]
 M --> L[外部Critique和Mutate 本地未实现]
 B --> P[Mixed-unknown必选与正负配额]
 P --> C[只请求新候选及父提示缺失cell]
 C --> E[外部真实评测 本地仅接收数值]
 E --> U[同一集合严格比较 更新缓存与alpha]
 U --> H
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文Figure1：谱系、动态分层、变异与选择](assets/paper-figure-01.png)](https://arxiv.org/pdf/2606.11459v1#page=3)

图片来自[原论文](https://arxiv.org/pdf/2606.11459v1#page=3)第3页Figure1；保留完整原图和图注，仅裁去无关正文及留白，版权归原作者所有。图中的LLM变异和完整提示搜索不在本地范围。[来源与裁剪记录](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

Algorithm2及Eq.6–7先删除未观察的$\varnothing$，再对每个样本独立取最近$k$个有效结果：

$$
R_i=\{s(P,x_i):P\in\operatorname{last}_k(H^{(i)}_{\mathrm{valid}})\},\qquad
\operatorname{Tier}(i)=\begin{cases}E,&\operatorname{Set}(R_i)=\{1\},\\H,&\operatorname{Set}(R_i)=\{0\},\\M,&\operatorname{Set}(R_i)=\{0,1\}.\end{cases}
$$

这不是截取最后$k$行再把空值填0。当前提示的缓存状态与历史tier是两个维度，共九桶$B_{T,s}$；当前提示可不是历史最后一个候选。Eq.8从$(B_{M,0}\cup B_{H,0})\setminus U$取变异错误，正文优先Mixed-Fail，整个当前可用失败池用尽后才清空$U$。

Algorithm1及Eq.9–10为：

$$
D_{\mathrm{req}}=B_{M,\varnothing},\quad R=N-|D_{\mathrm{req}}|,\quad
k_{\mathrm{pos}}=\lfloor\min(\alpha,\rho_{\mathrm{mix}},\rho_{\mathrm{all}})R\rfloor,\quad
k_{\mathrm{neg}}=R-k_{\mathrm{pos}}.
$$

正池先$B_{M,1}$后$B_{E,\varnothing}$，负池先$B_{M,0}$后$B_{H,\varnothing}$，无放回；$D_{\mathrm{eval}}$是必选、正、负三组并集。只在同一集合上新候选**严格更好**时接受，并令

$$
\alpha_{t+1}=\alpha_t+\beta\mathbf1[P_{\mathrm{new}}\succ P_{\mathrm{curr}}].
$$

$\alpha$不额外裁剪到1，Eq.10中的min负责限制配额。父提示已有结果直接复用；没有缓存的父cell与所有新候选cell都须真实评测。因此$N$是样本配额，不必等于新增调用数。论文实现段将每轮100记作$T$，而Algorithm1用$N$表示该预算，本地明确命名`budget_items`避免混淆。

### 论文离线与线上效果

固定Table1的跨三任务平均准确率如下，均是作者结果，不是本地测试结果：

| 模型 | 初始提示 | APEX | 绝对提升 |
| --- | ---: | ---: | ---: |
| Gemini 2.5 Flash | 49.3% | 60.5% | 11.2个百分点 |
| Gemma 3 27B | 41.2% | 48.0% | 6.8个百分点 |

在Gemini IFBench上，APEX为52.3±1.4%，GEPA为41.2±0.9%；Table3仅Hard采样为30.3%，说明不能把“更难”直接当“更有信息”。未报告生产线上A/B。各方法、token和评估call预算不可混同；论文没有给出完整总费用或足以复现所有重复的完整seed清单。

## 本地复现

### 数据协议与代码映射

`SparseHistory`保存唯一提示ID、有序谱系、开发样本ID与二元成绩/None，不包含query、参考答案、隐藏全成绩表或测试数据。部分分须由外部评测按论文“只有满分算1”先转换；本地拒绝0.5而不擅自解释。每个提示只有一行，增量评测填充父行并追加新候选行，避免重复计算同一缓存为多代历史。

`stratify`对应Alg2/Eq6–7；`sample_mutation`对应Eq8和usage reset；`plan_selection`对应Alg1的预算、优先级与缓存请求；`accept_results`对应同集合比较、父缓存补全、候选历史写入和Eq9。调用者必须提供**显式**$\rho_{\mathrm{mix}},\rho_{\mathrm{all}}$：原文没有规定当前行稀疏时分母如何定义，本地不把缺失当失败或从未观测oracle表推导pass rate。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.apex_prompt import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov29_apex_prompt.py -q
```

### 结果、负控与未规定情形

合成成绩表上的52项合同测试已通过：有效历史lookback、九桶、Mixed优先、用尽后重置、向Easy/Hard-unknown补配额、父缓存复用、精确cell账本、严格胜出/平局与alpha更新、拒绝额外/遗漏结果、数值溢出及统一诊断返回合同。三seed只改变桶内无放回排列，重放同一外供成绩表；它们不是三次模型实验，不证明准确率或费用改善。

冻结源码`f3318a8a1c801103a16138d460e80adee0558a32`后，APEX与HFE两个组件分别执行CPU seeds42/43/44，全部checks为真；**两个组件三seed合计约0.0087秒**，不是APEX单项耗时，更不是提示优化、LLM推理或能力效果。见[APEX正式组件指标](metrics/component-cpu-seeds42-44.json)与[本轮原始统一执行记录](../../research-audits/nov29-latest/raw-cpu.json)。

以下情形显式拒绝，不暗加启发式：某样本全历史未见（正常Alg1应由初始全评测避免）、必选Mixed-unknown超过$N$、某正负池无法填配额、剩余全局call不足、非空未使用失败池不足$m$。最后一种只在整个失败池用尽才重置，不发明半批跨周期补齐；零失败也不制造变异数据。缓存是外供观测合同，不能证明评测器可靠或观测真实。

### 同主题比较与边界

实际阅读的同主题代表：[CROP](../2604.14214-crop/README.md)改变准确性/长度双文本反馈及提示目标；[EvalAlloc](../2610.37276-evalalloc/README.md)拟合固定item参照并分配/校准评测预算。APEX用谱系近期二元结果决定**取哪些数据**，不拟合响应模型，也不添加长度惩罚。论文中的APO/GEPA是外部基线，不在本库假称已有同名实现；APEX复用其提示变异范式，却把重心移到动态数据选择。这些局部组件不支持本地统一能力排名。

### 完整实验与成本决定

§5要求每次优化5000次评估调用，3任务、2个目标/元优化模型、APO/GEPA/初始提示基线、重复与消融；还要Critique/Mutate调用、Gemma3-27B推理、Gemini2.5Flash及FACTS多阶段LLM judge。开发/测试规模分别为IFBench500/294、SimpleQA Verified700/300、FACTS660/200。lookback5、mutation batch5、每轮样本100、初始anchor0.2、成功步长0.03是论文配置，不是本地调参结果。

相对一张A100或A30或Mac，完整矩阵明显高成本；精确总时长、调用费用与seed总数未报告，本地不编造估计值。**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`，不下载权重/数据、不执行付费API或昂贵探针、不自动重试。纯CPU计划核不要求GPU回执。没有LLM生成、真实benchmark评测、完整提示优化controller、候选能力收益或可执行Evolve接入。
