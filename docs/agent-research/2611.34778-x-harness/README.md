# X-Harness：机器人策略 Harness 的条件化设计研究

[English](README-en.md)

> 固定 v1 正式论文与近期官方代码线索的 review-only 收录。CPU mock 不是机器人能力；完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents，固定 v1](https://arxiv.org/abs/2611.34778v1)；[固定 HTML](https://arxiv.org/html/2611.34778v1) |
| 公司 / 作者机构 | 一作 Yuxiang Lai：Google、Emory University；其他单位含 USC、University of Florida、University of Chicago、UCSB、Ohio State、UAB。固定 PDF 首页编号 byline 确认，不按姓名或 repo 雇主推断 |
| 原始首次公开日期 | **2026-11-25 17:39:10 UTC**，仅 v1；封面 2026-11-26 是文档日期。12 月 2 日仓库更新是代码事件线索，不是新首发或新修订 |
| 原作者开源代码 | [google-research/x-as-policies](https://github.com/google-research/x-as-policies/tree/29737ac01459f2101ffd262fbf590317013e798e)，Apache-2.0；材料 CC-BY。仓库包含 harness/adapter/mock，但不含模型权重、外部 simulator 和完整 rollout logs |
| 本地 Adapter / 方法键 | `adapter: null`；`agent-research:x-harness`；无 Evolve |
| 本地复现代码目录 | 无，review-only；未 clone、未执行 mock 或机器人控制 |

## 原始论文总结

### 背景与主要改动

VLM 能解释场景却不擅长直接输出精确 3D gripper poses；VLA/WAM 能平滑控制，但容易在记忆、推理及分布偏移下失效。论文研究连接二者的 policy harness：输入上下文、感知/动作工具、策略代码形式、测试前代码演化和运行时 VLM 介入。结果是依赖 VLM 编码强度和 base policy 能力的条件化设计指南，不是一个模板对所有模型都更好。

### 核心机制与选择合同

闭环策略代码读取实时反馈，在 Offline 运行时可不调用 VLM；Semi-online 只在失败触发后多轮救援，Full-online 每子目标调用。策略在训练 seeds 上做 4–8 轮演化，经 regression check 选择后冻结，再用 held-out test seeds 评估。§3.2 指出训练为 1000+ 等独立 seeds，测试通常 0–19；不能把 test diagnostics 交给代码生成者。

§5.3 的多轮 rescue 与一次 takeover 不同：后者可能覆盖演化出的修复并破坏本来能完成的 episode。§4.4 的 symbolic templates 帮助弱编码模型，却可能限制强模型的自由代码。作者衡量的 VLM-wait-adjusted rate 为

$$
\mathrm{Hz}_{eff}=\frac{S}{S/f+T_{VLM}},
$$

其中 S 为平均控制步、f 为 simulator 原生频率。零 VLM 调用按定义达到原生 rate，不代表忽略本地 GPU 负载的量是完整 wall-clock 吞吐；论文另报实际时长。

<!-- paper-figure:start -->
### 原论文关键图

[![Figure 1：研究规模、成本和七项设计](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.34778v1#page=1)

下载中断的固定 v1 PDF 经 PyMuPDF repair **仅恢复和核验第 1 页**；该页 byline、Figure 1 和图注完整可见、已目视核验。此图不证明整份 PDF 完整；方法正文以固定 HTML 为准。[来源与 SHA256](assets/provenance.json)。图片来自[原论文](https://arxiv.org/pdf/2611.34778v1#page=1)，版权归原作者所有；首页标注 © 2026 Google，非本地结果。
<!-- paper-figure:end -->

### 论文离线与线上效果

§3.2/Appendix E 记录 489,380 logged rollouts、4,025 cells、8 benchmarks/267 tasks、6 cloud VLMs、15 VLA/WAM checkpoints，关键比较用两层 paired bootstrap 和 Holm 校正。§6 的不同 recipe 对 base policy 改善最高 +42.8 points；不能把各 benchmark 的最大收益平均成一个统一模型提升。正文含双臂 YAM 实机验证，不是生产线上随机对照 A/B。未报告量化生产 A/B。

## 本地复现

### 审查边界与代码映射

只审查论文与官方 README。作者 CPU mock 演示 `set_task/get_action/update_step` 合同、ProgramError 与 InfrastructureError、test gate 和 replay 页面；它不运行真实 VLM/VLA、感知模型或环境，不足以验证策略生成和 robot-use 能力。故没有把 mock 或 registry 标签当成本地可执行 Evolve 算子，也没有控制真实机器人。

### 同主题比较与边界

实读同属 `harness-and-self-improvement` 的 [HarnessLens 中英正文](../2608.27311-harnesslens/README.md)。HarnessLens 按受影响行为选择配对验证并要求可归因证据；X-Harness 的训练前演化把 regression check 放在机器人闭环策略版本选择中，随后还有 Offline/Semi-online/Full-online 时序。二者都限制接纳，但任务采样对象、运行时控制与能力证据不同，不能把行为定向验证的 ToolRoute 分数解释成机器人成功率。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**，终态 `not_reproduced_high_cost`。首页 Figure 1 和 Appendix E 披露 **28,000+ H100 GPU-hours、42B+ VLM tokens、USD 120K+ API cost、55,000+ task runs**；还依赖 15 个策略 checkpoint、4 个感知模型、simulators 和实机。上述为作者披露，不是本地支出，也不按 H100 小时假换算 A100。单 A100/A30 或 Mac 不承担完整矩阵；不下载权重、不探跑、不自动重试，不以 NumPy mock 绕过成本 gate。

### 原文审读与来源

实读固定 v1 HTML §3–6、Appendix E/F 的协议/成本与关键选择描述，官方 README；不完整 PDF 只修复首页核 byline、Figure 1 和成本，不声称逐页 PDF 验证。HTML SHA256 `8dacbfd9e1e9346597d6d860ab06eb3b3e005739a5979c5b31cf02cfd60dc14b`。本次是近期代码事件引出的历史方法补录，不改写11月首发，亦未自动重开任何既有 deferred。
