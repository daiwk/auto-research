# Ark：按 token 路由注意力核

> 本地交付 CPU L1 路由读出。在给定硬路由下验证指数缓存和线性状态的共享归一化。完整预训练和 GPU 吞吐对照成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文 | [Not Every Token Deserves Softmax，固定 v1](https://arxiv.org/abs/2612.06276v1) · [全文](https://arxiv.org/html/2612.06276v1) |
| 公司 / 机构 | 一作 Aviv Bick 署名 Carnegie Mellon University 和 NVIDIA，部分工作在 NVIDIA 实习期间完成。固定 v1 首页还列出 EPFL、MBZUAI 和 Cartesia |
| 原始发表日期 | **2026-12-03 18:52:12 UTC**，arXiv 首发。12 月 4 日为 cs.LG 公告日 |
| 作者开源代码 | 未找到已发布的源码。论文指向 [goombalab/ark](https://github.com/goombalab/ark)，2026-12-07 核验时仓库为空 |
| 本地 adapter / key | `adapter: null`，方法键 `ark-attention`，目录身份 `foundation-models:ark-attention` |
| 本地复现代码 | `src/auto_research/foundation_models/ark_attention.py` · `tests/test_ark_attention.py` |

## 原始论文总结

### 背景与主要改动

Ark 在每层、每个 KV 组写入 token 时作一次硬路由。保留分支缓存单独的键值并用指数核评分，压缩分支把键值写进固定大小的递归状态。未来查询同时读取两者。论文用全量衰减 softmax 作教师，在抽样查询上最小化路由分布的 KL，再用单侧压缩率惩罚避免留下全部 KV。硬路由的语言建模损失与路由器辅助损失分别更新对应参数。

```mermaid
flowchart LR
 A[当前 token 的表示] --> R[每层每 KV 组作硬路由]
 R --> K[指数核 KV 缓存]
 R --> S[线性读出递归状态]
 Q[当前查询] --> K
 Q --> S
 K --> O[合并分子和分母]
 S --> O
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 图 2：按路由拆分的读出](assets/paper-figure-06.png)](https://arxiv.org/pdf/2612.06276v1#page=6)

图片来自[原论文](https://arxiv.org/pdf/2612.06276v1#page=6)固定 v1 第 6 页，保留原图和完整图注。图 2 省略了衰减和共享分母，两者见下方公式。[来源记录](assets/provenance.json)。版权归原作者所有。
<!-- paper-figure:end -->

### 核心公式

给定当前步保留集合 $R_t$，两路采用同一衰减 $f_{j:t}=\prod_{u=j+1}^{t} f_u$。式（5）将线性分支的充分统计量与指数分支的键值贡献合并：

$$
o_t=\frac{S_t^\top\phi(q_t)+\sum_{j\in R_t}w_{tj}v_j}{\phi(q_t)^\top z_t+\sum_{j\in R_t}w_{tj}},
\qquad w_{tj}=\exp(q_t^\top k_j)f_{j:t}.
$$

式（6）在每步先衰减状态，只在路由到线性分支时写入当前条目：

$$
S_t=f_t S_{t-1}+(1-r_t)\phi(k_t)v_t^\top,
\qquad z_t=f_tz_{t-1}+(1-r_t)\phi(k_t).
$$

两路可以各自计算均值，但最后必须按各自未归一化质量混合。单独把两个分支归一到 1 后等权相加会改变式（5）。

### 论文离线与线上效果

表 5 的约 2B 参数、200B 训练 token 对照中，Ark 状态与缓存合计 25.3M 元素，GLA 1:4 为 45.7M，RoPE Transformer 为 234.9M。图 7 在单 H100、64K prompt、batch 8、生成 256 token 的设置下报告，Ark 解码分别达到 FlashAttention-4 全注意力的 3.8 倍和 GLA 1:4 的 1.8 倍。未报告生产线上 A/B。

## 本地复现

`routed_attention` 接收已投影的指数路 Q/K、正值线性特征、V、布尔路由与每步衰减。调用方将 $1/\sqrt{d_k}$ 同时吸收到指数路 Q 和线性路 $\phi(q)$，两路 K 不再缩放。CPU 参考逐特征保存对数质量和条件值均值，避免形成极端大小的线性特征乘积，再按两路质量合并输出。测试覆盖混合、全指数和全线性读出，核对极小及极大线性特征和长间隔衰减。超出 float64 的指数 logits 会直接报错。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.ark_attention import diagnostic; print(diagnostic(42, device="cpu"))'
```

[三种子诊断记录](metrics/component-cpu-seeds42-44.json)使用随机小数组及固定机制对照。路由决策和分支投影由调用方提供。训练路由器、预训练、Triton kernel、模型质量与吞吐均无本地实测。完整对照涉及约 400M–2B 多组预训练、最高 200B token 以及 H100 基准，超出本轮一张 A100/A30 或 Mac 的预算。该组件无 CUDA 验证路径和 Evolve 映射。

### 同主题比较与边界

Integral DeltaNet 积分先前的快速状态，用门控读出保留两种时间尺度。Ark 在写入时选择存储形式，指数路径保留单独键值，线性路径只保留统计量。两者的第二份记忆分别用于延长状态的读取时间尺度和保留可单独评分的条目。
