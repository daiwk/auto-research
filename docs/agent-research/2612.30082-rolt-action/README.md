# RoLT: Robot Learning with Text

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.30082v1) · [PDF v1](https://arxiv.org/pdf/2612.30082v1) |
| 公司或作者机构 | Zhipeng Cai · Meta |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-18 05:34:48 UTC (arXiv v1) · 2026-12-21 |
| 原作者代码 | [RoLT](https://github.com/facebookresearch/RoLT) · [`2b9abdaadc6c97acf938318ba8d22c8f689bf9b4`](https://github.com/facebookresearch/RoLT/commit/2b9abdaadc6c97acf938318ba8d22c8f689bf9b4) |
| 本地 adapter / key | `adapter: null` · `rolt-action` · CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/rolt_action.py` · `tests/test_dec26_rolt.py` |

## 原始论文总结

### 背景与主要改动

RoLT 将未来的末端执行器轨迹编码为稀疏文本指令，沿用视觉语言模型的文本输出。LIBERO 编码把夹爪变化视为必须保留的关键帧。

~~~mermaid
flowchart LR
    A["相对位姿"] --> B["夹爪分段"] --> C["时间残差拆分"] --> D["稀疏文本"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.30082v1#page=4)第 4 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§3.1 与作者 LIBERO 实现先按夹爪切换分段。按时间线性插值，将平移误差除以 25 mm、旋转向量误差除以 12.5°，六维残差的最大二范数超过 1 就递归拆分。时间记相邻差，位姿相对块起点。

### 论文离线与线上效果

表 3–4 的边执行边规划设置中，LIBERO 成功率 99.1%，RoboTwin 2.0 干净与随机场景 89.3% 和 88.4%，RoboCasa-GR1 为 61.0%。线上 A/B 未报告。

## 本地复现

encode_actions 与 decode_actions 对 12 步带转折和夹爪变化的轨迹做往返，对照仅保留端点。解码位置线性插值、旋转球面插值。简化阈值针对舍入前的线性残差，不保证解码后误差上界。未执行视觉推理和机器人控制。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.rolt_action import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `dense_steps` | 12 | 12 | 12 |
| `sparse_commands` | 3 | 3 | 3 |
| `max_position_error_mm` | 1.31128 | 1.56302 | 1.38559 |
| `endpoint_only_max_position_error_mm` | 84.8528 | 84.8528 | 84.8528 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

ReAct 在动作后读取环境反馈再决策。RoLT 先提交一段带时长的动作，执行器插值恢复稠密控制。压短描述能减少指令数，无法单独说明遇到意外时多久重新规划。

## 高成本完整实验

表 1–2 的 Qwen3.5-4B 训练使用 4–8 张 GB300，三个环境分别训练 5,000、95,000、23,516 步后还要微调并仿真，超出单卡预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
