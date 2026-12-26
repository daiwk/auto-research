# CS-OPD: On-Policy Distillation with Calibrated Set Supervision

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.36722v1) · [PDF v1](https://arxiv.org/pdf/2612.36722v1) |
| 公司或作者机构 | Bingxiao Wu · National University of Defense Technology |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-21 09:06:42 UTC (arXiv v1) · 2026-12-23 |
| 原作者代码 | 截至 2026-12-26，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `cs-opd` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/cs_opd.py` · `tests/test_dec26_cs_opd.py` |

## 原始论文总结

### 背景与主要改动

负反馈只能告诉学生削弱哪个词。CS-OPD 先按照原始教师与采样学生的对数概率差分流，再让当前学生为一组支持不足的候选共同补足概率。正反馈仍走截断重要性比率。

~~~mermaid
flowchart LR
    A["负反馈"] --> B["校准候选"] --> C["缺口集合"] --> D["匹配总质量"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.36722v1#page=2)第 2 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 1–5 在教师前 K 个词与采样词的并集上，按学生与教师的对数分数标准差之比校准教师，系数截到 [0.25,4]，保留并集总质量。仅在前 K 个词中选校准概率严格大于采样学生的集合 D。冻结目标质量 P，用全词表归一的当前质量 Q 最小化 Bernoulli KL。

### 论文离线与线上效果

表 1 四个数学基准的等权平均准确率，1.7B 学生从 Vanilla OPD 的 20.31% 到 25.13%，0.6B 从 4.23% 到 18.34%。这些是 Avg 列，线上 A/B 未报告。

## 本地复现

token_loss 以双精度分别计算事件与补集的对数质量。32 维合成 logits 检查一步下降和梯度一范数等于两倍绝对质量差。response_mean 保留有效的零贡献位置。没有采集模型轨迹。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.cs_opd import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `alpha` | 1.4943 | 1.47362 | 0.841097 |
| `deficit_size` | 8 | 9 | 12 |
| `mass_gap` | 0.431169 | 0.642304 | 0.436714 |
| `kl_before` | 0.554291 | 1.03725 | 0.405816 |
| `kl_after` | 0.549378 | 1.02658 | 0.401341 |
| `gradient_identity_error` | 1.11022e-16 | 0 | 1.11022e-16 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

MOPD 在学生前缀上混合多个领域教师的分布。CS-OPD 固定教师后把监督压到一个事件上，组内概率比例仍由学生决定。判断两者差异时要分别固定教师和前缀。

## 高成本完整实验

§4、附录 A.4 的两组 Qwen3 师生训练用 4 张 80 GB A100，17,917 条 DAPO 数学提示，训练与评测上限分别为 8,192 和 31,744 token，超出单卡预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
