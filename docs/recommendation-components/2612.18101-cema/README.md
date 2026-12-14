# 高德 CEMA 的行为对齐与结构化负例

> 本地 CPU L1 在给定目录与向量上抽取结构化负例、计算行为加权 InfoNCE。完整模型训练和生产实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [固定 v1](https://arxiv.org/abs/2612.18101v1) · [正文](https://arxiv.org/html/2612.18101v1) |
| 公司 / 作者机构 | 一作 Yi Zou 与共同一作 Siyuan Wang 等均署 AMAP, Alibaba Group（高德，阿里巴巴集团） |
| 首次公开日期 | **2026-12-11 07:42:42 UTC**，arXiv v1，cs.IR 于 12 月 14 日公告 |
| 原作者源码 | 固定论文及截至 2026-12-14 的题名和作者仓库检索未找到公开实现 |
| 本地 adapter / key | `adapter: null`，`cema`，CPU L1 |
| 本地复现代码目录 | `src/auto_research/reproductions/cema_contrastive.py` · `tests/test_dec14_cema_contrastive.py` |

## 原始论文总结

### 背景与主要改动

高德首页既可从读过的笔记出发召回相关笔记，也可从去过的兴趣点（POI）出发召回体验内容。CEMA 第一阶段用六项生成任务联结笔记、POI 与辅助商品。第二阶段用同一用户会话里的后续笔记点击、商品点击或导航构造行为正对。线上系统按触发 ID 读每日更新的邻居表，再参与既有多通道排序。

~~~mermaid
flowchart LR
    A[笔记 POI 商品的生成式适配任务] --> B[共享语义编码]
    C[会话内后续互动] --> D[行为正对和结构化负例]
    B --> E[加权对比对齐]
    D --> E
    E --> F[离线更新邻居]
    F --> G[线上按 ID 取候选]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 2，语义训练、行为对齐和召回](assets/paper-figure-01.png)](https://arxiv.org/html/2612.18101v1#S3.F2)

图片来自[原论文](https://arxiv.org/html/2612.18101v1#S3.F2) Figure 2，版权归原作者所有。原图说明见论文。[固定 HTML 和原 PNG 指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§III-C 为每个正例选择四个同实体类型的负例，排除锚点 POI、正例 POI 与锚点关联的 POI。先取至多两个同城、同 POI 粗类目的困难负例，再从余下符合条件的目录补齐。固定 v1 式（4）–（5）把每组锚点与正例、四负例的余弦分数分别计算：

$$
\ell_i=\log\!\left(1+\sum_{j=1}^{4} e^{(s_{ij}^{-}-s_i^{+})/\tau}\right),\qquad
\mathcal{L}_{\rm ret}=\frac{1}{B}\sum_{i=1}^B w_i\ell_i .
$$

笔记点击权重为 1，商品点击和导航权重为 0.5。分母只含该组显式负例，批聚合仍除以组数 $B$，默认温度为 0.07。

### 论文离线与线上效果

§IV-E Table IV 给出五天的高德首页生产对照，每组各用 9% 流量。实验组在原有通道上加 CEMA-2B，卡片 PV CTR 相对提升 2.94%，UV CTR 提升 2.25%，人均卡片点击提升 2.51%，Feed DAU 提升 2.39%，这四项被标为显著；人均卡片曝光下降 0.42%，未达显著。固定 v1 还报告发现、同城和附近 Feed 已在论文观察时全量服务三个月。加通道的生产收益包含整个系统链路。

## 本地复现

### 数据协议与代码映射

`sample_negatives` 接收调用方提供的正例元数据、锚点及已关联 POI、唯一目录 ID 和随机数生成器。对 eligible 目录内实体不放回抽样。困难池不足时从剩余合格实体补齐；全池少于四个时显式拒绝。`alignment_loss` 接收归一化后的锚点和按正例在前组织的五个向量，使用给定事件指定权重。由调用方负责挑选会话正对、编码内容和配置上下游索引。

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cema_contrastive import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### 结果、负控与成本

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)用合成目录验证同类型与 POI 排除、缺少困难项时补齐，以及无批内隐式负例的加权损失。§IV-A 的完整配置用 32 张 H20、约 26 万指令样本和 2.67 万行为组；离线比较还要固定 303 万篇笔记的目录。真实目录、行为日志、每日索引和生产流量超出单张 A100/A30 或 Mac 所能获得的资源，成本过高，不复现（审查 DONE）。

### 同主题比较与边界

[CAMIE](../../reproductions/2608.30255-camie/README.md)用共同互动商品对和对称批内 InfoNCE 对齐内容与行为。CEMA 在笔记、地点、辅助商品之间组织不同权重的行为信号，以同城同类目录负例控制候选难度。两者的实验指标与被采样的候选集合都不同。
