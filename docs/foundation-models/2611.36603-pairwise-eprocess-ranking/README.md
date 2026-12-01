# Pairwise e-process Ranking：把标签预算花在有区分力的比较上

[English](README-en.md)

> CPU L1 数值机制诊断；不调用LLM预测器或人工标注服务，不声称复现完整排行榜。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Sample Efficient Ranking of Language Models Using Pairwise Comparisons](https://arxiv.org/abs/2611.36603v1)；[固定全文](https://arxiv.org/html/2611.36603v1) |
| 公司/作者机构 | 一作Somnath Basu Roy Chowdhury：Google Research；合作University of Southern California，按固定v1首页编号署名核验 |
| 原始首次公开日期 | 2026-11-26 19:40:31 UTC，arXiv v1；公告为2026-11-30（cs.LG new）；2026-12-01为新增捕获日 |
| 原作者开源代码 | 截至2026-12-01，固定v1、arXiv与本轮Google官方源码检索未找到方法仓库；未找到不等于确认从未发布 |
| 本地 Adapter / 方法键 | `pairwise-eprocess-ranking`；无注册Adapter、无Evolve集成 |
| 本地复现代码目录 | [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models)，模块 `pairwise_eprocess_ranking.py` |

## 原始论文总结

### 背景与主要改动

LLM排名同时决定比较哪两个模型、用哪个prompt收集偏好。本文对一对模型维护两个方向的e-process；预测器只用prompt文本及已观察历史提出有区分力的问题，真实标注才更新证据。排序器请求比较，误差预算按估计难度分配。偏好可能循环，因此保证针对同一排序器在真实两两胜者下的输出，不是全局最优排行榜。

~~~mermaid
flowchart LR
 S[排序器请求模型对] --> A[预算分配alpha]
 A --> P[仅历史可见的prompt预测]
 P --> Q[全支撑主动采样]
 Q --> J[查询所选prompt的真实偏好]
 J --> E[双向e-process]
 E -->|未过阈值| P
 E -->|声明胜者| C[缓存无序模型对]
 C --> S
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定v1 Figure 1：自适应两两评估和排序](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36603v1#page=6)

> 原文第6页Figure 1，显示排序器、prompt采样、人工判断和重要性修正，不是本地测量。[来源与裁切记录](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.36603v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

目标分布为p，实际采样分布为q，Y=1偏好第二个模型。Eq4的更新是整个下注因子乘p/q：

$$
E_t^\pm=E_{t-1}^\pm\frac{p(X_t)}{q_t(X_t)}
[1\pm\lambda_t(Y_t-1/2)],\quad\lambda_t=4(\nu_t-1/2).
$$

不能把它改写成1±λ(p/q)(Y−1/2)。ν由此前重要性加权标签估计并加cap；本条标签不能参与选择自己的下注。Eq8方向proposal为q⁺∝p(ν/(1−ν))^π，反方向取倒数，由累计资本混合，再加κp保证全支撑。声明门槛1/α；平局µ=0.5若要控制任一错误声明需2/α，预算用尽允许未决。

Eq17解凸代理目标Σlog(1/αij)/Gij，约束Σα≤δ、ΣΔ̂α≤ε及α≤cap，得到αij=min(cap,1/[Gij(ξΔ̂ij+ζ)])。本地以嵌套二分求双乘子。正rate、非负gap估计须在排名前固定；不是用test真值选超参。gap预算不是全局Q-regret界，成本代理也不是实际自适应排序耗时最优。

### 论文离线与线上效果

原文Table2在LMArena/PPE/UltraFeedback使用约6.8%–21.8%标注预算，排序质量接近全数据基线；存在循环偏好，不能称找到了唯一真排名。本文是离线偏好评测，未报告生产线上A/B。论文百分比不计作本地结果。

## 本地复现

### 数据协议与代码映射

`active_proposal`执行Eq8–10；`PairwiseState`执行Eq4/11/12；`allocate_error`实现Eq17；`cached_mergesort`缓存无序对并保留返回方向。预测器仅收到已经观察的history；judge独立提供被采样prompt的标签。组件不实现Gemini预测、embedding/BLR、真实模型响应生成或人类评分。诊断中显式给定的概率和小型排序比较器仅为算术测试，绝非模型评估结果。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.pairwise_eprocess_ranking import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec01_google_components.py -q
```

### 结果、负控与边界

测试以独立枚举核对null下资本期望、以独立SLSQP核对双预算凸解，检查平局门槛、先下注后揭示标签、未决不强行选胜者。CPU-only，拒绝CUDA/MPS；只记录机制检查，不声称真实标签节省、排行榜质量或能力提升。三seed不会升级为L2，正式冻结结果由本轮统一执行记录提供。

### 同主题比较与边界

[ProEval](../2604.23099-proeval/README.md)用历史逐题相关性建立GP，估计一个模型的总体分数；本文判定一对模型的偏好方向并把比较交给排序器。GP后验方差减少不等于e-process的错误声明控制。两者都不能预读尚未查询的目标标签。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。Table5每次ranking的选择器约2.6k/9.1k/4.4k次LLM调用，约USD 22 / USD 70 / USD 280；仅三dataset×三次重复就约USD 1,116，尚未计其他arm、响应生成或人工标注。替代Gemma4 26B也不等于免费。资源仅单A100/A30或Mac；只执行上述CPU数值核，无模型/数据下载、付费API、CUDA或自动重试。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
