# GameHook：真实玩法约束下的广告奖励

[English](README-en.md)

> CPU L1，GameHook：真实玩法约束下的广告奖励 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.23903v1) · [PDF v1](https://arxiv.org/pdf/2612.23903v1) |
| 公司或作者机构 | Ruoxuan Xia, University of Science and Technology of China / Kuaishou Technology；相关机构：University of Science and Technology of China, Kuaishou Technology, National University of Singapore |
| 原始发布日期 | **2026-12-15 07:17:04 UTC** (arXiv v1)，审查固定 v1 2026-12-15 07:17:04 UTC |
| 原作者代码 | [作者项目页](https://github.com/RuoxuanXia/GameHook/tree/63e68d5e9873ba70eadbfb71fc6a962a4916326f)包含示例和站点 JS，未找到模型或训练源码。 |
| 本地 adapter / key | `adapter: null`, `gamehook-reward`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/gamehook_rewards.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

在已有真实游戏素材上加入个性化生成 hook，可以避免纯生成视频把不存在的玩法当广告。规划阶段同时优化点击与有效观看。

~~~mermaid
flowchart LR
    A["玩法与用户群"] --> B["外部脚本验收"]
    B["外部脚本验收"] --> C["双奖励头"]
    C["双奖励头"] --> D["组优势"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.23903v1#page=6)，版权归原作者所有。Figure 3，PDF 第 6 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
R(y)=H(y)(\hat p_{click}(y)+\hat p_{ev}(y))/2,\quad A_i=(R_i-\bar R)/(\mathrm{Std}(R)+\delta).
$$

§3.2 H 是外部有效性检查，失败即零分；通过后两种预估概率等权。作者再用组优势和 GRPO 更新规划器。

### 论文离线与线上效果

Table 1 十天设备随机、每臂 10%，EVR +6.740%、CTR +3.565%、游戏 DAU +1.863%、回流设备 +5.760%，作者报告 p<0.01。

## 本地复现与边界

### 数据协议与代码映射

只接受两个概率及外部布尔有效性，计算奖励和组优势。没有生成广告、训练 URM 或把固定验收当作可运行 Agent。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gamehook_rewards import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `valid_best_reward` | 0.6 |
| `invalid_advantage` | -1.33630085 |

invalid_zero_even_high_scores、two_heads_mean、relative_order、constant_group.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

1,400 万私有交互训练奖励模型，涉及多 Agent 脚本优化、视频生成、TTS 及十天真实广告试验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CutAgent 的 creative gene 管理叙述单元和视频修复；GameHook 显式将真实玩法有效性放在双目标奖励前。 [同主题参照](../2611.22418-cutagent/README.md)。
