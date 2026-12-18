# ArtRL：根据在线学习信号改写任务

[English](README-en.md)

> CPU L1：二元组改写方向、当前版本信号挑选和双验收判定。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.21970v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.21970v1) · [HTML 正文](https://arxiv.org/html/2612.21970v1) |
| 公司 / 作者机构 | 一作 Yichuan Wang 署 UC Berkeley / Meta Superintelligence Labs；机构：UC Berkeley、Meta Superintelligence Labs、Princeton University |
| 首次公开日期 | **2026-12-14 10:56:54 UTC**，arXiv v1，2026-12-15 公告 |
| 原作者代码 | [公开作者代码](https://github.com/facebookresearch/ArtRL/tree/3c65dcabdcdcffff224c5289b4354e20254a817d)。公开仓库创建于 2026-12-11T01:39:15Z，固定源码与 README 已核。 |
| 本地 adapter / key | `adapter: null`, `artrl-online`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/artrl_online.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

固定任务集合随策略进步会出现全过或全败的 rollout group，组相对优势为零。ArtRL 依据真实失败/成功轨迹适当调整任务难度，保留任务历史和同轮混合组作为参考。独立作者编写 verifier，先验证参考解能过、空工作区不能过，然后在后台发布版本供后续训练抽取。

~~~mermaid
flowchart LR
    A["当前任务版本与二元奖励组"] --> B["全过加难或全败降难"]
    B["全过加难或全败降难"] --> C["轨迹与两层记忆改写"]
    C["轨迹与两层记忆改写"] --> D["独立 verifier 两项验收"]
    D["独立 verifier 两项验收"] --> E["后续训练热更新"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.21970v1#page=4)，版权归原作者所有。Figure 2，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\widehat A_i=\frac{R_i-\overline R}{\operatorname{std}(R)+\epsilon},\qquad
P(\text{mixed})=1-p^k-(1-p)^k.
$$

§4–5 里只在全过/全败组发信号，独立二元成功率 p 下的混合组概率在 p=1/2 最大。Appendix B.1 要求旧版本信号关闭、同一任务至多一个改写在飞、当前版本只取最新极端组；之后同版本 mixed group 关闭待处理信号。验收检查须用独立 fresh container 的参考解和空工作区。

### 论文离线与线上效果

§6 Table 与 Figure 4 的 Terminal-Bench 2.1 9B avg@5，base 22.2%、固定任务 RL 31.0%、ArtRL 40.2%；另评估 35B-A3B 与 122B-A10B，并报告跨任务/harness 转移。§5.4 改写耗时中位 13 分钟，训练抽到新版本的间隔允许后台运行。未报告生产用户 A/B。

## 本地复现与边界

### 数据协议与代码映射

`rewrite_direction`、`mixed_group_probability` 解释显式二元组。`select_refresh` 给定一个任务的完成事件顺序、当前版本与在飞标志，执行所列三条队列筛选规则。`revision_admissible` 只接收两个外部布尔 verdict；没有参考解内容接口。任务编辑器、并发队列持久化、训练、容器重建和运行中回滚由完整协议负责。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.artrl_online import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

使用 42/43/44 构造当前/过期版本事件，验证 mixed 取消、最新信号选择、在飞屏蔽及参考/空环境的四种布尔情况。k=4、p=0.5 的混合概率为 0.875。诊断只计算既有事件的选择与验收合同。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§6 和 Appendix N 报 1,235 个种子任务、9B/35B-A3B/122B-A10B 策略。9B 一轮为 128 张 H100 运行 35 小时（4,480 GPU-hours），作者估算含沙盒与 coding agent 约 37,300 美元。完整配置明显超出预算。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

T1 把终端多轮任务的环境和 RL 轨迹反馈组织为策略学习；ArtRL 在训练中持续替换失去混合梯度的任务版本，用独立 verifier 约束环境改动。两篇的 rollout 训练环节都需要真实执行。 [同主题参照](../2609.11042-t1-terminal-rl/README.md).
