# OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking

[English](README-en.md)

> L1 CPU机制组件；不是完整模型能力复现，不进入Evolve晋级。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2611.40289v1](https://arxiv.org/abs/2611.40289v1) |
| 一作所属机构/公司/学校 | Zhi Kou，Alibaba / Taobao & Tmall Group；合作者详原文首页 |
| 首次公开日期 | 2026-11-30T02:32:44Z（arXiv v1）；公告日期本轮未核，非猜测 |
| 原文开源代码 | 固定v1/arXiv与本轮有界作者源码检索中未找到已核实专属仓库；不等同确认从未发布。 |
| Adapter | 无完整adapter；CPU组件 `omniprerank` |
| 本地复现代码 | [`src/auto_research/reproductions/omniprerank_continuation.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/omniprerank_continuation.py) |

## 原始论文总结

### 背景与主要改动

传统粗排与精排各做特征编码和网络前向，截断后留下的候选又被重新计算。OmniPreRank把浅层粗排作为深层模型的前缀：统一输入嵌入，经早期块产生粗分和完整token隐藏状态；只把保留候选送进后续块。论文的EST、LCA与bid-conditioned readout还涉及完整网络与广告逻辑，不能由一个cache类代表。

### 核心公式

设浅层为S、深层为D，候选集合C经粗排截断为R。复用要求对保留候选满足

$$
h_i=S(x_i),\qquad s_i=D(h_i),\quad i\in R.
$$

交接的是候选×token×width的完整状态，不是浅层score或均值向量。简化工作量按论文Eq15的分解：

$$
W_{reuse}=|C|(c_{input}+c_S+c_{bid})+|R|(c_D+c_{bid}).
$$

这只是算术计费；分布式传输、GPU排队、实际吞吐和延迟必须另测。本地用request/revision/TTL验证票据；任何缺失或过期按整包回退浅层分数，不能把部分深分与浅分混排。

这里的回退只约束一个本地请求包内：§5.3原系统仍合并不同包的Deep/Shallow ECPM，未加额外cross-depth校准。不能把本地整包协议误解为原生产系统全局禁止浅深分合并。

### 论文结果与生产证据

§5.4在线实验持续7天、各组10%流量：相对同期生产基线，RPM +2.14%、ROI +1.09%、CTR +1.34%。全深计算RPM +2.35%，2.14/2.35约91.1%是保留的增益比例，不是绝对模型准确率。预测资源减少36.7%针对LTR与GMV两套服务的合计基线，不能写成相对LTR单服务减少36.7%。Table2在Pro5000上报告1950包/秒/GPU、P99 45ms；完整深算为800/56ms、重算为1200/63ms。这些都是作者结果，不是本地测速。

## 本地复现

### 数据协议与代码映射

`save_states`保存不可变的完整状态；`resume_states`核身份、版本、TTL和候选顺序；`continue_or_fallback`仅在整包命中后调用外部suffix。诊断使用显式教学非线性块，与不截断的完整计算比较逐元素结果。块是控制算子，未学习EST/LCA、embedding、价格逻辑，也没有RPC或GPU常驻缓存。

### 结果与负控

CPU三seed检查完整状态续算相等、不可变快照、乱序候选保持、过期整包回退及成本算式。错误request/revision或缺候选不得调用suffix。局部相等成立的前提是外部块与复算采用相同上下文；若跨候选attention或随机状态不同，必须由调用方定义并验证等价条件，不能把本诊断当普适分布式等价证明。

<!-- paper-figure:start -->
### 原论文关键图

[![omniprerank 原论文 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40289v1)

原论文Figure 2，完整图例及图注已目视核对；[提取坐标、许可与SHA](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.40289v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

## 运行、成本与复现边界

§5.1及Appendix A.1/Table4使用128张H20（96GB）、超过十亿条私有日志、每GPU batch20k训练一轮，另有生产服务和在线实验；单A100/A30或Mac完整矩阵成本过高，不复现（审查DONE）。

本地统一执行[冻结命令与预检](../../research-audits/dec01-latest/preflight.json)，不下载模型、不训练完整网络、不调用API，CPU42/43/44仅检查机制。[三seed结构化指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码与原始结果，不作为能力排行。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.omniprerank_continuation import diagnostic; print(diagnostic(42, device="cpu"))'
```
