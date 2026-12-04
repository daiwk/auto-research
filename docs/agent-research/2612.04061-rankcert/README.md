# RankCert：在弱裁判与污染预算下认证排行榜

[English](README-en.md)

> `component_only`，CPU `l1_mechanism` 统计核；不运行 Agent、语义裁判或真实排行榜评测。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [RankCert](https://arxiv.org/abs/2612.04061v1)；[固定 v1 全文](https://arxiv.org/html/2612.04061v1) |
| 公司/作者机构 | 南加州大学、北京大学、澳门大学、曼彻斯特大学、Stevens Institute of Technology、西湖大学；不是 Google/Meta 论文 |
| 原始首次公开日期 | **2026-12-02 15:59:49 UTC**，arXiv v1；12 月 3 日代码提交和本轮收录不是论文首发日 |
| 原作者开源代码 | [hobezhang816/Rankcert](https://github.com/hobezhang816/Rankcert)，MIT；审查固定提交 `c80a6d0848b6beb114800120bce8b34042c25e89`，独立实现公式、未复制上游代码 |
| 本地 Adapter / 方法键 | `adapter: null`；`rankcert`；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/agent_research/rankcert.py`；`tests/test_rankcert.py` |

## 原始论文总结

### 背景与主要改动

排行榜中的“通过测试”不一定是语义正确，公开任务还可能受训练污染。给原始通过率加普通误差条，只处理抽样误差，没有处理两个偏差通道。RankCert 从通过项审计得到假阳性区间，以污染预算扣减下界，以已检测假阳性的下界压低上界，再认证不能重叠的模型关系；不能认证时保留弃权。

```mermaid
flowchart LR
 Y[固定通过矩阵与审计] --> U[假阳性上下界与污染预算]
 U --> F[逐项 floor 与 ceiling]
 F --> I[同时区间与部分序]
 F --> E[可预测下注 e-values]
 E --> B[e-BH 接纳或 no-go]
 I --> A[未解决关系保留弃权]
```

<!-- paper-figure:start -->
### 原论文关键图

[![RankCert 原始 Figure 2：审计到排行榜证书的流程](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.04061v1)

图片来自[原论文](https://arxiv.org/pdf/2612.04061v1)，版权归原作者所有。实际保存的字节来自作者[固定提交](https://github.com/hobezhang816/Rankcert/blob/c80a6d0848b6beb114800120bce8b34042c25e89/code/figures/pipeline.png)的原始 PNG，原始字节未修改，非 PDF 裁剪。已目视核验全部四阶段、箭头和 admit/no-go 条件。[来源、SHA256 与获取例外](assets/provenance.json)。图示不是本地能力结果。

完整图注意译：输入是 M 个 Agent、n 个任务的二元排行榜矩阵。第一阶段对通过项分层审计，得到假阳性下界 u−，以及仅在 A1 或完整审计下有效的上界 u+；第二阶段把 stale/fresh 通过率差转成污染扣减 c。第三阶段由它们形成逐项 floor f=Y(1−u+)−c 和 ceiling g=Y(1−u−)+v(1−Y)，v 为可能正确的失败项提供信用；有限样本半径和 Bonferroni/maxT 同时性再扩成 clean 区间 [L,U]。第四阶段以不重叠区间认证部分序、名次集合和 top-k（FWER），并把下注 e-values 交给 e-BH：floor 形成需 A1 和实例独立性的 admit，ceiling 形成 A1-free 的反射 no-go。u−压低 ceiling；当审计与样本量足够时，证书可能支持与原始分数相反的结论。这里保留原图注全部机制与条件，非逐字引用，也不暗示本地实现了图中全部区间方法。
<!-- paper-figure:end -->

### 核心公式

对一个预先规定的审计层，N 个通过项中检测到 k 个假阳性，Eq.2 用 Clopper–Pearson 两侧区间：

$$
u^- = B^{-1}(\delta/2;k,N-k+1),\quad
u^+ = B^{-1}(1-\delta/2;k+1,N-k).
$$

k=0 时下界为 0，k=N 时上界为 1；本地要求 N≥1。多个层的联合审计保证须事先分配 δ，不能把每层 95% 当成全表 95%。更重要的是，检测型审计的上界仅覆盖“被检测到”的假阳性，不能自动解除 A1。

给定官方二元结果 Y、污染扣减 c 和失败项正确性上界 v，Eq.3–4 为：

$$
f=Y(1-u^+)-c,\qquad g=Y(1-u^-)+v(1-Y).
$$

f 的负值必须保留至求均值；先截到 0 会抬高 floor。A1 要求 u⁺ 覆盖真实假阳性，A2 要求平均 c 覆盖公开到干净目标的膨胀。A3 是 pass-is-necessary（v=0），或 v 覆盖“已失败项实际正确”的条件概率。c 是有依据的预算或敏感性参数，不是从通过矩阵自动测出的污染率。

本地选择原文明确允许的 Hoeffding + Bonferroni 变体，M 个模型、n 个独立或满足相应条件均值界的单位，δ=α_rank/(2M)。floor 固定范围 [a,b]，ceiling 范围 [0,1]：

$$
L_m=\max\{0,\bar f_m-(b_m-a_m)\sqrt{\log(1/\delta)/(2n)}\},\quad
U_m=\min\{1,\bar g_m+\sqrt{\log(1/\delta)/(2n)}\}.
$$

严格 L_m>U_j 才有 m≻j；接触或重叠时弃权。名次集合为 [1+#{j:L_j>U_m}, M−#{j:U_j<L_m}]，再据此认证 top-k in/out。审计和污染预算失败概率另计，总误覆盖预算不是仅 α_rank。

Eq.8 的 admit 资本为 ∏ᵢ[1+λᵢ(fᵢ−τ)]，反射 no-go 为 ∏ᵢ[1+λᵢ(τ−gᵢ)]。本地采用论文允许的**固定可预测下注**，分别取 λ=γ/(τ−a) 和 γ/(b−τ)，0<γ<1，保证全部因子严格正；用 log 资本避免溢出。**未实现原实验的 truncated-Kelly、empirical-Bernstein、WSR 或 maxT bootstrap**。e-BH 取满足 E_(k)≥M/(α_gate k) 的最大 k。

no-go 不需要 A1，但仍需要有效 ceiling/A3，以及 A4 的固定、分数无关顺序和逐单位条件均值界。跨 Agent 的 e-value 可以任意相关，不等于同一 Agent 内任务可以任意相关。预设 cluster 均值允许簇内相关；簇间仍需相应条件。大小不等的 cluster 被等权处理，不能自动当成原来的逐任务加权目标。

### 论文离线与线上效果

| 原文设置 | 作者报告 | 必须保留的解释 |
| --- | --- | --- |
| Verified：172 Agent、500 题，maxT 无偏差扣减 | 57.2% 成对关系获认证，相邻关系 0%，第一名仍未决 | 不是本地 Hoeffding 核的实测结果 |
| 专家审计的 29 个高分 Agent | 406 对关系中 0 对获认证 | 样本分辨率不足，不表示模型能力相同 |
| 全 172 Agent no-go，干净门槛 50/60/70% | 39/72/127 个被认证低于门槛 | A1-free，不是无假设；repo-cluster 后为 6/13/49 |
| 20 Agent 联合 human-audit 上界 | 50% 门槛仅 3 个联合接纳 | 单模型 95% 的 17 个不能当联合保证 |
| 已知目标半仿真 | naive clean-FDR 0.39–0.77，RankCert 为 0，接纳 10/29 | T3 估计器验证，不是未知真实干净能力测量 |

未报告生产线上 A/B。全文实验、表格和部署门槛都是离线排行榜分析；不能因为出现 deployment 一词就按工业线上实验收录。

## 本地复现

### 数据协议与代码映射

`clopper_pearson` → Eq.2；`clean_envelopes` → Eq.3–4；`simultaneous_intervals` → Eq.6 的 Hoeffding 变体；`certified_order` → Eq.7；`betting_log_evalue` / `e_bh` → Eq.8 与 theorem gate；`cluster_means` → 附录的预设簇均值。

`certify` 的 A1/A3/A4 开关是**调用者声明，不验证假设成立**。默认关闭：无 A1 的正向 floor 为 0 且禁 admit，无有效 ceiling 时 U=1 且禁 no-go；无相应条件均值声明时返回 [0,1] 且无 gate 决策。不能靠把布尔开关改成 True“测出”真实语义正确率。诊断输入只是小型合成官方结果矩阵和固定演示审计预算，没有 Agent 读 gold 的流程。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.rankcert import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_rankcert.py -q
```

### 结果、负控与边界

定向 26 项单测通过，覆盖 CP 极端计数、非法输入、负 floor、指定范围、严格部分序、e-BH 最大 k、log 溢出防护、枚举 Bernoulli 反射零假设资本均值、A1 缺失时禁接纳、默认弃权以及 cluster 单位数和不等簇权重。ruff 通过。

[三 seed CPU 机制指标](metrics/component-cpu-seeds42-44.json)来自冻结源码 `0520159e2af04a547fd293ee403cb61e87bcb5a7`，seeds 42/43/44 的机制检查均通过；[原始批次记录](../../research-audits/dec04-latest/raw-cpu.json)覆盖 7 组件 × 3 seed，总耗时约 1.602 秒。这个耗时是**整批 CPU 诊断时间**，不是单方法延迟、真实模型/Agent 能力、clean-FDR 实测或 GPU 结果；多 seed 不升级 L1 证据等级。

仅 CPU，`REQUIRES_GPU_VALIDATION=False`；拒绝 CUDA/MPS。没有真实 Agent/语义审计、污染识别、学习到的裁判、原文全部区间方法或作者八排行榜结果重跑；没有 Evolve 注册或晋级。

### 同主题比较与边界

[BranchCert](../2611.41181-branchcert/README.md) 在一个固定有限评分表上，用均匀无放回 confidence sequence 和共享 parent 缓存降低付费读取；RankCert 给未知干净总体性能建 floor/ceiling，传播审计与污染不确定性，并分别控制排名和接纳错误。前者的任意停时保证不能替换后者的 A1/A3/A4，后者的 e-BH 跨 Agent 依赖保证也不能替换前者的无放回抽样合同。它们都允许未决，但认证对象和付费单位不同。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。完整矩阵涉及八排行榜、323 系统、跨裁判审计及多种区间/污染/门槛敏感性配置；正文另有 Qwen2.5-Coder-32B-Instruct-AWQ 对 18 Agent 的 720 patch 审计。上游明确原始跨榜 roster/generation 不可得，重跑需提供模型和权重，不能承诺复现相同数值。完整新生成/裁判/人工审计矩阵超出本轮单 A100/A30 或 Mac 的低成本范围，未估造 GPU 小时，未下载模型、数据或启动探跑。

上游也提供 CPU synthetic 与 pinned SWE outcomes 统计复算，不能把它们一概说成必须 GPU；本轮只交独立公式核，未执行那些公开数据复算。未知全矩阵成本和缺失原始资产不靠昂贵试运行消除；完整复现是终态不复现，不进自动重试/实现队列。

### 原文审读范围

审读固定 v1 方法 Eq.2–8、Algorithm 1、下注证明和预设 cluster 扩展、附录 B 假设、Tables 1–3 与成本/数据可得性说明；上游固定 README 和版本提交。并实读 BranchCert 中英文正文作同主题比较，不声称逐篇扫完全部新增池或推进方法水位。
