# SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning

> CPU L1 原型/root 路由与 ARS 矩阵核，`diagnostic_only=true`。输入是外部特征及 LoRA 因子，不包含指令编码器、VLM 或持续训练能力。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 固定 v1](https://arxiv.org/abs/2611.36074v1) / [全文](https://arxiv.org/pdf/2611.36074v1) |
| 公司/作者机构 | Xidian University（西安电子科技大学）；首作者 Huaijie Wang，全部作者机构由首页脚注核实；不是 Meta 论文 |
| 首次公开日期 | 2026-11-26 13:22:29 UTC（v1）；本地审查 2026-11-30 |
| 原作者开源代码 | 是：[HuaijieWang/SEARS](https://github.com/HuaijieWang/SEARS)，本轮可读提交 `61695f12eda4bc6ce4ed737963cb600a37918245`；本地按固定论文公式实现，不声称已执行作者训练代码 |
| 本地 key / Adapter | `sears` / `adapter: null`，未注册可执行复现 adapter |
| 本地复现代码目录 | `src/auto_research/multimodal/`；模块 `src/auto_research/multimodal/sears.py` |
| 原文指纹 | v1 PDF SHA256 `54802ed6119f9cb2b8610257c848cd3925a92359d1e4db1bae5d98319d62cbfd` |

## 原始论文总结

### 背景与主要改动

多模态持续指令微调既要保留视觉知识，也要保留任务与回答格式。一个任务一个 expert 时，相似指令可能路由错 expert。SEARS 为每个任务保留独立指令原型，但相似任务共享 projector–LoRA logical root；复用后只对有效 LoRA 矩阵做 Adaptive Retention Synthesis（ARS），新 projector 直接保留。

```mermaid
flowchart LR
 A["外部指令特征均值再归一化"] --> B["最近历史原型；阈值决定新建或复用root"]
 B --> C["仅选中expert训练：本地未实施"]
 C --> D["旧/新有效LoRA矩阵：幅度与change confidence"]
 D --> E["截断SVD恢复rank"]
 E --> F["任务概率按root求和；混LoRA算子与projector输出"]
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 2：SEARS 路由、ARS 与推理](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36074v1#page=5)

> 原论文 Figure 2，全图与完整图注保留。图片来自[原论文](https://arxiv.org/pdf/2611.36074v1)，版权归原作者所有。[来源记录](assets/provenance.json)。图中训练链路不是本地已实现行为。
<!-- paper-figure:end -->

### 核心公式

Eq.3–5：先对外部特征求均值再单位化，$c_t=\operatorname{Norm}(N^{-1}\sum F_{txt}(u))$。最近历史 identity $j^*$ 的 cosine 若 $s_{t,j^*}\ge\Theta$，复用 $H(j^*)$，否则新建 root；共享 root 的任务仍保留各自原型。Eq.21–24 先算 identity softmax，再按 root 求和，$\pi^{root}=G^T\pi^{task}$；混合有效 LoRA 算子及每个 nonlinear projector 的**输出**，不是平均 projector 参数。

对每模块，$W_o=\varsigma B_oA_o,W_n=\varsigma B_nA_n,D=W_n-W_o,Z=D^2$。Eq.10–16：

$$
I_\zeta=(|W_\zeta|+\epsilon)^2,\quad
\Lambda_{amp}=\frac{I_n}{I_o+I_n+\epsilon},\quad
m_\ell=\operatorname{Med}_{lo}(Z_\ell),\quad
\eta_\ell=m_\ell/\bar z_\ell,
$$

$$
\kappa=\operatorname{Med}_{mid}\{\eta_\ell:m_\ell,\bar z_\ell>0\},\quad
\tau_\ell^2=m_\ell/\kappa,\quad
\rho_\ell=\frac{Z_\ell}{Z_\ell+\max(\tau_\ell^2,\epsilon)+\epsilon},\quad
W_*=W_o+\rho\Lambda_{amp}D.
$$

模块内偶数长度取 lower median；跨模块偶数数量的 median 取两中值平均，各模块等权，不把所有元素混池。若 $U^+$ 为空，保留旧 LoRA 因子和新 projector。若只是某个模块 median 为零而其他模块可校准，它仍按 $\tau^2=0$ 和 epsilon floor 合成。Eq.18 将 $W_*$ 截断到规定 rank；回收因子时包含 execution scale，保持 $\varsigma B_*A_*=\widehat W$。这使结果不依赖等价 LoRA 分解的 gauge。

### 论文离线与线上效果

固定原文 Table I：UCIT 的 MFT/MFN/MAA 为 75.54/74.32/83.01，BWT −1.47；这些是不同持续学习统计口径，不应混作单一准确率。Table XI 的 rank-16 与 dense target 在 UCIT MFN 为 74.32/74.44，体现 rank 截断仍有误差，并非严格等价。未报告真实生产线上 A/B。本地未复测这些分数。

## 本地复现

### 数据协议与代码映射

`prototype`、`allocate`、`root_probabilities` 对应外部 feature 的原型和 root 组织。`effective_lora` 显式处理 scale；`synthesize` 对应模块校准、幅度/置信度、dense target 与 SVD；`synthesize_lora` 在空 $U^+$ 时原样保留输入旧因子；`mix_outputs` 只混给定矩阵或已算 projector 输出，不实现 nonlinear projector。

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal.sears import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

已实现独立 NumPy 公式参考、lower/mid median 差异、跨模块等权对照、空校准集、zero-median 模块、gauge 不变性、SVD 尾奇异值误差、scale 恢复与 root 聚合恒等式检查。[正式三 seed 指标](metrics/component-cpu-seeds42-44.json)与[原始批次记录](../../research-audits/nov30-latest/raw-cpu.json)对应真实执行 commit `3f4482ef714cfd713362e4269367603c731c70b3`。42/43/44 全部机制检查通过，root 算子聚合最大绝对误差均为 0，SVD 截断范数残差约 0.273–0.558；这些是小矩阵结果。**0.18743933364748955 秒是 9 个 CPU 组件各 3 seed 的批次总耗时**，不是 SEARS 单篇耗时，更不是 7B 持续微调速度。

权重幅度是激活统计相近时的代理；ARS 抑制幅度提案的更新范数，但历史回答损失仍取决于 projector、root 概率和光滑性假设，不能由矩阵范数推断不遗忘。本地没有 CLIP、视觉编码器、LoRA 训练、原始指令、VLM 回答或 benchmark；seed 只产生小矩阵。不宣称推理加速、参数节省的实测或持续学习能力。CPU-only、`REQUIRES_GPU_VALIDATION=False`，拒绝 CUDA/MPS，无 Evolve 晋级。

### 同主题比较与边界

[LLaVA](../../reproductions/2304.08485-llava/README.md) 研究视觉 projector 接入语言生成并进行指令监督；SEARS 在既有多模态模型上组织持续适配状态、访问专家并保留历史更新。形状对齐、expert 路由与不遗忘不是同一保证。原型可算不等于指令编码器已训练；ARS 矩阵可算不等于 VLM 学会新任务。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`，`full_experiment_review_done=true`，不自动重试。§IV-A 使用 LLaVA-v1.5-7B，另在 UCIT 比较 InternVL-Chat-7B；UCIT/TriGap/CVIT/CoIN 含 6/10/6/8 个连续任务，附多基线和消融。LLaVA 每任务一 epoch、rank16、单 A800 上 batch32×accum2，训练选中 LoRA 和 projector；完整数据准备、顺序训练和生成评测明显超出本轮单 A100/A30 或 Mac 低成本组件预算。此为论文配置评估，不是本地完整耗时测量；未下载 checkpoint 或 benchmark，也不启动试跑来证明昂贵。
