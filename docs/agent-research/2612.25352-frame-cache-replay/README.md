# Frames：按版本管理 Agent 的可共享前缀成本

[English](README-en.md)

> CPU L1，Frames：按版本管理 Agent 的可共享前缀成本 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.25352v1) · [PDF v1](https://arxiv.org/pdf/2612.25352v1) |
| 公司或作者机构 | Bing Dai, Google；相关机构：Google |
| 原始发布日期 | **2026-12-15 19:05:13 UTC** (arXiv v1)，审查固定 v1 2026-12-15 19:05:13 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `frame-cache-replay`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/frame_cache_replay.py` · `tests/test_dec18_review_supplement.py` |

## 原始论文总结

### 背景与主要改动

Agent 的前缀按字节、工具与提供商缓存参数复用。Frames 将稳定块编译为命名前缀，波动状态放到尾部，再按调用日志核算 TTL 和费用。

~~~mermaid
flowchart LR
    A["固定工具与前缀"] --> B["内容寻址和共享范围"]
    B["内容寻址和共享范围"] --> C["TTL 命中或写入"]
    C["TTL 命中或写入"] --> D["价格化回放"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Section 7.3 original results table](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.25352v1#page=17)，版权归原作者所有。Section 7.3 original results table，PDF 第 17 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
C=N_u+p_rN_r+1.25N_{w,5m}+2N_{w,1h},\qquad p_r\in\{0.05,0.10\}.
$$

§3.2 affinity 由 tools、frame bytes、model 确定，非文本参数另固定。auto 在近一小时见过前缀时选长 TTL；在热短 TTL entry 上读取不会把它延长成一小时条目。

### 论文离线与线上效果

单作者工作区 206,753 调用中的写入成本占输入支出 54–68.4%。§7.2 12 线程交替对照首调用读取比例 16.3% 到 72.9%，作者按 .05 读价格得 -61%；§7.3 auto 到第三个间隔线程达到盈亏平衡，回放并非线上随机大流量实验。

## 本地复现与边界

### 数据协议与代码映射

CPU 输入合成的固定前缀字节、工具、非文本键、时刻及 token 数，只回放一段共享前缀；不读用户会话、不调用模型或真实提供商，也不模拟容量驱逐、lookback 和质量门控。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.frame_cache_replay import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `fixed_short_cost` | 500 |
| `auto_cost` | 345 |

auto_cold_then_upgrade、third_call_break_even、warm_read_retains_short_ttl、nontext_parameter_miss、byte_mutation_miss、priced_token_ledger.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

单个作者私有工作区 14,022 会话、206,753 调用；182,108 调用仿真与商用提供商 34 个真实线程的三项实验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Cache Engineering（AKV）直接调整活跃 KV 的 drop/repos 与历史标识；Frames 在客户端保持稳定 prefix 和 TTL 控制，未操作模型内部 K/V 张量。 [同主题参照](../2610.28577-cache-engineering/README.md)。
