# MobileLLM-R2：把预训练与 Agent 后训练当作一条链路

[English](README-en.md)

> `review_only`。完整实验成本过高，不复现（审查 DONE）；没有本地模型、损失夹具、能力指标或 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [MobileLLM-R2: Advancing On-Device Language Models from Reasoning to Agents](https://arxiv.org/abs/2611.39870v1)；[固定 v1 全文](https://arxiv.org/html/2611.39870v1) |
| 公司 / 作者机构 | 第一作者 Changsheng Zhao，8 位作者均 Meta AI，固定 v1 PDF 首页核实 |
| 原始首次公开日期 | 2026-11-29 16:55:26 UTC；审查 2026-12-01。模型元数据变更不改写论文首发日期 |
| 原作者开源代码 | [作者模型仓库](https://huggingface.co/facebook/MobileLLM-R2-2.5B)含 modeling/configuration 和 vLLM 插件源码，metadata revision `de2f4b43fc62e409848016ee579d19072f93ed12`、manual gated；[项目页](https://facebookresearch.github.io/MobileLLM/R2/)。未核到完整 R2 训练链源码；不能把旧 [MobileLLM](https://github.com/facebookresearch/MobileLLM) 的 R1/2024 代码当作 R2 完整发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`mobilellm-r2`；无可执行 operator |
| 本地复现代码目录 | 未建立；本目录仅文献审查，无复现代码 |

## 原始论文总结

### 背景与主要改动

小模型的 Agent 潜力不只由末端 SFT/RL 决定。本文递归选择预训练/中训练数据配比，加入跨域 bridge data 缓解能力竞争；用 sampling lift 及早期 checkpoint 的固定后训练结果拟合 readiness predictor；随后联合长推理与多轮 Agent SFT，再做教师 KL 蒸馏。教师从学生实际访问的中间状态继续至终局的 Till-End 数据仍归 SFT 的交叉熵阶段，不等同于最终 per-token KL 阶段。

```mermaid
flowchart LR
 D[候选数据混合与bridge数据] --> P[1.2T预训练]
 P --> M[两阶段中训练]
 M --> S[通用与Agent推理SFT]
 S --> K[学生rollout上的教师KL]
 P --> R[早期校准的readiness预测]
```

<!-- paper-figure:start -->
### 原论文关键图

[![MobileLLM-R2 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.39870v1#page=3)

固定 v1 第 3 页 Figure 2，保留原图及完整图注并目视核对；版权归作者，[来源指纹](assets/provenance.json)。这是作者训练链，不是本地已执行链。
图片来自[原论文](https://arxiv.org/abs/2611.39870v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

§2.5：$\Delta_{16,t}=\mathrm{pass}@16_t-\mathrm{pass}@1_t$，只是多次采样可触达的额外正确率，不是直接测量行为多样性。候选配比先在六能力类别内平均，再跨类别等权，避免题库较多的类别占更大权重。readiness 为 ridge：$\hat B_t=R(\mathbf x_t,\Delta_{16,t})$，仅用 500k steps 前 checkpoint 的后训练 BFCL 拟合，之后冻结预测后期 checkpoint；系数占比是预测关联，不是因果贡献。

§3 的最终 OPD 在学生采样 prefix 上最小化教师到学生的全词表 forward KL；模板对齐和 SFT 轨迹分布匹配是前提，不是把普通 CE 改名 OPD。

### 论文离线与线上效果

Table 9：2.5B 模型 AIME24 59.4%、LiveCodeBench 47.3%、SWE-Bench Verified 30.9%；后者比表内最强基线 Qwen3.5-2B 的 15.6% 高 15.3 个百分点。并非所有指标领先，BFCL V4 50.6% 低于 Nemotron 的 53.8%。Table 6 模板对齐后 OPD 的平均 AIME 仍只有 36.8%，加入 25% 教师改写才到 54.9%；不能只归因于 KL。未报告生产线上 A/B；M4 Max 内存测量不是手机部署效果或安全验证。

## 本地复现

### 数据协议与代码映射

只读固定论文、项目页、作者 README 和模型 metadata，未接受 gated 权重、下载 checkpoint/数据或运行代码。没有用一个 KL/回归核替代完整小模型构建。

### 同主题比较与边界

已实读 [Data Mixing Laws](../../reproductions/2403.16952-data-mixing-laws/README.md)。后者拟合域配比到损失的缩放关系；本篇把数据选择、后训练就绪度及轨迹分布串起来。readiness 的类别平均与学习权重不能混用，两个模型的回归参数也不能互换；预训练数据干预需先阻断评测污染。

### 完整实验与成本决定

§2 数据池超过 15T tokens/194 来源，一次混合约 2000 CPU-hours，候选代理训练各 50B tokens。§5/Table 11：2.49B 学生、30B 教师；预训练 1.2T tokens/600k updates、32×8 GPU，两个各 105B-token 中训练及 2.4M/8.8M/812K 后训练样本阶段用 16×8 GPU；32k 序列、最长 30k rollout。完整链与消融明显超出单 A100/A30 或 Mac 的有界预算，`not_reproduced_high_cost`，审查 DONE、不自动重试；没有估造 GPU 型号、费用或总时长。

### 来源核对

固定 v1 PDF SHA256：`2d17e6ef94dd0d449fa20166cd3832b7281a3d5494e07613046105814d76662c`。阅读 §2–5、Tables 6/7/9/11、Appendix D/E，原始日期核对 submission history；不声称对所有 checkpoint/data recipe 作独立重验。
