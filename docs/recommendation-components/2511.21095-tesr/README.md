# TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design

> **仅文献审查，未复现**。真实生产 A/B 已核；完整实验因私有资产不可得终态不复现，计算成本未知，不硬标“训练成本过高”。没有本地 scorer、指标或 GPU 实现。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [固定 v3](https://arxiv.org/abs/2511.21095v3) / [全文](https://arxiv.org/pdf/2511.21095v3) / [原始 v1](https://arxiv.org/abs/2511.21095v1) |
| 公司/作者机构 | Meta Platforms, Inc.；Juhee Hong、Meng Liu、Shengzhi Wang 为前三位同等贡献作者；固定 v3 全部作者均署 Meta |
| 首次公开日期 | **2025-11-26 06:29:18 UTC（v1）**，原题 *Generative Early Stage Ranking*；v3 修订为 2026-11-25 18:37:35 UTC，不是 2026 年首发 |
| 原作者开源代码 | 固定 v3、官方摘要和有界标题检索未找到可核实的 TESR 作者方法仓库；正文明确不发布用户数据、模型权重和生产日志；通用 Triton/Inductor/SilverTorch 引用不等于 TESR 方法源码 |
| 本地 key / Adapter | `tesr` / `adapter: null` |
| 本地复现代码目录 | 无：review-only，不创建 reproduction-code directory 或用 cheap scorer 替代生产链路 |
| 原文指纹 | v3 PDF SHA256 `c3e9cd850a561b0f46749e17681505db57e8cbcf1de298d47382b95ab5fe4a92` |

## 原始论文总结

### 背景与主要改动

Early-stage ranking 要对数百到数千候选评分，常用双塔将 user/request 与 item 计算分离，但削弱候选–历史细粒度交互。固定 v3 保留生产双塔，新增两条互补路径：按 engagement action 的 author-ID Exact ID Matching（EIM），以及候选 query 到请求共享历史的 HSTU-derived cross-attention。

系统只编码一次候选无关历史，cache item 特征，延迟 broadcast；对 EIM 与 candidate-dependent interaction 使用 fused kernels，剩余 dense 图经 Inductor AOT 编译。训练 BF16，服务 FP16 dense 与 INT8 embedding，不能把旧版的不同精度/模块叙述混入 v3。

```mermaid
flowchart LR
 A["request/history：每请求一次编码"] --> B["共享history K/V"]
 C["cached candidate features"] --> D["candidate Q"]
 C --> E["author-ID分action精确匹配"]
 B --> F["HSTU-derived cross-attention"]
 D --> F
 E --> G["保留双塔与评分栈"]
 F --> G
 G --> H["fused interaction + AOT服务"]
```

### 原论文关键图

[![固定v3 Figure 2：请求共享与候选相关执行分工](assets/paper-figure-01.png)](https://arxiv.org/pdf/2511.21095v3#page=3)

> 原论文 Figure 2，全图图例与完整图注保留。图片来自[原论文](https://arxiv.org/pdf/2511.21095v3)，版权归原作者所有。[来源记录](assets/provenance.json)。原 PDF 保留会议模板占位，不据此宣称已在某会议发表。

### 核心公式

对 action $p$，$c_p=\min(M,\sum_{h\in H_p}\mathbf1[author(c)=author(h)])$，索引共享表 $E[c_p+o_pS]$，其中 $S=M+1$ 使 action 区间不相交，再学习压缩 action embeddings。服务融合 raw-ID 比较和 capped count，不显式物化全部匹配 mask。

令编码历史 $H\in\mathbb R^{L\times d}$、候选 $C\in\mathbb R^{N\times d}$，则 $Q=CW_Q,K=HW_K,V=HW_V$。每层只更新候选，历史保持固定，候选不彼此 attention。HSTU-derived attention 使用逐分数激活与 per-sequence scaling，**不是默认 softmax attention**；正文未给完整激活/归一化参数，不补造公式。

$$
C_{TESR}=C_{2T}(N)+C_{hist}(L)+C_{EIM}(N,\{L_p\})+C_{attn}(N,L).
$$

EIM 为 $O(N\sum_pL_p)$，attention 算术仍为 $O(NLd)$。Triton tile 激活后直接累加到 $V$，避免 $O(NL)$ interaction map 落到 global memory；这是流量/调度优化，不是次线性 attention。

### 论文离线与线上效果

§3.1 使用私有短视频生产数据。Basic：4 heads、256 dimensions、1,024 events；Advanced：512 dimensions、2,048 events。Table 1 相对 normalized entropy（越低越好）：Basic E-task/C-task −0.75%/−0.40%，Advanced −1.10%/−0.60%；去掉任一路径都会退化。

§3.3/Table 4 明确两组真实生产 controlled A/B。下表是**相对 lift 百分比，点估计 ± 90% 置信区间半宽**，不是百分点或 95% 区间；原文未给流量比例、持续天数、总样本数。

| 实验与同期对照 | E-task | C-task | Topline |
| --- | ---: | ---: | ---: |
| Basic vs Production Two Tower | +0.734 ± 0.109% | +0.288 ± 0.035% | +0.108 ± 0.019% |
| Advanced launch package vs Basic | +0.941 ± 0.154% | +0.562 ± 0.038% | +0.174 ± 0.022% |

全部报告的 90% 区间排除零。但第二组还包含其他生产改动，只能归因 launch package，不能当作 Advanced architecture 的隔离因果增益，也不把两组 lift 直接相加。

Table 2 的 training QPS：Basic/Advanced −17%/−25%，model-only inference QPS −36%/−43%，total-model FLOPs −12%/−15%。Table 3 是另一协议：相近 production-derived replay、平均约 800 候选、p99 ≤80ms、failure ≤0.1%，Basic 服务 request QPS +3.1%、每卡 candidate throughput +1.8%。服务整体变快不等于模型核变快；两表 QPS 不能直接比较，更不能推断净能耗下降。

## 本地审查与复现边界

### 审查范围与代码映射

固定 v3 全部 6 页、§2 co-design、§3 三类评测、Table 1–4 与隐私/计算限制已读；官方 v1/v3 历史独立核对。未实现生产 embedding/service cache、EIM kernel、HSTU 训练、Inductor 图、生产 replay 或 A/B；没有本地指标和 Evolve 算子。原文 A/B 不作为本地复现成绩。

### 同主题比较与边界

[SIM](../../reproductions/2006.05639-sim/README.md) 用候选检索终身历史子序列，再做精确兴趣建模；TESR 面对 ESR 的大量候选，强调请求共享历史编码、保留双塔与融合候选相关执行。两者都有 target-aware 历史读取，但搜索缩减历史和复用执行频率不是同一机制。已读过候选信息的状态不能当其他候选的无条件共享缓存；TESR 保持历史侧固定是复用边界。

### 完整实验与资源决定

`full_experiment_status=not_reproduced_private_assets`，`review_done=true`、`full_experiment_review_done=true`、`cost_unknown=true`；私有资产不可得终态，不自动重试。§3.1/§4/伦理段明确依赖私有生产数据/基础设施且不发布日志、用户数据或权重；当前无法忠实重建 end-to-end replay 或真实流量 A/B。原文未披露训练数据量、GPU 型号/卡数、总小时，不能硬写“单 A100/A30 放不下”或给出训练费用。小尺寸 EIM/attention 算术可能可负担，但不代表完整 co-design 已复现；本轮不造替代 scorer、不下载资产、不做探针。
