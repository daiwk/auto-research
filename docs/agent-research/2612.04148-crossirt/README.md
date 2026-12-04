# CrossIRT：把排行榜相关性变成留出式测量审查

[English](README-en.md)

> component_only / l1_mechanism：真实作者公开分数的 CPU 重分析，**不是新 Agent 能力或全论文复现**。仅实现 Final→Final 固定转移协议。完整模型 rollout 矩阵**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文 | [arXiv 2612.04148v1](https://arxiv.org/abs/2612.04148v1)；[固定 v1 正文](https://arxiv.org/html/2612.04148v1) |
| 公司 / 作者机构 | 一作 Beiduo Chen；MaiNLP, LMU Munich；Tencent Hunyuan AI Data；含腾讯实习贡献 |
| 首次公开日期 | **2026-12-02 16:48:42 UTC**，arXiv v1，不是公告日 |
| 原作者代码 | [Mckysse/CrossIRT](https://github.com/Mckysse/CrossIRT/tree/c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db)，commit c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db；Apache-2.0，外部 benchmark 各守许可 |
| 本地 adapter / key | adapter: null；`crossirt` |
| 本地复现代码目录 | src/auto_research/agent_research/crossirt.py；tests/test_dec04_crossirt.py |

## 原始论文总结

### 背景与主要改动

异质 Agent benchmark 的末分衡量不同任务，不应把排行榜相关性直接当共同能力。CrossIRT 用共同模型作 respondent，固定信号表示后分别检查局部有效性与跨 benchmark 留出预测。正文再从已有轨迹重建 outcome-blinded 过程信号，隔离 final-score 别名；不能用最终答案构造所谓过程能力。

~~~mermaid
flowchart LR
 P[已冻结48模型乘7 benchmark分数] --> M[删除目标benchmark输入列]
 M --> F[留出模型或整个家族]
 F --> R[仅训练折预处理及固定Ridge]
 R --> E[预测后才读取留出目标评分]
 E --> A[逐目标指标后宏平均]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![CrossIRT 原论文 Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.04148v1#page=3)的固定 v1 PDF 第3页，完整原图和原图注，仅裁掉周围正文；无重绘、改标签或数值。版权归原作者所有。[来源与裁切指纹](assets/provenance.json)。不是本地重新运行模型的证据。
<!-- paper-figure:end -->

### 核心公式

严格取已有 Final→Final arm。对目标 benchmark t 删除其输入列，在其余模型的训练折拟合：

$$
\hat\beta=(X_c^\top X_c+0.1I)^{-1}X_c^\top y_c,\quad
\hat y_m=(x_m-\bar X_{\rm train})^\top\hat\beta+\bar y_{\rm train}.
$$

仅训练折估计缺值均值、删全缺/常数维、均值中心化，**不按方差缩放**。LOMO 留出模型，LOFO 留出同家族所有模型。留出目标列不进输入或训练响应。逐目标算 MSE、Spearman、非平局 pairwise accuracy，再等权宏平均。

### 论文离线与线上效果

作者发布 48模型、13家族、7 benchmark 的 336 scored cells，并研究 native/reconstructed 过程信号的两道有效性门。固定 Final→Final 宏 Spearman 约 0.300，是本地唯一复算的已有论文臂；不宣称复现过程信号提升、两门完整比较或 learned IRT。未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

保留固定作者 commit 的 20,808 字节[分数 CSV](assets/frozen-48x7-scores.csv)及 2,135 字节[模型清单](assets/model-panel.csv)。SHA256 分别为 d248d56ea436dd3ddb2641cc0e8f4268a7c732b7822f1f824a1614abfa2c1795、c2d9dfd1683a182495f6355aa69ec4989b6361f95a4b9cf7775613435445f50f。[来源](assets/data-provenance.json)记录原路径、许可。运行先核逐字指纹、48×7完整覆盖、13家族和正分母；不同分母不改为记录加权。

load_frozen_panel 读取已有作者分数；ridge_predict/final_transfer 为独立 NumPy 实现。没有下载 946,667 行过程 bank，没有伪造过程特征、轨迹、gold、judge、neural IRT 或 rollout。作者 artifact 不是独立模型重测。入口以研究仓库内资产为边界，不广告 wheel 内完整 benchmark。

~~~bash
PYTHONPATH=src python -c 'from auto_research.agent_research.crossirt import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_crossirt.py -q
~~~

### 结果、负控与边界

单测重析已有 Final→Final arm，验证文件篡改拒绝、改留出目标不影响自身预测、家族隔离、train-only imputation、常数维、不做 variance scaling、并列秩。常数目标/预测秩指标保持 undefined，不填零。[正式三 seed CPU 指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码 0520159e2af04a547fd293ee403cb61e87bcb5a7，检查通过；固定表各 seed 相同，不是新 Agent 评测或三次独立模型实验。CPU-only，无 Evolve。

### 同主题比较与边界

实读同卡 [TAME](../2611.40416-tame/README.md)。TAME 保护平均提升与 start/record 类别底线，要求合法认证采样；CrossIRT 检查信号是否预测留出模型/家族的另一 benchmark 信号。LOMO/LOFO 不是任意停时部署证书或自我改进保证。两者都依赖信息隔离，被保护对象不同。

### 完整实验与成本决定

固定表重析便宜，已纳入范围；完整重跑涉及 48模型×7环境、闭源 API、语义注释及 learned IRT。只有单 A100/A30 或 Mac，不能假定 API 免费、旧模型仍可得。完整模型矩阵**成本过高，不复现（审查 DONE）**，不探跑、不下权重/任务集、不付费、不自动重试。过程 bank 明确未实施，不把 Final arm 当全论文。

### 来源核对

已读固定 v1 §3、S2.3、S3 和固定作者转移/预处理/指标代码。PDF SHA256：ea77601e65c49f48e0762a2d474c45ffdd865a22e071d405f0065a5b539f0381。未声称独立核验所有模型输出或穷尽 benchmark。
