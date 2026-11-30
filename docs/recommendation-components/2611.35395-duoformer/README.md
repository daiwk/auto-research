# DuoFormer：共享交互与任务专属解释，从第一层并行

[English](README-en.md)

> `component_only` / CPU L1：角色掩码、显式低秩增量和 CDGR 算子。不是完整推荐网络、训练结果或线上收益复现；完整实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](https://arxiv.org/abs/2611.35395v1)，固定 v1 |
| 公司 / 作者机构 | 第一作者 Xiangming Li（与 Shijie Zhu 等贡献），Alibaba Group；固定论文全体作者均标注阿里 |
| 首次公开日期 | **2026-11-26 01:31:31 UTC**；本轮 2026-11-30 捕获，不把会议年份或发现日期当首发 |
| 原作者开源代码 | 固定 v1 未给专属作者仓库；本轮未找到已独立核实的作者方法源码，不能据此断言永不发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`duoformer`；`auto_research.reproductions.duoformer_components.diagnostic` |
| 本地复现代码目录 | `src/auto_research/reproductions/duoformer_components.py`；`tests/test_nov30_industrial_components.py` |

## 原始论文总结

### 背景与主要改动

先共享编码、最后才分任务，会把早期交互压成任务无关视图。DuoFormer让共享特征与每任务 hub/facet 从早期并行发展：facet检索特征，hub汇总并跨任务通信；低秩 K/V 增量让同一特征对不同任务有不同解释。CDGR再用此前梯度的分歧，减弱共享路径更新、增强任务适配路径，而不改变前向值。

```mermaid
flowchart LR
 A[异构特征与序列] --> B[共享特征tokens]
 C[任务hub与多facet] --> D[角色掩码交互]
 B --> D
 B --> E[任务门控低秩K/V增量]
 E --> D
 D --> F[各任务预测]
 F --> G[梯度签名与EMA]
 G --> H[下一步CDGR路由]
 H --> D
```

<!-- paper-figure:start -->
### 原论文关键图

[![DuoFormer Figure 2：并行共享/任务专属通道、角色掩码和梯度路由](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35395v1#page=4)

原文第4页 **Figure 2**，完整图、图例与图注已目视核对，仅裁无关正文；原图按论文 CC BY 4.0 许可归原作者。[来源、裁剪坐标与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

Eq.11的行是query、列是key/value：共享特征S只读S；hub H读全部H与本任务F，**不直接读S**；facet F读S、本任务H/F，不直接读其他任务facet。可选因果hub模式还按任务依赖顺序阻断未来hub。

Eq.13以显式学得的gate形成低秩增量：

$$
\Delta k_{t,i}=\frac{\alpha}{r}[(s_iA_K)\odot\gamma^K_{t,i}]B_K.
$$

V路径同理，增量仅用于facet到feature检索。梯度签名拼接同一特征共享K/V对任务损失的梯度。Eq.21先归一化再EMA；**当前路由使用上一步EMA，新梯度只更新下一步状态**。对其他任务的等权和作余弦比较：

$$
d_{t,i}=\max(0,-\cos(\bar g_{t,i},\sum_{u\ne t}\bar g_{u,i})),\quad a_{t,i}=e^{-d_{t,i}/\tau}.
$$

Eq.25的 $R(x,a)=\operatorname{sg}(x)+a(x-\operatorname{sg}(x))$ 前向仍为x，反向乘a。Eq.26共享路径系数为a，适配路径为 $1+\rho(1-a)$；默认 $\tau=.25,\rho=1$，并非把任务损失简单乘一个共同权重。

### 论文离线与线上效果

Table 1的平均AUC为0.8755，48.84M dense参数、2.42 TFLOPs；UniFormer为0.8718，二者是作者私有数据实验，不是本地测量。§4.6在淘宝搜索广告排序上做7天、5%流量 A/B：CVR **+1.40%**、GMV **+1.41%**、收藏率+2.62%、加购率+1.87%。这是相对线上收益，不能与AUC差值混算；未给置信区间，不补造显著性。

## 本地复现与边界

### 数据协议与代码映射

`role_mask`精确构造Eq.11许可图；`low_rank_increment`执行Eq.13，gate和矩阵由调用方提供，不伪造Eq.12的已训练gate网络。`ema_signatures`和`routing_coefficients`执行Eq.21–24，`cdgr_step`先算旧状态路由、再生成新状态，不原地改输入。`gradient_route`实际构造PyTorch **CPU** stop-gradient图，可检查真实反向梯度。

缺失的组件包括异构tokenizer、完整masked-attention/FFN、学得的gate、任务头、端到端训练与数据读取。没有CUDA路径，没有预测能力或Evolve集成。v1未给默认EMA beta/epsilon，API要求显式提供；零范数signature或其他任务consensus的cosine未定义，本地直接拒绝，不猜成无冲突。局部诊断的beta=.5、epsilon=1e-8仅为教学配置。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.duoformer_components import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov30_industrial_components.py -q
```

### 结果与负控

相反单位梯度给共享系数 $e^{-4}\approx0.0183156$、适配系数约1.9816844；共享值2与增量0.5前向仍为2.5，真实反向分别按两系数缩放。这是机制控制，不是CVR收益。正式[三seed组件指标](metrics/component-cpu-seeds42-44.json)与[本轮原始记录](../../research-audits/nov30-latest/raw-cpu.json)绑定执行源；seed只变化小型控制输入，不是三个独立推荐试验。

负控枚举角色掩码方向、跨任务禁止边、可选hub因果顺序，核低秩矩阵乘法、leave-one-out consensus、旧/新EMA时序与真实autograd；拒绝非法维度、非有限值、越界gate、零cosine、布尔数值和非CPU调用。相同前向不等于相同训练动态，数值有限差分也不能替代stop-gradient反向检查。

### 完整实验与成本决定

§4.1是一个月约**170亿私有样本**，从头训练用**32张H20**，每GPU batch4096；还包括10个基线、消融、缩放矩阵和生产A/B。单A100/A30或Mac不具备该数据和算力，不能从48.84M dense参数反推全链路便宜。总GPU小时未披露，不编造估计。完整实验**成本过高，不复现（审查 DONE）**，不下载、不探跑、不重试；廉价CPU算子不重开完整训练。
