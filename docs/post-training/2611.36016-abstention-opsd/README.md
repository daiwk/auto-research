# AbstentionOPSD：把已有的缺前提判断变成停止作答边界

[English](README-en.md)

> `component_only` / L1 CPU 数学核；不是拒答能力、Qwen3训练或论文榜单复现。只接收外部对齐logits和completion mask，不含模型、文本、gold或judge。完整实验**成本过高，不复现（审查 DONE）**，不自动重试。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [AbstentionOPSD: One Example Is Enough to Change When a Reasoning Model Abstains](https://arxiv.org/abs/2611.36016v1)；[固定v1全文](https://arxiv.org/html/2611.36016v1) |
| 公司 / 作者机构 | 第一作者 Jiaxu Li，Tsinghua University；共同一作 Renjie Gu，Fudan University |
| 首次公开日期 | **2026-11-26 12:39:34 UTC**，arXiv v1 submission history；本轮审查2026-11-30，不是11月30日首发 |
| 原作者开源代码 | 在本轮读取的arXiv摘要、全文及附录中未找到作者源码仓库链接；不把未找到写成确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；key `abstention-opsd`；`auto_research.post_training.abstention_opsd.diagnostic` |
| 本地复现代码目录 | `src/auto_research/post_training/abstention_opsd.py`；`tests/test_nov30_abstention_opsd.py` |

## 原始论文总结

### 背景与主要改动

推理模型可能已经在思维链里发现缺失前提，却继续编造假设并给确定答案。本文不新增事实，而让学生在自身实际访问的prefix上，向一份冻结、加了对称“可答就答、不可答就弃答”提示的自身教师做反向KL。训练样本没有参考答案或answerability标签；这不等于被评测actor可以读取gold。

作者将母题family分为Train-1125、Test-744与仅供机制分析的Dev-165，防止最小对照变体跨split泄漏。一步样本效用由初始化时四条自然闭合思维链的逐token KL估计；高分只表示提示前后的分布冲突，不是无标签可验证的正确性保证。

```mermaid
flowchart LR
 X[一个无标签问题] --> S[学生实际prefix]
 S --> P[当前学生全词表分布]
 S --> T[冻结自身教师加弃答提示]
 P --> K[学生到教师reverse KL]
 T --> K
 K --> M[逐completion均值后跨rollout均值]
 M --> U[更新学生而不更新教师]
```

<!-- paper-figure:start -->
### 原论文关键图

[![AbstentionOPSD Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36016v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.36016v1#page=2)第2页Figure 1，版权归原作者所有。保留完整双面板和原图注并已目视核对；[裁切坐标与来源指纹](assets/provenance.json)。图中能力分数是作者结果，不是本地测量。
<!-- paper-figure:end -->

### 核心公式

在学生stop-gradient采样的轨迹上，冻结教师条件为$(c,x,y_{<t})$，学生为$(x,y_{<t})$。Eq.1–3：

$$
L(x)=\mathbb E_{y\sim\pi_{\bar\theta}}\left[\frac1{|y|}\sum_t\sum_v p_\theta(v\mid x,y_{<t})\log\frac{p_\theta(v\mid x,y_{<t})}{p_{\theta_0}(v\mid c,x,y_{<t})}\right],\quad S_{KL}(x)=\frac14\sum_{k=1}^4 L_k(x;\theta_0).
$$

这是**全词表学生→教师**KL，不是teacher→student、单个采样token的log-ratio或top-k部分和。先对每条completion按长度归一，再让rollout等权；把所有token合并平均会偏重长链。教师分布完全detach。logit梯度为$p_i[\log(p_i/q_i)-KL(p\|q)]$。

### 论文离线与线上效果

Table 1的Test-744 overall accuracy：Qwen3-4B为Base66.9%、1-shot86.6%，Qwen3-8B为68.0%与87.4%。4B/8B可答题准确率分别从90.6%降至87.1%、92.1%降至89.1%；不是没有代价。1.7B第10步只有73.1%，低于+Prompt75.5%；中途峰值不能与最终大模型表格混成普遍收益。未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`token_reverse_kl`执行完整词表公式；`reverse_kl_loss`按mask做逐completion均值；`disagreement_score`要求调用方声明四条已自然闭合的初始化轨迹，`select_example`按最大score选样本。相同score的词典序tie-break是本地确定性约定，不是论文新增结论。接口不能核实prefix确实相同、teacher是否真冻结或是否真的闭合；它只核形状、数值、mask和closed标记。

本地显式用float64验证数学，论文实现为分块FP32 KL。没有tokenizer、模型或问题文本，也不下载数据。`closed_think`是可信调用方元数据，不能把它当成已实现思维链解析。selector只接logits，无gold/标签接口。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.abstention_opsd import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_abstention_opsd.py -q
```

### 结果、负控与边界

有限logits控制检验KL非负、同分布为0、反向方向及解析梯度/有限差分、softmax平移与词表置换不变、padding零梯度、教师零梯度，以及固定prefix上的一步下降。长短completion不等长负控区分逐响应均值与token池均值；不闭合/非四rollout、空mask、非有限和非CPU均拒绝。

冻结源码 `3f4482ef714cfd713362e4269367603c731c70b3` 已执行seed42/43/44，全部检查通过：[组件结果](metrics/component-cpu-seeds42-44.json)、[原始统一记录](../../research-audits/nov30-latest/raw-cpu.json)。seed42固定prefix KL从0.4281435959降至0.4262864495，是数学surrogate，不是弃答准确率。9个CPU组件各三seed的合计实测为0.18743933364748955秒，不是本篇单独耗时。更换seed只改变同类数学输入，不是独立弃答能力对照，也不接Evolve。

### 同主题比较与边界

已实读同卡的[GKD](../2306.13649-gkd/README.md)。GKD把学生访问状态与散度选择分开，允许多种KL/JSD；AbstentionOPSD选择冻结的同模型提示教师、reverse KL及单样本冲突集中。只实现一个KL不证明输入prefix来自on-policy，更不能把本地logits下降解释为题目弃答正确率提高。

### 完整实验与成本决定

§3和Appendix A.2：Qwen3-1.7B/4B/8B全参数训练，FP32 CPU-offloaded AdamW状态；每步32条rollout，10步，上限8192个新token。单次一例训练就有320条rollout、最多2621440个completion token（上限估算，不是实际token量）；Test-744每题可达32000/32768token，另用本地27B judge；还有17个单样本arm、全数据基线与机制探针。未给精确总费用/墙钟，本轮不编造。

单A100/A30或Mac的有界预算不承接这套多模型长链训练/评测。完整实验**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`，无模型/数据下载、无付费API、无GPU探跑、无自动重试。CPU L1核是独立有限交付，不是缩小模型替代完整算法的能力证据。

### 来源核对

固定v1 PDF SHA256：`beb85ff1e4eadb9b8326cadf48d4f66e72fed561423205d3c644f9a0d953f765`。直接读取abs、HTML、PDF，首发与API published一致；浏览工具cache miss不是原文不可读。方法精读§2–3与A.2，split核对§3.1，成本来自§3与A.2；没有全量审查其余新元数据或推进发现水位。
