# Universal scaling law

> CPU L1 曲线数学核，`diagnostic_only=true`。合成轨迹上的数值检查不是大模型预测能力、训练效率或论文完整复现。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 固定 v1](https://arxiv.org/abs/2611.35517v1) / [全文](https://arxiv.org/pdf/2611.35517v1) |
| 公司/作者机构 | FAIR, Meta Superintelligence Labs；首作者 Zhiqi Bu，首页全部作者共享该机构 |
| 首次公开日期 | 2026-11-26 04:15:45 UTC（v1）；本地审查 2026-11-30 |
| 原作者开源代码 | 未找到可核实的作者方法源码；固定论文链接的 AllenAI DataDecide 是外部数据来源，不是本方法代码。未核到不等于确定未发布。 |
| 本地 key / Adapter | `universal-scaling` / `adapter: null`，未注册可执行复现 adapter |
| 本地复现代码目录 | `src/auto_research/foundation_models/`；模块 `src/auto_research/foundation_models/universal_scaling.py` |
| 原文指纹 | 固定 v1 PDF SHA256 `6a4dbf0e46a4a7511b9cd254a8e826ded68f83f7bb82dd13fba991ac7eee278c` |

## 原始论文总结

### 背景与主要改动

传统 scaling law 通常预测训练终点，scaling collapse 描述归一化后的轨迹形状。本篇将两者组合，加入 burn-in 时间偏移与观测值偏移，用多尺度小运行的全部 checkpoint 拟合并预测更大尺度的完整轨迹。损失、参数范数和经过适当变换的评测量可以有不同的共同轨迹，不是共用一条万能曲线。

```mermaid
flowchart LR
 A["小尺度训练曲线"] --> B["训练集拟合时间与数值偏移"]
 B --> C["共同归一化轨迹与终点幂律"]
 C --> D["验证集冻结候选"]
 D --> E["隔离尺度轨迹预测；最后评分"]
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 2：不同学习率 schedule 对应不同轨迹](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35517v1#page=5)

> 原论文 Figure 2，保留四个子图、坐标与完整图注。图片来自[原论文](https://arxiv.org/pdf/2611.35517v1)，版权归原作者所有；图示曲线不是本地测量。[来源记录](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

对同一固定 TPP scale family，令 $C_i=6BN_iT_i$，

$$
t_i(x)=T_0+x(T_i-T_0),\quad
F_i(x)=\frac{L_i(t_i(x))-L_0}{L_i(T_i)-L_0},\quad
\bar\Phi(x)=\frac1{|I|}\sum_iF_i(x).
$$

Eq.2.4 在拟合集上最小化 $|I|^{-1}\sum_i\int(F_i-\bar\Phi)^2dx$；它与两两差异目标只差 $|I|^2$ 倍。Eq.3.1 为

$$
\widehat L_i(t_i(x))=(1-\bar\Phi(x))L_0+
\bar\Phi(x)(L_*+\alpha C_i^\beta).
$$

Appendix C.2 先投影 $q_i=\int\bar\Phi[L_i-(1-\bar\Phi)L_0]dx/\int\bar\Phi^2dx$，再对固定 $\beta$ 用普通最小二乘解 $L_*,\alpha$，只剩一维 $\beta$ 搜索。本地为稳定性改用 $C/C_{ref}$；幅度对应这个坐标，不能直接与原始 FLOPs 坐标的 $\alpha$ 比较。学习率和 weight decay 同按 $T^{-1/2}$ 缩放保持 $\eta\lambda T$。

### 论文离线与线上效果

固定原文 Figure 4 用 1.18B–4.16B 模型拟合、预测 7B，报告沿轨迹验证 loss 相对偏差小于 0.5%；脚注平均偏差 0.16%。这是论文结果，不是本地复测。原文还考察 Transfusion 多模态训练、评测量和范数；未报告真实生产线上 A/B。

## 本地复现

### 数据协议与代码映射

`CurveRun` 接受外部 compute、递增 step 与观测值。`normalize_curves`、`fit_curves` 对应偏移与 Appendix C；`select_forecast` 只收验证曲线；冻结后的 `Forecast.predict` 只收 compute、horizon、steps，不接受目标 loss 或目标终点。插值限于观测区间，拒绝非法网格、重复尺度、非有限值和不可识别拟合。

教学核用三个小尺度拟合、一个验证尺度选择是否保留偏移、一个隔离尺度最后评分。合成器知道系数，但拟合器只收到小尺度曲线；测试值没有进入拟合与选择。seed 只改变拟合运行顺序，不产生真实训练样本。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.universal_scaling import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

已实现独立加权回归参考、两两目标恒等式、零偏移负控、验证选参、隔离尺度算术、输入不变性和 CPU-only 拒绝。[正式三 seed 指标](metrics/component-cpu-seeds42-44.json)与[原始批次记录](../../research-audits/nov30-latest/raw-cpu.json)对应真实执行 commit `3f4482ef714cfd713362e4269367603c731c70b3`。42/43/44 的全部机制检查通过；合成隔离尺度 MSE 均为约 $3.56\times10^{-10}$，三次相同来自顺序置换诊断，不是三次独立模型训练。批次 **9 个 CPU 组件各 3 seed 合计 0.18743933364748955 秒**，不是本篇耗时，也不包含模型训练。

曲线来自指定公式，因此误差小只证明实现算术。共同 scale family、偏移搜索边界、固定 TPP/optimizer/schedule 是额外假设。Appendix B.3 明确共享 $R\approx R_N$ 不是凸性自动推出的结论；坏的 scale family 不必坍缩。Eq.2.5 的 schedule 闭式参数化、真实 LLM/MMLM 训练与公开轨迹复拟合均未实现。没有 GPU 路径，`REQUIRES_GPU_VALIDATION=False`，拒绝 CUDA/MPS；无 Evolve 晋级。

### 同主题比较与边界

[Data Mixing Laws](../../reproductions/2403.16952-data-mixing-laws/README.md) 拟合域配比与规模到各域终点 loss，再搜索 mixture；本篇在给定 scale family 内拟合训练进度到轨迹形状。前者改变数据配比，后者预测进程；不同坐标和系数不能互换，也不能把拟合成功当作新训练已执行。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`，`full_experiment_review_done=true`，不自动重试。§1.4/§6/Appendix D/F 涉及最高 7B MoE、14B 总参数 MMLM、万亿级 tokens；LLM 为 FineWeb-Edu、FSDP-2、约 1M tokens/step，MMLM 为 DCLM+Shutterstock、2M tokens/step、TPPactive=100。Appendix A 推荐约 ≥2B@TPP20 或 ≥1B@TPP100，单 A100/A30 或 Mac 不适合复刻多规模多设置矩阵。此判断来自配置而非本地耗时测量；未下载模型或数据。低成本 CPU 数学核与高成本完整实验分开结案。
