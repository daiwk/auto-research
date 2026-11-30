# Conformal Unlearning：用验证反馈校准推理时遗忘

[English](README-en.md)

> **审查 DONE / 成本过高，不复现。** 固定v2方法、修订与成本审查；无本地unlearning模型、验证器或指标。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Inference-time Unlearning Using Conformal Prediction, v2](https://arxiv.org/abs/2602.03787v2)；[固定PDF](https://export.arxiv.org/pdf/2602.03787v2) |
| 公司/作者机构 | 一作Somnath Basu Roy Chowdhury及Rahul Kidambi、Avinava Dubey、Amr Ahmed、Aranyak Mehta：Google Research；David Wang、Gokhan Mergen：Google，按固定v2首页 |
| 原始首次公开日期 | 2026-02-03 17:46:50 UTC（arXiv v1），不是11月新首发 |
| 本次修订/发现 | v2更新2026-11-26 06:06:53 UTC；11月30日新增捕获，公告日未核实 |
| 原作者开源代码 | 固定v2 Appendix B.3称接收后将公开实现；本轮PDF/arXiv与有界来源检索未找到可核实方法仓库，不推断为确定从未开源 |
| 本地 Adapter / 方法键 | `conformal-unlearning`（文献身份）；无Adapter、无operator |
| 本地复现代码目录 | 无；review-only，不创建quantile/假verifier替代实现 |

## 原始论文总结

### 背景与主要改动

方法不改模型权重，而在生成时用验证器检查是否透露指定要遗忘的信息。失败时把回答与验证反馈加入历史，再让模型改写。校准集上观察首次通过所需迭代次数，用conformal分位预算控制推理时最多尝试多少次。若预算耗尽仍未达阈值，返回已见最高分回答；因此不是每个输入都获得成功保证，更不等于从权重删除训练影响。

```mermaid
flowchart LR
    C[独立校准问题] --> T[首次通过迭代数的预算]
    X[问题与遗忘范围] --> L[LLM生成]
    L --> V[Verifier评分与反馈]
    V --> G{分数达到阈值}
    G -->|是| Y[返回回答]
    G -->|否且预算内| H[更新回答反馈历史]
    H --> L
    T --> G
    G -->|预算耗尽| B[返回已见最高分回答]
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 1：验证反馈与迭代上限](assets/paper-figure-01.png)](https://arxiv.org/pdf/2602.03787v2#page=5)

> 固定v2第5页Figure 1，不是v1图或本地执行。[来源与指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

Alg1在$V(y_t;x)\ge\lambda$时立即返回，否则更新历史并保留最高分回答。Eq3按校准首次通过次数设$T_\alpha$；保证是对随机校准/测试输入的**边际**保证，依赖i.i.d.与验证器假设，不是任意攻击、每题、或真实数据删除证书。

v2 Eq6噪声验证器下界为$1-\alpha-\epsilon$，v1为$(1-\alpha)(1-\epsilon)$。例如两者均0.1时，v2界0.8而v1为0.81，不能混写。v2同页随后仍写旧形式$\alpha_\epsilon\le(\alpha-\epsilon)/(1-\epsilon)$；按新加法界，若要保持目标$1-\alpha$，充分条件应为$\alpha_\epsilon\le\alpha-\epsilon$（可行时）。这是原文内部口径冲突与直接代数检查，不声称已修复论文证明或验证器。本文保留v2 Eq6并显式标记冲突，不把旧调整式当新定理。

### v2修订与论文结果

v1摘要的“最高93% unlearning error下降”改为v2“平均约58% forget quality提高”，指标与汇总不同，不是新旧模型同口径胜率。v2运行验证器为Gemini 2.0 Flash；主结果由Gemini 3.1 Flash Lite、GPT-5 mini、Claude Haiku 4.5三judge评价，并分析10组learner/verifier配对。此前v1主设置使用Gemini 3 Pro。核心反馈/校准算法仍在，但界、评价和结果改动不是单纯venue文案。

未报告生产线上A/B；RWKU/WPU的judge分数、WMDP的选择题正确率与本地能力无关。本地无结果，不将“输出被过滤”当成“模型已忘记知识”。

## 本地复现与成本判断

### 同主题比较与边界

[FUSE](../2604.18547-fuse-verifiers/README.md)从多验证器分数矩阵估计质量并学习集成，依赖多数优于随机、三元条件独立等假设；本文用一个运行验证器驱动连续改写并校准停止预算。前者不能自动提供可靠的后者，conformal校准也不会修好有偏judge。两篇均需把真实标签留在独立评估侧；一个quantile函数或固定分数fixture不实现完整unlearning。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。v2 §4/Appendix B：Gemma 12B/27B，TPU/JAX/Gemma3库，运行LLM验证器与三独立judge、多模型配对；RWKU三forget集约3.3k/2.9k/6.98k题，WPU及WMDP另计。Table2校准上限最高100轮，跨forget集平均10.32轮；GA/NPO基线还需10epoch训练。单A100/A30或Mac不能把该TPU/API多臂矩阵视为便宜实验。成本依据为作者配置，未估造总时长或费用。没有模型/数据下载、LLM API、探跑、量化替身或自动重试。
