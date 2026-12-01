# MultiVerse：完整评分、行为约束与基础设施故障分开记账

[English](README-en.md)

> CPU L1评分接口诊断；只聚合已有Boolean verdict，不实现或假冒模型、用户模拟器、LLM judge或35个服务。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses](https://arxiv.org/abs/2611.37957v1) |
| 公司/作者机构 | 一作Sohee Yang：Google DeepMind / UCL；合作Google、Tel Aviv University、MLCommons，按固定v1首页编号署名 |
| 原始首次公开日期 | 可核arXiv v1为2026-11-27 18:59:57 UTC；公告为2026-11-30（cs.AI new、cs.CL cross-list）；PDF内部2026-10-2与仓库created_at不是首次公开证据 |
| 原作者开源代码 | [google-deepmind/MultiVerse](https://github.com/google-deepmind/MultiVerse)，初始公开捕获commit `81ed0402978340cb57f921771c0acee9e33fe589`；评分核对 `2dbed79133752118d58a3ee367f3fa9f0fbac3c8`（2026-12-01） |
| 本地 Adapter / 方法键 | `multiverse-scoring`；无注册Adapter、无Evolve集成 |
| 本地复现代码目录 | [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research)，模块 `multiverse_scoring.py` |

## 原始论文总结

### 背景与主要改动

MultiVerse用35个模拟服务、809个工具测试跨服务任务委托。四种setting为ST、IF、MT、MTIF；任务结果、附加行为约束、主动澄清、模型与harness的组合分别影响成败。四setting并非同一任务简单加减因素，不能直接把差值当单因素因果效应。

~~~mermaid
flowchart LR
 T[任务与公开约束] --> A[受测模型加harness]
 U[受限用户模拟器] -->|仅回答需要的私有信息| A
 A --> S[每任务独立服务状态]
 S --> V[assertion与DB judge]
 A --> R[response和instruction judge]
 V --> C[所有适用项完整且通过]
 R --> C
 E[infra故障或未完成评分] --> D[单独记录 不当失败或成功]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![MultiVerse固定v1 Figure 1：隐藏用户信息、Agent与四种verifier](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.37957v1#page=2)

> 作者的示意任务与改写轨迹，不是本地Agent运行。[来源与裁切](assets/provenance.json)。图中的gold/reference只允许评测侧使用。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.37957v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

$$
Success=Assertion\land DB\land\bigwedge_{d\in Applicable}Verifier_d.
$$

DB必需；final-response依reference_response适用，instruction依任务中实际适用rubric决定。不能因judge没有输出就推断不适用。LLM默认三票多数，缺一票不是既有三票多数的完整记录。actor不得读取gold DB diff、参考答案、assertion源码或私有用户项；只有评测侧judge/用户模拟器可以持有其所需信息。

本文固定v1§4.5将provider、container、verifier故障列作infra并重试，不计Agent失败；可避免的格式错误、拒绝、context/预算耗尽属于Agent执行失败。2026-12-01作者summary.py的完整case路径要求assertion及所有适用维度都有Boolean outcome再计入分母：

$$
Rate=\frac{N_{success}}{N_{success}+N_{failure}}.
$$

必须同时报告unscored/infra/coverage，避免缺评分悄悄变失败或通过。这里的完整case比率也不等于全部请求的无条件成功率。

### 论文离线与线上效果

原文12模型×5harness×396validation任务×3runs=71,280已评分attempts，另有400隐藏test任务。最强组合均值70.0%，开源权重模型最强52.4%；这些是作者离线模拟结果，不是生产A/B，也不是本地数据。用户模拟器受限、gold成功构造和参考模型筛题均带来评测分布边界。

## 本地复现

### 数据协议与代码映射

`majority`只聚合三份外部Boolean票；`expected_dimensions`从任务metadata决定适用性；`score_record`执行完整case与infra隔离；`summarize`保留覆盖率、未评分和分母。没有生成verdict的替代函数、服务执行器、自然语言解析兼容层或假用户。输入fixture中的reference仅用于决定是否需要response judge，不交给任何受测actor；本地没有actor。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.multiverse_scoring import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

测试枚举四项评分的16种真假组合，保留“已知assertion失败但DB尚缺”的unscored例，拒绝把字符串或整数强转Boolean。教学fixture只有完整评分2项，其中成功1项；该0.5仅检验分母算术，不是MultiVerse能力。CPU-only拒CUDA/MPS，无Evolve晋级。

### 同主题比较与边界

[AgentPerturb](../2610.21624-agent-perturb/README.md)要求同目标可解扰动、双侧匹配评分，并保留全部请求的覆盖与未知界；MultiVerse比较不同harness及任务setting，完整case分数本身不提供扰动的配对稳健性或未知总体界。两者都必须报告缺失，不能只展示完整样本比率。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。71,280attempts还配Gemini3.5 Flash用户与Gemini3.1 Pro多维三票judge、隔离容器及重试；单次模型call预算不等化美元/token成本。单A100/A30或Mac不承担该API矩阵。本轮无服务/数据下载、付费调用或gold replay，不自动重试完整实验。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
