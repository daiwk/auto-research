# RADA：流量控制要同时看到当期残差、历史欠账与剩余时间

[English](README-en.md)

> component_only / l1_mechanism，CPU 约束与对偶更新数学核；不是完整流量分配系统。生产 replay / A/B 完整实验**成本过高，不复现（审查 DONE）**；不进入 Evolve 或自动重试队列。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2612.01571v1](https://arxiv.org/abs/2612.01571v1)；[固定 v1 正文](https://arxiv.org/html/2612.01571v1) |
| 公司 / 作者机构 | 一作 Kaiyuan Liu：Taobao & Tmall Group of Alibaba；共同作者另有 Tsinghua University、National University of Defense Technology |
| 首次公开日期 | **2026-12-01 11:24:52 UTC**，arXiv v1；不是本批审查日 |
| 原作者开源代码 | 本轮固定正文/附录未找到此方法的作者代码仓库；不把未找到说成确定从未发布 |
| 本地 adapter / key | adapter: null；`rada`；独立入口 auto_research.reproductions.rada_components.diagnostic |
| 本地复现代码目录 | src/auto_research/reproductions/rada_components.py |

## 原始论文总结

### 背景与主要改动

逐请求提高目标供给分数不保证整周期达标；只响应最新 batch 残差，也可能忽略前面欠下的履约量。RADA 在请求时用已冻结的影子价格调分，在 batch 完成后更新各约束的 AMSGrad 风格对偶状态，并仅给主履约残差增加历史 raw debt / time-to-go 修正。它不预测未来流量，也不是每个请求调用 LP solver。

~~~mermaid
flowchart LR
 I[外部pCTCVR与机会成本] --> S[冻结当batch对偶价格调分]
 S --> B[完成batch后汇总原始残差]
 D[此前raw履约欠账及剩余batch数] --> C[只修正主残差]
 B --> C
 C --> A[逐坐标AMSGrad与投影]
 A --> N[下一batch生效]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![RADA 原论文 Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/html/2612.01571v1)的固定 v1 HTML [原位图](https://arxiv.org/html/2612.01571v1/test.png)，未重绘或改变科学内容，版权归原作者所有。完整原图注见 [caption.txt](assets/caption.txt)，[来源指纹](assets/provenance.json)。示意排列不是本地测量；上方 oracle 仅为参考。
<!-- paper-figure:end -->

### 核心公式

固定 per-batch 参考 A 与相邻折扣桶斜率 χ 给出 Eq.7–9：

$$
\beta_d=\chi_d A_d/A_{d+1},\quad C_d=(1-\chi_d)A_d,\quad
h_{ij}^{(d)}=r_{ij}(\mathbf1\{z_{ij}=d\}-\beta_d\mathbf1\{z_{ij}=d+1\}).
$$

任一相邻桶参考为零就略去该 pair，不硬造分母。Eq.14 的影子调分为

$$
s_{ij,t}=\lambda_t r_{ij}-c_{ij}-\sum_d\nu_{d,t}h_{ij}^{(d)}.
$$

Eq.19–20 只校正主履约坐标：

$$
R_{t-1}=\sum_{\tau<t}g_\tau^\lambda,\quad
\rho_t=w_t\,\operatorname{clip}\!\left(\frac{R_{t-1}}{\max(1,H-t)},-\gamma q_t,\gamma q_t\right),\quad
\widetilde g_t^\lambda=g_t^\lambda+\rho_t.
$$

欠账累计 raw 残差，不累计校正后的残差；计算本次 ρ 时不含当前 batch。每坐标维护一阶矩、二阶矩与历史二阶矩最大值，再作原文 bias correction 与有界投影，主/辅坐标可使用不同学习率。更新发生在 batch t 之后，只部署到 t+1。

### 论文离线与线上效果

§4.5 为真实生产证据：14 天流量级随机 A/B，合格搜索流量 50/50，control 为 incumbent Dual-Based PID，treatment 为 RADA；同 serving/update pipeline。目标供给 paid-order share **相对 +12.7%**，overall search GMV **相对 +0.13%**。share 的分母是合格实验流量产生的全部 paid orders，不是目标订单总量。原文仅称 GMV 在平台内部检验协议下显著，未披露 p 值/CI；不能补造显著性。净效应不分别识别需求扩张、替代或蚕食。后续九个月部署只支持持续可用性，不是九个月随机实验。

### 理论适用范围

§3.4 / Appendix B 的定理针对 canonical stationary stochastic packing：有界 iid 到达、非负 packing 系数、predictable decisions、共享衰减步长。修正量还以 W_T=Σ|ρ_t| 进入界，保持 O(√T) 需要相应累计修正条件。生产路径有 signed auxiliary coefficients、非 iid 流量与逐坐标固定超参；**不能把 canonical 定理扩写成非平稳生产流量的普遍保证**。

## 本地复现

### 数据协议与代码映射

discount_guardrails、shadow_scores、update_duals 只实现 Eq.7–20 的数学组件：外部给定 pCTCVR/机会成本/参考桶/超参及 batch 原始残差。保留逐坐标 AMSGrad、post-batch 更新与 raw debt。没有 response model、预测器、真实候选服务、Top-K tie-breaking、traffic replay、LP solver 或完整算法 benchmark。数学输入夹具不提供真实市场响应或生产因果效果。

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rada_components import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### 结果、负控与边界

组件已由 root 实现并经独立审查。[正式三 seed CPU 指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码 0520159e2af04a547fd293ee403cb61e87bcb5a7，检查通过。检查对象是零参考 pair、score 等式、更新时序、主坐标修正与 raw debt，而不是订单或 GMV 提升；没有完整训练、新 Agent 评测、CUDA/生产能力或 Evolve 集成。

### 同主题比较与边界

实读同卡 [Dual-Rerank](../../reproductions/2604.07420-dual-rerank/README.md)。Dual-Rerank 用 AR 教师向 NAR 排序学生蒸馏顺序依赖与效用；RADA 在已有候选预测上分配周期约束的对偶价格和履约欠账。前者的排序表示学习不提供后者的周期履约控制，后者也不学习替代 AR/NAR 的序列评分器；两者的生产指标和本地证据不能混成同一个对照。

### 完整实验与成本决定

作者 D1–D4 私有流量 replay、D2 连续 600K requests 消融、生产预测器与真实 14 天 A/B 依赖不可得日志、响应与 serving/fallback 系统。单 A100/A30 或 Mac 无法承接该私有完整矩阵；CPU 数学核很快，不表示完整生产实验可复现。**成本过高，不复现（审查 DONE）**，不下载大数据/权重、不探跑、不付费、不自动重试。不是无限期 implementation TODO。

### 来源核对

固定 abs、HTML 原文完整；HTML SHA256 为 f605cacb82deb81c4c2aa2fac66c3c58275274e0cd4488d8da8263b3f05d5a0b。已读 §3 Eq.7–20、§3.4 理论限制、§4.5 及成本配置。PDF 单次 25 秒超时，未声称完整取得或重试。
