# A Few Advantage Signs Can Make or Break On-Policy Distillation

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44503v1) · [PDF v1](https://arxiv.org/pdf/2612.44503v1) |
| 公司或作者机构 | Yanquan Chen · Nanjing University / Tsinghua University |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 08:46:58 UTC (arXiv v1) · — |
| 原作者代码 | [Signs](https://github.com/NJUNLP/Signs) · HTTP 404 |
| 本地 adapter / key | `adapter: null` · `opd-signs` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/opd_signs.py` · `tests/test_dec29_signs.py` |

## 原始论文总结

### 背景与主要改动

学生在自己生成的轨迹上学习时，两位教师可能对同一 token 给出相反的更新方向。Signs 用参考教师与学生的对数概率差定位关键位置，再检验改动这些位置的符号会产生什么影响。

~~~mermaid
flowchart LR
    A["采样学生轨迹"] --> B["按参考优势选关键位置"] --> C["翻转或处理冲突符号"] --> D["用分离的权重更新学生"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 7](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44503v1#page=7)第 7 页图 7，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

算法 1 在整批有效 token 上按未裁剪参考优势绝对值排序，默认选前 20%。探针可翻转所选位置或补集，也可只在关键且符号相反的位置屏蔽或替换方向。随机屏蔽和替换在全部符号冲突中按被测教师的正负数量分别抽样。

### 论文离线与线上效果

作者在表 1 报告了限制在关键位置内的额外对照。数学任务第 200 步，屏蔽符号冲突、随机位置和一致位置的 Macro Avg@16 分别为 50.84%、40.67% 和 32.33%。该表在关键集内匹配数量，区别于算法 1 的全体冲突对照。论文未报告线上 A/B。

## 本地复现

本地实现四种探针、两类随机对照、单位或裁剪权重、停止梯度和按有效 token 平均。CPU 小型二元语法学生重新采样并更新两次，未训练原模型。论文列出 https://github.com/NJUNLP/Signs ，2026-12-29 核验时 GitHub API 与项目页均返回 404，未能固定源码版本。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.opd_signs import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `valid_tokens` | 240 | 240 | 240 |
| `masked_tokens` | 11 | 8 | 15 |
| `student_update_norm` | 0.02386 | 0.0255661 | 0.0238371 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

Signs 比较参考与被测教师各自相对学生的优势方向，在关键冲突位置控制符号或权重。CS-OPD 观察教师候选集合的概率缺口，通过集合概率的二元散度处理负反馈。两者需要的教师信息粒度不同。

## 高成本完整实验

附录 A.2 每次训练用单机 8 张加速卡、veRL FSDP 和 vLLM。表 7 的数学实验含 51,200 条生成轨迹，表 23 的一次带屏蔽蒸馏耗时 46.66 GPU 小时，超出本地预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
