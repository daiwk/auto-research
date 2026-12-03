# Moira：按场景表达、按流量价值分配扩容

[English](README-en.md)

> `component_only`，CPU `l1_mechanism`。本地仅实现 Eq.2–6 的门控、逐 token 投影、固定稀疏采样和场景前缀，以及 R/Q 与 QPS 容量算术；不是完整 MoMixer 或 Moira 排序模型。完整工业实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](https://arxiv.org/abs/2612.00834v1)；[固定 v1 全文](https://arxiv.org/html/2612.00834v1) |
| 公司/作者机构 | 腾讯；Cuiwen Che 等全部作者均署名 Tencent Inc.，不是 Google/Meta 论文 |
| 原始首次公开日期 | **2026-12-01 03:20:42 UTC**，arXiv v1；本轮收录日不是首发日 |
| 原作者开源代码 | 固定 v1 正文未附作者代码链接，本轮来源未找到/未确认公开专属仓库；不等同证明从未发布 |
| 本地 Adapter / 方法键 | `adapter: null`；`moira`；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/reproductions/moira_components.py` |

## 原始论文总结

### 背景与主要改动

腾讯 PCAD 的上万个广告位跨平台、场景与媒体，流量价值不均：覆盖约 20% 请求的高价值广告位贡献超过 80% 收入。统一扩容会把推理成本摊到所有请求，而稀疏场景信号又可能被高频特征淹没。Moira 联合解决两件事：MoMixer 为场景信息保留显式路径；价值分层把 full 分支的新增算力集中给高价值请求。

full/lite 在同一计算图联合训练、共享底层 embedding，且**两个分支都使用完整训练样本并回传共享 embedding 梯度**。只按价值层分别训练会引入选择偏差及广告位换层时的分布变化。上线时导出两个独立推理图、分开部署并共享 embedding 服务；不是在一个大图中逐请求动态激活专家。

```mermaid
flowchart LR
 H[过去30天广告位收入与请求] --> V[按R/Q排序与请求量分层]
 V --> F[高价值请求 full]
 V --> L[低价值请求 lite]
 E[全样本与共享embedding] --> S[场景门控与逐token投影]
 S --> M[固定稀疏重组与场景前缀]
 M --> B[原文PFFN与残差块]
 B --> F
 B --> L
```

图中的双分支训练、PFFN、残差和服务部署属于原文完整系统，不是本地已实现能力。

<!-- paper-figure:start -->
### 原论文关键图

[![Moira 原始 Fig.3：MoMixer 架构](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.00834v1#page=4)

原论文第 4 页 Fig.3 和完整图注直接渲染，版权归作者所有，未重绘科学内容；已目视检查边界、箭头、专用 e_g/e_p 输入与全部模块，原裁剪完整，无需重裁。[来源、裁剪坐标与 SHA256](assets/provenance.json)。图内 PFFN 和任务塔不代表本地实现。
<!-- paper-figure:end -->

### 核心公式

场景特征来自与普通输入相同的特征集合，但使用专用 embedding 表。对 e_g，Eq.2–4 为：

$$
\delta=2\,\mathrm{Sigmoid}(\mathrm{ReLU}(e_gW_1)W_2),\quad
e'=\delta\odot e,\quad x_t=\mathrm{Proj}_t(e'_t).
$$

e′ 等分为 T 段，每段有独立投影；本地接收显式投影矩阵，不实现可训练 embedding 系统。门控范围为 (0,2)，零 logits 时恰为 1；不能把 γ=2 理解为对任意输入都保证平均权重等于 1。

Eq.5 将所有当前 token 展平为 x，每个输出 token 从中取 D_m 个元素。**每个 token 的索引在初始化时独立生成一次、行内无放回，前向时固定复用；不同 token 可以重复取到同一元素**。这不是每次前向重采样，也不是稀疏 MoE 的专家路由。

Eq.6 从另一张专用场景表的 e_p 取 D_p 个元素作为前缀：

$$
x'_t=\mathrm{Concat}(\mathrm{Sample}_t(e_p,D_p),\mathrm{Sample}_t(x,D_m)),\qquad D_p+D_m=D.
$$

e_p 与 e_g 取自同一组场景特征，但**不是同一张 embedding 表**。等宽约束保持原文 PFFN 输入宽度与参数量不变。完整块还包含 LN(X+X′)、PFFN、第二次残差/归一化、均值池化和任务塔，本地没有实现这些部分。

价值层以过去 n=30 天的广告位 v_s=R_s/Q_s 排序，每日更新；阈值覆盖的是前 20% **请求量**，不是前 20% 广告位数。本地 `request_value` 仅检查并计算给定历史聚合数的比值，不校验时间窗、自动排序选层或执行服务路由。

Eq.8 按相对 QPS 容量估算资源需求，在硬件、余量、候选量和 SLA 可比时：

$$
\frac{N_{new}}{N_{base}}=\frac{0.2}{1-0.5418}+\frac{0.8}{1+0.175}\approx1.117.
$$

因此 +11.7% 来自**容量倒数的请求量加权**，不是 100M/35M 参数量加权。若所有请求都用 full，资源约为 1/0.4582≈2.182。原文推理还从 baseline 的 FP32 改为 FP16，不能把 QPS 差全部归因于网络结构或路由。

### 论文离线与线上效果

离线使用腾讯私有 2025-05 至 2026-09 日志，每天数亿样本、逾千特征，按时间划分训练/验证/测试。作者在相近规模下报告 MoMixer-58M 比 RankMixer-55M 的相对 AUC 高 0.03%–0.05%；两者并非本地对照。本地公式核未训练模型，也未测 AUC、GMV 或 erank。

生产对照是原有 PNN & MLP 6M dense baseline。§V-G 报告 **12 天生产流量 A/B**：

| 口径 | 请求路由 | GMV 相对增益 |
| --- | --- | ---: |
| 高价值流量 | full 100M | +2.64% |
| 低价值流量 | lite 35M | +0.64% |
| overall | 还包括不参与价值分层的 GD 合约广告 | +1.96% |

Moira 组中 full/lite 的请求占比为 20%/80%，**这不是 A/B 两组的分流比例**。overall GMV 包含不分层的 GD，不可简单按 20%/80% 请求占比加权两个 tier 的 GMV 增益；GMV 权重也不是请求权重。表 III 的 full/lite 相对 QPS 为 −54.18%/+17.50%，资源总增幅约 +11.7%，P99 在生产 SLA 内，但具体门槛未公开。论文称已全量部署；未报告 p 值、置信区间、A/B 样本数或随机化单位，不补造显著性。

## 本地复现

### 数据协议与代码映射

`scenario_tokens` 计算 Eq.2–4 的 gate 与逐 token 无 bias 矩阵投影；`fixed_indices` 生成一次性无放回索引；`sparse_prefix_mixing` 执行 Eq.5–6 的指定索引和前缀拼接；`request_value` 计算给定过去聚合数的 R/Q；`serving_resource_ratio` 只复算相对 QPS 容量公式。

所有 embedding、投影矩阵和固定索引均由调用方提供。专用 e_g/e_p 表的独立性、统计时间是否确在过去、每日标签更新、阈值选择及实验数据切分由外部负责，算术函数不能证明这些生产合同成立。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.moira_components import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

`diagnostic` 检查零 gate logits、逐 token 投影、索引前向复用、D_p+D_m 宽度和论文 QPS 数值复算；这些是小张量 L1 机制检查，不是模型排序性能。

[三 seed CPU 机制指标](metrics/component-cpu-seeds42-44.json)来自冻结源码 `0520159e2af04a547fd293ee403cb61e87bcb5a7`，seeds 42/43/44 的机制检查均通过；[原始批次记录](../../research-audits/dec04-latest/raw-cpu.json)覆盖 7 组件 × 3 seed，总耗时约 1.602 秒。这个耗时是**整批 CPU 诊断时间**，不是单方法延迟、训练吞吐、线上 QPS/GMV 或 GPU 结果；多 seed 不升级 L1 证据等级。

仅 CPU，`REQUIRES_GPU_VALIDATION=False`；不训练 PFFN/任务塔，不实现双分支模型、优化器、embedding 共享更新、生产分层服务或完整 MoMixer。没有 CUDA 路径、A100/A30 实测、线上部署或 Evolve 集成。

### 同主题比较与边界

[RankMixer](../../reproductions/2507.15551-rankmixer/README.md) 用无参数 head/token 重排及独立 PFFN 高效交互，稀疏版本另有 ReLU 专家路由和 dense-training/sparse-inference。MoMixer 的稀疏性则是初始化后固定的元素采样，并以场景 gate 与每层 prefix 防止场景信号被淹没；Moira 另加历史价值分层服务。固定稀疏采样、稀疏专家激活与价值路由不是同一机制。既有 RankMixer 的本地训练分数不能和 Moira 的算术核比较，也不能证明 Moira 的 AUC/GMV 增益。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。原文是 TensorFlow 分布式 GPU 工业训练，full 100M dense、lite 35M，full T=48/D=384、两块，私有日数亿日志和上千特征；完整训练、三任务、多骨干/规模消融、共享 embedding 双分支及 12 天生产 A/B 不属于单 A100/A30 或 Mac 的低成本范围，且私有日志/生产服务不可得。论文未给总 GPU 小时、卡数或全量数据字节，不编造预算，也不因 100M 参数就断言单卡必然装不下。

保留完整来源和审查结论，仅交既定 CPU 组件，不下载大资源、不启动探跑或自动重试。终态“完整复现未做”与“L1 算子已实现”分开记录。

### 原文审读范围

已读固定 v1 首页机构/首次日期、§IV-A/B、Eq.2–6/8、§V-A 至 V-G、Tables I–IV 及结论；Fig.3 原图与图注已目视核验。已实读同主题 RankMixer 中英 README 并保留各自证据等级；不把本组 ownership 名称当成 Meta 作者归属。
