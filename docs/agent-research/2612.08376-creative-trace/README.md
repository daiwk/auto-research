# CreativeTrace：长会议中观点的出处与结局

[English](README-en.md)

> CPU L1：已解析答案的严格评分、核心族汇总及基线以上余量。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.08376v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.08376v1) · [HTML 正文](https://arxiv.org/html/2612.08376v1) |
| 公司 / 作者机构 | 一作 Jiazheng Li 署 Google DeepMind / King’s College London；机构：Google DeepMind、Google Research、King’s College London、ETH Zurich |
| 首次公开日期 | **2026-12-04 22:30:39 UTC**，arXiv v1，本轮未重新核到原公告日期 |
| 原作者代码 | 论文声明发布重构脚本和评分器，截至 2026-12-18 固定文稿及[官方出版页](https://deepmind.google/research/publications/275202/)未定位可核验源码下载链接。 |
| 本地 adapter / key | `adapter: null`, `creative-trace`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/creative_trace.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

多人讨论中首次提及一个主意、第一次为它理由辩护、后来衍生的版本与最后决定可能属于不同说话者。CreativeTrace 在 246 场真实会议的 8,667 个 idea unit 上标注了提及、起源、谱系、评价和结局，并由标注确定性产生题目。参考答案留在外部评分器。

~~~mermaid
flowchart LR
    A["会议转录"] --> B["带标识的观点和事件"]
    B["带标识的观点和事件"] --> C["四类核心题及三探针"]
    C["四类核心题及三探针"] --> D["严格匹配与分族聚合"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.08376v1#page=4)，版权归原作者所有。Figure 2，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
A_{\mathrm{core}}=\frac{\sum_{f\in\mathcal F_{12}}c_f}{\sum_{f\in\mathcal F_{12}}n_f},\quad
A_{\mathrm{macro}}=\frac{1}{12}\sum_{f\in\mathcal F_{12}}c_f/n_f,\qquad
h_f=\frac{A_f-b_f}{1-b_f}.
$$

Appendix H–J 的主口径对 12 个核心族逐题严格匹配。集合答案要求集合相等，有序路径保持次序，T-consensus 同时核对三个角色集合与结局渠道。解析失败记错并单独计数，显式弃答只能匹配标注弃答。Q_trans 只入 Lineage 诊断，三道 Reasoning 探针族属于单列方面。主分按题数加权，等权宏平均和基线以上余量是补充口径；本地由调用者提供已固定基线。

### 论文离线与线上效果

原文 §3 与 Appendix M Table 19 的 6,490 道 natural-context 核心测试题中，Gemini 3.7 Flash 核心分 60.1%，汇总朴素基线 32.6%。Q_mention 的严格集合匹配很难，补充 set F1 会改变部分模型排序。完整题库 73,974 题含 128k twins。未报告生产线上 A/B。

## 本地复现与边界

### 数据协议与代码映射

`exact_match` 接收调用方已经解析的标识、集合、路径或角色结构，`core_summary` 要求 12 个核心族均有输入并积累正确数与总数，`headroom` 保留低于基线的负值。`ABSTAIN` 为本地的类型化标记，模型原始文本解析、标签词表校验与语义判断留给外部协议。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.creative_trace import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

固定种子诊断构造 12 个正确核心题、一个漏元素集合、一个解析失败路径和一个核心外题，核对核心分 12/14、解析失败率 1/15 与负 headroom。排序过的路径、集合漏元素和错误角色均有负控。它只验证评分器处理人工构造输入的行为。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Reproducibility Statement 与 Appendix L 说明十二模型采用 API，合计约 110 亿 prompt tokens，且需要真实转录重构、完整题库及长上下文矩阵。作者称发布重构脚本与评测器，固定论文和官方出版页中未定位可核验代码下载链接。完整对照超出本轮预算。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CTXGAP 在同题不同任务记录视图间测重要事实可恢复性，并以任务为聚类单位。CreativeTrace 在原始会议中要求精确标注的角色、集合和谱系，核心指标按题数加权。两个任务的参考答案与采样单位各自独立。 [同主题参照](../2610.20003-ctxgap/README.md).
