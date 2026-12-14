# 网易云音乐 OneModel 的字段隔离 GRPO

> 本地 CPU L1 在给定检索集合与词元得分上核算奖励、组优势和字段隔离损失。完整训练和生产对照成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [固定 v1](https://arxiv.org/abs/2612.16518v1) · [正文](https://arxiv.org/html/2612.16518v1) |
| 公司 / 作者机构 | 一作 Huiyun Liu 署 NetEase Cloud Music（网易云音乐），合作者另署郑州大学 |
| 首次公开日期 | **2026-12-10 10:43:07 UTC**，arXiv v1，cs.IR 于 12 月 11 日公告 |
| 原作者源码 | 固定论文及截至 2026-12-14 的题名和作者仓库检索未找到公开实现 |
| 本地 adapter / key | `adapter: null`，`music-onemodel`，CPU L1 |
| 本地复现代码目录 | `src/auto_research/reproductions/music_onemodel_grpo.py` · `tests/test_dec14_music_onemodel.py` |

## 原始论文总结

### 背景与主要改动

网易云音乐使用同一 4B 模型处理 Main Search 短词和 MusicMind 自然语言请求。完成输出协议、输入特征和音乐领域微调后，作者用真实检索与消费反馈优化生成的多路径扩展字段。词元掩码只给扩展位置策略和 KL 项，SFT 核心字段的规范化结果则作为组奖励的护栏，抑制通过改写原意图取得的高奖励。

~~~mermaid
flowchart LR
    A[同一查询的多条生成轨迹] --> B[前五条扩展路径的检索并集]
    B --> C[消费命中和检索惩罚]
    A --> D[全部路径的复制惩罚]
    A --> E[与冻结 SFT 比较核心字段]
    C --> F[仅在有效轨迹中计算组优势]
    D --> F
    E --> F
    F --> G[只在扩展词元汇总裁剪目标和 KL]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 1，阶段训练与字段隔离](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.16518v1#page=3)

图片来自[原论文](https://arxiv.org/pdf/2612.16518v1#page=3) Figure 1，版权归原作者所有。保留完整图面，图注见原文。[来源指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式（5）按同一查询的最高有效消费次数归一权重，式（6）仅在合法且检索非空的轨迹上计算。复用轨迹前五条路径的检索去重并集 $U$。以 $C$ 表示消费集合，$B$ 表示冻结 SFT 核心约束的基础结果，固定论文系数可写为

$$
R=\sum_{s\in U\cap C} w_s-0.1\frac{|U\cap B|}{|U|}
-\left(1-\frac{|U\cap C|}{|U|}\right)-0.03 n_{\rm eff}
-0.2\max(0,k-5)-P_{\rm sim}-C_{\rm guard}.
$$

式（7）的 Jaccard 复制惩罚覆盖全部生成路径；式（10）的核心字段漂移固定扣 0.5。式（8）按合法、非空轨迹计算样本标准差，只有一条有效轨迹时用 $R/(1+\epsilon)$。式（9）在给定的扩展掩码内同时汇总裁剪策略项与 KL，除以活跃扩展词元总数。

### 论文离线与线上效果

§4.5 Table 6 报告 14 天线上对照，覆盖 Main Search 流量的 10% 与 MusicMind 流量的 50%。Main Search 相比部署的 BERT，CTR 和 CVR 分别相对增加 0.32% 和 0.35%；宽泛意图子集分别增加 3.30% 和 1.92%。MusicMind 相比旧提示链，有效消费率从 28.37% 到 33.81%，相对提高 19.18%。论文当前表格给的是各对照总覆盖比例，未披露逐臂的精确切分。这些是整套部署结果。

## 本地复现

### 数据协议与代码映射

`retrieval_reward` 接收已规范化的核心与扩展属性对、前五条路径的已检索集合、消费计数、冻结 SFT 的基础集合和核心一致标志。结构不合法或检索并集为空时返回空值，由 `valid_group_advantages` 排除。`expansion_objective` 读取给定的新旧策略比、逐词元 KL 和扩展掩码。掩码无活跃词元时，本地接口返回 0。奖励、归一化和掩码由各自输入定义；有效模式但检索为空的轨迹若仍给出了活跃掩码，其优势为零，活跃 KL 仍按式（9）计算。

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.music_onemodel_grpo import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### 结果、负控与成本

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)检查重复召回只记一次、第五条以外的路径仍会触发复制惩罚、单例归一化与仅扩展位置参与目标。§4.1 使用 Qwen3.5-4B、27.3 亿音乐领域预训练词元和近万条 GRPO 查询，每条查询 8 个 rollout 及外部检索。完整训练、私有日志、曲库检索、INT4 服务和生产 A/B 超出单张 A100/A30 或 Mac，成本过高，不复现（审查 DONE）。

### 同主题比较与边界

[GRAM-RR](../2612.12974-gram-rr/README.md)学习多意图向量和商品的检索对齐，以留存点击构造对比及偏好损失。OneModel 直接评价生成的扩展路径，依据去重检索并集和消费反馈给扩展词元分配训练信用。前者侧重意图和商品嵌入，后者侧重查询文本中的输出字段。
