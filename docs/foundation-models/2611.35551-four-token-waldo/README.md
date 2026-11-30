# Four Tokens to Find Waldo：固定三轮视觉搜索

[English](README-en.md)

> **审查 DONE / 成本过高，不复现。** 本页仅原文方法与成本审查；没有本地prefix训练、裁图Agent或指标，不注册可执行方法。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs](https://arxiv.org/abs/2611.35551v1) |
| 公司/作者机构 | 一作Feng Wang：Google / Johns Hopkins University；Yaojie Liu、Zeeshan Hayder、Vu Minh Hieu Phan、Wen-Sheng Chu：Google；Alan Yuille：JHU；按固定v1首页，非姓名推断 |
| 原始首次公开日期 | 2026-11-26 04:58:51 UTC（v1）；11月30日新捕获，不是当天首发 |
| 原作者开源代码 | 截至2026-11-30，固定v1/arXiv未找到可核实作者方法源码；[项目页](https://4twaldo.github.io/)本轮未取回，不把不可访问写成确定未发布 |
| 本地 Adapter / 方法键 | `four-token-waldo`（文献身份；无Adapter、无执行operator） |
| 本地复现代码目录 | 无；高成本review-only，不创建替代实现 |

## 原始论文总结

### 背景与主要改动

高分辨率图像被压成有限视觉token，小目标会丢失。本文不让VLM无限顺序探索，而是固定三轮：Propose一次提出全部候选crop及各自zoom；Inspect并行分析各patch；Aggregate联合局部发现给最终答案。四个连续可训练prefix token通过监督微调引导冻结VLM，**四token指参数数量，不是只做四token计算**。

```mermaid
flowchart LR
    S[4个可训练连续prefix] --> P[冻结VLM Propose]
    I[原图与问题] --> P
    P --> C[Python crop与zoom]
    C --> B[并行Inspect各crop]
    P --> K[共享Turn1 KV]
    K --> B
    B --> A[Aggregate全部分支证据]
    A --> Y[最终答案]
    T[三轮轨迹SFT] --> S
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 3：固定三轮视觉搜索](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35551v1#page=4)

> 固定v1第4页Figure 3，展示prefix、并行crop分支和KV复用；非本地执行。[来源与裁图指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

第一轮生成$(r,\mathcal C)\sim\pi_\Theta(\cdot\mid S,V_0,q)$；第二轮逐crop生成$a^{(p)}$，不在crop间顺序读取；第三轮条件于全局上下文、r和全部局部发现生成答案。训练只更新$S\in\mathbb R^{4\times D}$，优化三轮轨迹token的SFT负对数似然，视觉encoder、projector、LLM冻结。冻结权重不代表不需要backbone前向/反向传播到prefix。

### 论文离线与线上效果

原文五类细粒度评测，包括WaldoBench、V*、HR-Bench、UNICBench、VDiff-Bench-Gen；报告WaldoBench较Claude Opus4.8高15.3个百分点。迁移crop给外部Gemini的效果属于独立配置，不能等于只训练prefix的单模型结果。未报告线上A/B。本地未复刻任何这些结果。

## 本地复现

### 数据协议与代码映射

无本地模型、训练或推理模块。只保留固定论文、原图与双语方法/教学资料。不存在用gold boxes、gold计划、随机prefix或固定crop夹具替代搜索能力的实现；无CUDA路径、GPU回执或Evolve映射。

### 同主题比较与边界

[ViMoD](../../multimodal-models/2610.12060-vimod/README.md)在生成中用TRACE按因果文本状态改变活跃Fine KV，且原Fine KV保留；本文由第一次生成一次性承诺所有crop，再并行检查，三轮拓扑固定。前者是生成中证据回取，后者是冻结VLM的prefix学习加高分辨率重新编码。不能用普通裁图工具或通用DAG执行器冒充这种学习与搜索。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。Appendix A Table S1：Gemma-4-4B/26B、Qwen2.5-VL-7B，8×A100 FSDP，batch64（每GPU8），3epoch；Table S2为140条人工轨迹种子扩到1400条三轮训练样本，平均9.2crop。还涉及合成数据、人审、五基准及商业模型对照。单A100/A30或Mac不是原配置，无法从20.5–28.7KB prefix权重大小推断低训练成本。成本依据为原文配置，非本地计时；不下载模型/数据、不探跑、不自动重试。
