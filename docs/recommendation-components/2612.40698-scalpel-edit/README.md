# The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.40698v1) · [PDF v1](https://arxiv.org/pdf/2612.40698v1) |
| 公司或作者机构 | Ganglin Bao · Tencent Yuanbao Team |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-24 09:59:17 UTC (arXiv v1) · 2026-12-25 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `scalpel-edit` · CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/scalpel_edit.py` · `tests/test_dec26_scalpel.py` |

## 原始论文总结

### 背景与主要改动

垂直搜索需要扩大同一查询下高低等级文档的分差，还要限制通用查询的相对分数变化。冻结末端特征后，独立打分头的变化可以直接用线性方程求解。

~~~mermaid
flowchart LR
    A["目标分差"] --> B["参考查询中心化"] --> C["正则方程"] --> D["打分头增量"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.40698v1#page=4)第 4 页图 3，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 2、4 和附录 A 对异级文档对计算缺口 max(0, min(等级差, 2) − 原分差)。特征按 RMS 缩放，两来源分别取均值再按 4 比 1 加权。参考集按查询去均值，对扰动加罚，再解带岭正则的正规方程。

### 论文离线与线上效果

表 1 完整 Vertical 1 编辑令目标随机集 PNR 从 3.3069 到 3.4690，通用随机集从 4.3980 到 4.3820。§5 表 3 独立线上 A/B 两组各 5%，持续两周，相对对照专家 GSB 提高 14.4%，坏例率下降 18.2%。不能归因到单个头。

## 本地复现

fit_head_edit 只解 Vertical 1 的独立头增量，用两个目标对和七条参考记录检查保护项及查询内平移不变性。未执行末层 FFN、注意力编辑或权重导出。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.scalpel_edit import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `base_gap` | -0.4 | -0.4 | -0.4 |
| `edited_gap` | 0.794258 | 0.473102 | 0.764497 |
| `protected_squared_distortion` | 1.4462 | 2.08194 | 1.53753 |
| `unprotected_squared_distortion` | 2.36134 | 6.51681 | 2.63611 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

AgreRank 以稀疏与稠密召回共识扩展单次查询。Scalpel Edit 更新共享权重，影响范围可跨查询，因此另用参考查询约束副作用。两者的回归检查应分别关注锚点漂移和通用分差。

## 高成本完整实验

§3–5 需要私有 1.32B 排序器、8,570 条目标记录、参考查询、末层联合编辑和线上流量。作者估算一次编辑 1.90 GPU 小时，复现全部场景的权重和日志不可得。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
