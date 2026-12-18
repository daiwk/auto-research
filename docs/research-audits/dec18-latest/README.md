# 2026-12-18 论文扫描与 CPU 组件

本轮从已合并 PR #278 的实际 main 继续，交付九个 CPU L1 局部组件和一篇资料审查。八篇在 12 月 12–17 日首发，CreativeTrace 为 12 月 4 日官方出版目录补录，ProofEvolve 为 8 月首发、12 月 17 日作者仓库创建带出的历史补录。每篇均有中英说明、原图、四级双语问答及对应专题深读。

| 固定论文 | 交付范围 |
| --- | --- |
| [Google DeepMind CreativeTrace](../../agent-research/2612.08376-creative-trace/README.md) | 已解析答案严格计分与十二族聚合 |
| [Google AIRA](../../recommendation-components/2612.19625-aira-retail-ads/README.md) | 盲评停滞熔断与公开标题计分臂 |
| [Google / Micron Prover–Verifier](../../agent-research/2612.19555-fab-prover-verifier/README.md) | 资料审查，记录合成根因定位协议 |
| [ArtRL](../../agent-research/2612.21970-artrl-online/README.md) | 二元组触发、版本信号筛选和双验收 |
| [ProofEvolve](../../agent-research/2608.26334-proofevolve/README.md) | 已核 AND-OR DAG 局部闭合度与反事实前沿增益 |
| [Meta DeFormer](../../multimodal-models/2612.27220-deformer/README.md) | 在场音轨重混、空轨泄漏与加性潜变量聚合 |
| [Apple Music](../../recommendation-components/2612.26242-apple-music-gated/README.md) | 近期历史均值、四区相关性门控与播放次数信号 |
| [Walmart CaVE](../../recommendation-components/2612.25649-cave-value/README.md) | 标签压缩、候选条件专家混合和双推理计分 |
| [TopoSID v2](../../recommendation-components/2612.20909-toposid/README.md) | 纯阶 walk 重数与 SID margin 回归 |
| [Tencent Yuanbao Search](../../recommendation-components/2612.29115-yuanbao-utility/README.md) | 新独立稿逐文档和集合效用 |

## 来源覆盖与生产证据

官方 12 类 new/recent 24 个回执均解析完整，滚动公告身份 **4,960**。初次 Atom 主查询第 10,000 条后 HTTP 500；保留原失败回执，并将同一请求窗口拆为两个非重叠日期段补查到 EOF。结合补充三类，观察到 **13,352** 个身份，较 12 月 14 日多观察 3,637 个，347 个共有身份事实改变，上一轮身份均在本次观察中。最新可见首发为 12 月 17 日 18:59:59 UTC，最新公告为 12 月 18 日。返回查询仍回显 submittedDate，较早修订的覆盖待核。审查水位保持 **2026-11-15**。[来源记录](source-coverage.json) · [元数据索引](metadata-index.json) · [固定正文/仓库回执](primary-source-receipts.json)

Google AIRA 正文的随机库存扩展对照显示生成标题赢家的相对校准误差增加 100%，完整上线选择规则的精确变换和商业幅度未披露。Apple Music、CaVE、TopoSID 和 Yuanbao 均核到量化生产对照。另核快手 FiGen/GameHook、Pinterest、Etsy 和 Weixin RecFormer 的生产实验并把它们保留为未选入本轮实现的线索。Meta 的 BioLLM、Google DeepMind LiveAV-Bench 与多个 aggregate replay 新仓库留下固定仓库记录，论文身份/精确首发或方法审查仍待核。[优先机构审查](priority-primary-review.json) · [工业效应审查](industry-primary-review.json)

## 实际执行

冻结 commit `ad1264b61128a96f10f494849b3a966c51f7d61b` 绑定十三个执行文件。九个 CPU 组件各用种子 42、43、44，通过 27 次合成机制诊断，总计约 0.069 秒。运行所需模型/数据下载、API 与 CUDA 路径均为零；完整训练、模型评估及生产对照按成本门槛结案。[固定范围与成本](task-scope.json) · [冻结源码](frozen-sources.json) · [原始 CPU 结果](raw-cpu.json)
