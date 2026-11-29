# HFE：把“至少答对一次”与“每次都答对”分开测

[English](README-en.md)

> `component_only` / L1 CPU 评估侧数学核。没有被测模型、LLM judge、真实题目或 Agent；不是 HFE 分数、能力复现或 Evolve 晋级证据。完整实验**成本过高，不复现（审查 DONE）**，不自动重试。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Humanity’s First Exam: Measuring the Reliability Floor of LLMs](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)；固定为本轮 SHA256 指纹对应的官方 2026-11-24 报告，未核到 arXiv 身份，不构造 arXiv ID |
| 公司 / 作者机构 | 第一作者 Oran Kelly，Google DeepMind；作者团队另含 Google Cloud、Google Research，按报告第1页署名 |
| 首次公开日期 | 官方报告封面及[Google 官方公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/)均为 **2026-11-24**；仅日精度，精确 UTC 未提供，`published_at: null`，不以 PDF 创建时间猜首发 |
| 公告 / 发现日期 | 公告 2026-11-24；本轮 2026-11-29 经官方报告及公告补录，不是当天新首发或新 arXiv 公告 |
| 原作者开源代码 | 未找到可独立核实的作者源码仓库。报告及公告只明确链接 [Kaggle 公开题目子集](https://www.kaggle.com/datasets/deepmind/hfe-public)与[榜单](https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard)；动态页面未提供可读文件清单，本轮未核实其是否附 harness，不把“未核到”写成“确定未发布” |
| 本地 Adapter / 稳定键 | `adapter: null`；key `hfe`；`auto_research.foundation_models.hfe.diagnostic` |
| 本地复现代码目录 | `src/auto_research/foundation_models/hfe.py`；`tests/test_nov29_hfe_components.py` |

## 原始论文总结

### 背景与主要改动

一次成功不能保证反复调用和表面变体都正确。HFE把易于人类解答的任务组织成四题 family：一个 seed 和三个保持子能力、任务逻辑与难度的变体，**不要求答案相同**。最终136个family、544题，含316题图文与228题纯文本，覆盖20个子类别；112题/28个完整family公开，432题/108个family留作私有holdout。

作者先从社交媒体失败案例等构建分类，创作新题，并要求校准模型至少出错一次；315个五题family经人类3/4正确门槛、歧义/答案质量审查及变体标准化，剩136个四题family。人类仅解seed，不是所有变体与反复采样。这个对抗筛选集用于暴露盲点，不能直接估计日常请求总体错误率。

```mermaid
flowchart LR
 A[新seed与任务保持变体] --> B[校准失败与人类质量筛选]
 B --> C[136个四题family]
 C --> D[单轮零样本每题6次生成]
 D --> E[隔离judge核对答案]
 E --> F[逐题至少一次与全对估计]
 F --> G[family联合可靠性与差值]
```

<!-- paper-figure:start -->
### 原论文关键图

[![HFE Figure 3：相同模型的能力上限、逐题可靠性与family可靠性](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf#page=7)

图片来自[原论文](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf#page=7)第7页 **Figure 3**，版权归原作者所有（**©2026 Google. All rights reserved**）。完整原图与图注均保留，只裁无关正文和留白，已经目视核对；[来源、坐标与指纹](assets/provenance.json)。图中是作者报告的 Gemini 4 Carbon high-effort 结果，不是本地测量。公开数据的 CC-BY-4.0 许可不等于论文图片许可。
<!-- paper-figure:end -->

### 核心公式

每题采样 $n=6$ 次，正确次数为 $c$，论文主设置 $k=4$。Eq.1使用**无放回组合估计**，不是 $(c/n)^k$：

$$
P_{\mathrm{any}}(c)=1-\frac{\binom{n-c}{k}}{\binom nk},\qquad
P_{\mathrm{all}}(c)=\frac{\binom ck}{\binom nk},\qquad pass@1=c/n.
$$

组合数上项小于 $k$ 时为0。四题family $f$ 的 Eq.2 为：

$$
family\ pass@k(f)=1-\prod_{j=1}^{4}(1-P_{\mathrm{any}}(c_{fj})),\qquad
family\ pass^{k}(f)=\prod_{j=1}^{4}P_{\mathrm{all}}(c_{fj}).
$$

前者是 $4k$ 次里**任意一次**成功，不是“每个变体至少成功一次”；后者要求四题各 $k$ 次都正确。Family Reliability Gap是二者差，先逐family计算再宏平均。`family pass^1`只测试每题各取一次的变体一致性。bootstrap应整family重采样，不能把相关变体拆开。Table4的饱和family上限特例用Wilson区间；本地只提供显式配置的整簇百分位bootstrap，不声称复现该Wilson列，也不把退化区间当确定性保证。

### 论文离线与线上效果

Table4在18个模型最高所测reasoning档位比较：GPT-6.2 Astra为pass@1 **97.8%±1.5**、family pass^4 **92.4%±4.3**；Gemini 4 Neon相应为 **96.8%±1.5**、**85.8%±5.8**，其family上限均为100%。这些是论文的95%区间半宽和配置，不是本地测量，也不以区间重叠排名断言显著胜负。全部18模型的family差距为7.6–80.1个百分点。

§4.6两位模型judge分别把73%和72%的错误答案归于视觉感知；它们本身也是被测模型，人工只spot-check，不是全面人类因果标注。§4.3中Gemini 4 Carbon从low升到high，数学/算法family可靠性55.1%→97.5%，视觉66.8%→69.9%；额外推理并非所有感知错误的解法。未报告生产线上A/B，也未测试工具Agent工作流。

## 本地复现与边界

### 数据协议与代码映射

`prompt_metrics`执行Eq.1；`family_metrics`执行Eq.2；`summarize_families`对完整四题family宏平均；`family_cluster_intervals`按family有放回抽簇并重算均值。调用方必须提供已在评估侧独立判定的正确次数，整数范围 $0\le c\le n$；模块没有题目、reference answer、生成器、自动judge或选答功能。被测actor不应读取gold；本轮根本没有被测actor。

公开题目与私有holdout均未下载。n/k可显式改变以核公式，默认6/4才是论文主设置。bootstrap的随机库、2000次默认重采样及线性百分位插值是本地操作配置，论文未给这些超参，不能称逐位重现作者区间。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.hfe import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_nov29_hfe_components.py -q
```

### 结果、负控与边界

诊断输入是四个**教学控制family的正确次数**，不是伪造模型输出。例：`[5,6,6,6]` 的family上限为1，family全对为1/3；`[0,6,6,6]` 上限仍为1而全对为0。这显示指标语义，不说明任何模型好坏。seed只改变同一控制矩阵的bootstrap抽样，三seed也不是三次独立能力试验。

独立测试穷举小规模无放回子集和四题联合事件，核零/全对、一个坏变体、先乘后平均、变体排列不变与完整簇重采样；拒绝bool/小数/越界计数、残缺family、非法n/k、非CPU与非法seed。CPU不需要GPU凭据。

冻结源码 `f3318a8a1c801103a16138d460e80adee0558a32` 的HFE CPU三seed（42/43/44）全部检查通过：[正式组件结果](metrics/component-cpu-seeds42-44.json)与[原始运行记录](../../research-audits/nov29-latest/raw-cpu.json)保留逐seed检查和源码指纹。本批HFE与APEX两个CPU组件各三seed的**合计实测约0.0087秒**，不是HFE单篇耗时。该计时只对应小型数学核，不是模型评测、HFE完整实验或GPU性能结果。

### 同主题比较与边界

已实读同属 `evaluation-and-evidence` 的 [ProEval](../2604.23099-proeval/README.md)。ProEval用其他模型历史逐题评分形成GP先验，主动选择下一道评分并估计总分；HFE定义在完整任务family上怎样同时测重复可靠性和变体稳健性，不主动挑题。主动只选容易失败的family再取均值会改变HFE估计对象，不能把失败发现和代表性总体分数混为一谈。本地二者都只是显式评估侧数学核，没有真实模型评测或节省调用的实测结论。

### 完整实验与成本决定

§3.3每模型配置需544题×6次=3264次生成；Table4共18配置=58,752次，Appendix TableA1共29模型/52个reasoning配置=**169,728次生成**，还需LLM答案判定、错误归因和跨judge审查。§4.7为公开子集选择另拟合2PL IRT，使用早期26配置的84,864条评价；不把该选择池简单加到总数以免重复计数。

432题私有且多闭源模型/推理档位依赖付费API，单A100/A30或Mac不能替代这些服务与holdout。精确总费用/耗时未给，不编造美元或GPU小时。完整实验**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`，无模型/数据下载、无付费调用、无探跑、无自动重试/实施队列。小整数CPU指标核是独立的有限交付，不重开高成本完整实验。

### 来源核对

官方报告快照SHA256：`85e79e40d23a12f8834e6f3e8608cf698388b4a9aa9570a13ce2548ff0623ba5`，28页；完整读正文/附录，公式pp6–8、成本pp8/16/23，Figure3完整caption已视检。主URL未标版本号，因此以日期与内容指纹固定，不称“v1”。Google官方公告明确日期并直接链接此报告；精确UTC与作者源码状态保留未核，不从第三方转载推断。本篇为2026-11-29发现的历史官方报告补录，不推进全库审查水位，不宣称全网穷尽。
