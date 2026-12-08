# Shopee 可控自回归重排：深层候选只查询已选上下文

[English](README-en.md)

> CPU L1 机制组件。覆盖 Off-Diagonal Transformer（ODT）公式 8 的多头注意力、空上下文和选中后缓存追加。完整工业训练、服务压测和生产 A/B 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv:2612.04447v1](https://arxiv.org/abs/2612.04447v1) · [固定全文](https://arxiv.org/html/2612.04447v1) |
| 公司/作者机构 | 一作 Lele Chang，七位作者在 v1 均署 Shopee Pte. Ltd. |
| 首次公开日期 | arXiv v1 记录 **2026-12-02 13:11:32 UTC**，cs.IR 于 **2026-12-04** 公告。作者提及旧暂挂稿，未核到更早公开日期。首页会议和 DOI 为模板占位 |
| 原作者开源代码 | 未找到作者专属公开代码。固定 v1 未链接作者仓库，按标题和作者搜索也未确认释码 |
| 本地 Adapter / 稳定键 | 无完整 Adapter，CPU L1 稳定键 `shopee-odt` |
| 本地复现代码目录 | [reproductions/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/reproductions) 中的 `shopee_odt_components.py` |

## 原始论文总结

### 背景与主要改动

Shopee 的商品详情页（PDP）从约 300 个混合候选中选出 16 个。每一轮根据当前列表前缀重新预测 CTR/CVR，融合业务参数，执行可行性掩码与选择规则。框架把多个过程编入 TensorFlow 静态图，保留每个候选的显式预测和业务分数。第一层的候选内容投影可跨轮缓存，深层候选状态随已选前缀变化，ODT 让这些候选只产生查询。已选项的深层 K/V 仅在选中后算一次，再加入下一轮共享缓存。[§3.1–3.5](https://arxiv.org/html/2612.04447v1#S3)

~~~mermaid
flowchart LR
  C[当前候选状态] --> Q[深层候选查询]
  P[稳定前缀及已选项 KV] --> A[候选查询只访问共享上下文]
  Q --> A
  A --> B[残差与逐项预测]
  B --> M[业务分数及可行性掩码]
  M --> S[选择本轮物品]
  S --> U[为选中项计算 KV]
  U --> P
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![Shopee ODT 原论文 Figure 6](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.04447v1#page=8)

图片来自[原论文](https://arxiv.org/pdf/2612.04447v1#page=8)，版权归原作者所有。图 6 展示深层多轮计算路径，含完整图注。[裁切与指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

同一轮剩余候选共享上下文 $P_t$，该上下文包含稳定前缀 $G$ 与此前已选项。对第 $h$ 个注意力头，令 $m_t$ 为上下文长度、$d_h$ 为头宽。公式 8 在上下文轴归一化。

$$
\alpha_{ij}^{(h)} =
\frac{\exp(q_i^{(h)\top} k_j^{(h)}/\sqrt{d_h})}
{\sum_{k=1}^{m_t}\exp(q_i^{(h)\top} k_k^{(h)}/\sqrt{d_h})},
\qquad a_i^{(h)}=\sum_{j=1}^{m_t}\alpha_{ij}^{(h)}v_j^{(h)}.
$$

空上下文返回零。候选本身保留在残差和逐项 FFN、预测路径。直接从 vanilla 输出减掉候选的 self 项会保留旧分母，因此无法得到 ODT。图 6 的深层每轮比较只计变化的两块。K/V 投影从 $O(N_tD^2)$ 降到 $O(D^2)$，注意力从 $O(N_t(N_t+m_t)D)$ 降到 $O(N_tm_tD)$。Q 与输出投影、FFN 仍存在。[§3.5、公式 8–9、图 6](https://arxiv.org/html/2612.04447v1#S3.SS5)

### 论文离线与线上效果

表 2 对一层生产自回归 Transformer 报告完整三层方案的 CTR/CVR GAUC 分别增加 0.53/0.79 个百分点。表 4 是六个 PDP 地区各一周真实生产 A/B，实验组获 3% 流量，对比两个合并基线组。论文称各地区订单的用户聚类 95% 置信区间均高于零，未披露数值区间、p 值、样本量或随机化单元。表中各地区数据对应整套方案，实验后在 PDP 全量部署。

| 地区 | 订单 | GMV | 收入 |
| --- | ---: | ---: | ---: |
| PH | +4.00% | +4.14% | +0.95% |
| TH | +2.68% | +2.89% | +1.72% |
| ID | +2.58% | +5.80% | +2.76% |
| TW | +3.87% | +2.38% | +2.04% |
| SG | +4.66% | +3.54% | +1.47% |
| MY | +2.73% | +2.51% | +1.22% |

菲律宾另做模型切换试验，表 5 报告 ODT 相对基线的 order/UU +0.87%、GMV +2.98%、收入 +3.48%，未单列试验分流与周期。Daily Discover 印尼结果属于另一场景。L40S 上的均值 6.76 ms 和晚峰低于 7.5 ms 是作者生产报告。[§4.1、§4.4，表 2、4、5](https://arxiv.org/html/2612.04447v1#S4.SS4)

## 本地复现

### 数据协议与代码映射

`odt_context_attention` 从调用方接收已投影的头优先数组，查询为 `(head, candidate, width)`，上下文 K/V 为 `(head, slot, width)`。函数执行公式 8 的稳定 softmax，返回各头的注意力输出。空上下文直接返回零。`append_selected_context` 接收上游已选中项的单槽 K/V，返回扩展的缓存并保留原输入。选中规则、K/V 投影、残差和输出层、可选 sink、业务融合、全图服务由论文完整系统处理。

### 结果、负控与边界

三个 CPU 种子的合成对照覆盖双头缩放、候选查询隔离、首轮空上下文，以及选中项只追加一槽。独立逐查询参照核对公式 8。输入由随机小数组构成，本地未测 CTR、CVR、订单、GMV 或生产时延。[CPU 42/43/44 指标](metrics/component-cpu-seeds42-44.json)。

### 同主题比较与边界

[SORT-Gen](../../reproductions/2505.07197-sort-gen/README.md) 用因果 Transformer 的有序回归推算前缀边际价值，再用多目标队列和掩码缩小候选搜索。Shopee ODT 改的是深层注意力的 K/V 来源，可对全体剩余候选查询同一上下文。候选集合大小、业务可行性与注意力支持集合应分别检查。

### 完整实验与成本决定

正文生产模型从 300 选 16，三层宽度 128，并依赖私有生产特征、CTR/CVR 训练数据、静态图、L40S 压测和六市场流量。公开材料未给出完整训练 GPU 小时、数据字节和服务镜像。本地 Mac 或一张 A100/A30 无法接入这套生产资源，**成本过高，不复现（审查 DONE）**。本地只运行单层 CPU 数学核，无模型或实验数据下载、付费 API、GPU 或 Evolve 集成。
