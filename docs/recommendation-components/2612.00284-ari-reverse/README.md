# ARI：短时直播内容的两跳逆索引

[English](README-en.md)

> CPU L1，ARI：短时直播内容的两跳逆索引 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.00284v1) · [PDF v1](https://arxiv.org/pdf/2612.00284v1) |
| 公司或作者机构 | Joseph Zhu, Google LLC；相关机构：Google LLC |
| 原始发布日期 | **2026-11-30 19:59:56 UTC** (arXiv v1)，审查固定 v1 2026-11-30 19:59:56 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `ari-reverse`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/approx_reverse_index.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

直播内容随开播、结束不断变化；精确逆索引只能命中热门历史 ID。ARI 把发布和服务都映射到一个共享静态语义 seed 索引。

~~~mermaid
flowchart LR
    A["直播嵌入"] --> B["扇出到多个 seed"]
    B["扇出到多个 seed"] --> C["历史 1-NN"]
    C["历史 1-NN"] --> D["KV 合并打分"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.00284v1#page=2)，版权归原作者所有。Figure 2，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\hat{s}_i=\arg\max_s\cos(h_i,s),\quad \alpha_u(s)=\max_{i:\hat{s}_i=s}\cos(h_i,s),\quad R(c)=\max_s\alpha_u(s)\cos(s,c).
$$

发布时 top-K seed 对应有限候选列表；请求时相似度门槛只作用于第一跳，重复 seed 保留最大历史权重。第二跳过滤已看/结束候选并取跨 seed 最大乘积。

### 论文离线与线上效果

§V-F 14 天用户分流报告直播观看 +1.30%、日活参与 +1.16%、未登录冷启动观看 +6.69%；原文另报告热门创作者曝光集中度下降。服务 seed 规模为旧方案的五分之一。

## 本地复现与边界

### 数据协议与代码映射

CPU 只输入小型固定嵌入、列表和显式结束/已看身份；精确 cosine 代替 ScaNN。实际测试核对扇出、去重、乘积、过滤、VCD/CCD；不模拟 TTL 服务或用户流量。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.approx_reverse_index import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `vcd` | 0.00299768437 |
| `ccd` | 0.00203875511 |
| `viewer_coverage` | 1 |
| `corpus_coverage` | 1 |

bounded_postings、long_tail_routes_by_similarity、deduplicated_key_union、max_product_score、both_coverages.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

生产直播 seed 索引、嵌入/KV 服务和请求/更新不对称负载，14 天 YouTube Live 实验涉及数千万日活用户。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

LSER 把较重的用户向量 nearline 计算并读取最近完成值，ARI 把新内容的检索工作移到发布路径。两者均要版本一致，但缓存对象不同。 [同主题参照](../2611.26096-lser-serving/README.md)。
