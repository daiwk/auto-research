# 51job 多任务后训练：小模型可以学会匹配，但线上收益不能看全局平均

[English](README-en.md)

> **review_only / deferred_high_cost**：只审查方法与生产证据，未实现 operator、训练、评分器或本地指标。完整复现**成本过高，不复现（审查 DONE）**；不进入 Evolve 或自动重试队列。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2612.04106v1](https://arxiv.org/abs/2612.04106v1)；[固定 v1 正文](https://arxiv.org/html/2612.04106v1) |
| 公司 / 作者机构 | 一作 Fuyuan Zhang；51job, Inc., Shanghai, China |
| 首次公开日期 | **2026-12-02 16:24:56 UTC**，arXiv v1 |
| 原作者开源代码 | 本轮完整正文/附录未找到该工业 pipeline 的作者代码仓库；未核实发布，不宣称确定从未开源 |
| 本地 adapter / key | adapter: null；job-person-multitask；无可执行 operator |
| 本地复现代码目录 | **未实现**；本条审查文档在 docs/recommendation-components/2612.04106-job-person-multitask/，无模型/算法代码或本地 metrics |

## 原始论文总结

### 背景与主要改动

简历筛选需一分钟内完成，广告邀请的近线全候选处理约十分钟；长 CoT 无法满足吞吐。作者以一个 Qwen3-4B 加共享 LoRA 服务 JD 维度抽取、逐维匹配和整体匹配，先 SFT cold-start，再 GSPO RL。三任务训练样本彼此独立；离线逐维评测固定经核验的正确抽取输入，不是端到端评测。线上抽取→逐维匹配确实级联，但原文没有量化上游抽取错误的传播，不能把离线分数当作该级联表现。

训练标签来自**六教师** CoT 标注、投票及部分人工复核/HR 标签；Table10 的**四个闭源独立 baseline**不是完整标签来源。Student 超过单个 baseline，不能写成超过六教师共识监督。教师 CoT 用于标签/SFT 数据，RL rollout、所有评测及部署均 no-CoT。

~~~mermaid
flowchart LR
 P[私有JD与简历及HR信号] --> T[六教师标注与复核]
 T --> S[独立三任务样本及SFT cold-start]
 S --> R[同任务batch的GSPO与课程]
 R --> D[共享4B加LoRA no-CoT部署]
 D --> A[筛选整链替代 或 仅pCVR带内重排]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![51job 原论文 Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.04106v1#page=3)的固定 v1 PDF 第3页，保留原图及完整原图注，仅裁掉周围正文，未重绘/改数字，版权归原作者所有。[来源](assets/provenance.json)。其中 4×H20 是作者训练配置，不是本地资源或执行证据。
<!-- paper-figure:end -->

### 核心公式与训练协议

GSPO 使用整序列、长度归一化 importance ratio，所有 token 共用权重：

$$
s_i(\theta)=\left(\frac{\pi_\theta(y_i\mid x)}{\pi_{\rm old}(y_i\mid x)}\right)^{1/|y_i|},\qquad
J(\theta)=\mathbb E\frac1G\sum_i\min(s_i\widehat A_i,\operatorname{clip}(s_i,1-\epsilon,1+\epsilon)\widehat A_i).
$$

每 optimization step 仅一任务，各任务 epoch 消耗量 1:1:1；同任务最多连续三步，再按剩余量切换。G=16、ε=3×10⁻⁴。RL1–3 共享相同样本 multiset，只改顺序；RL4 从第二 epoch 起按新 checkpoint 重校难度并从全池重新采样，不只是重排。难度标定 32 次输出与训练组 16 次输出是不同用途。

### 论文离线与线上效果

扩展评测规模为 4,388 / 3,587 / 4,093。原文 SFT→RL4 exact-match：抽取约 72.4→88.4%，逐维匹配约 59.8→64.1%；整体匹配约 0.64，RL 无明显提升。32B 对照没有一致显著收益，四课程每臂只有一条完整训练轨迹，不能冒称跨 seed 稳定。

§5.4 的 38,254 paired 线上样本说明增量集中于 pCVR 带；生产仅在 [0.01,0.5] 内调权，不跨带改序。八月、九月固定模型两个月分层随机 A/B，对照原重排器，实验为 LLM+原重排器：全局 HR positive-handling 差异分别 **+0.19pp (p=.28)、−0.23pp (p=.39)**，DID **−0.42pp (p=.19)**，**没有显著全局提升**。

Soft-semantic 家族相对 +7%–28%，hard-skill 家族 −8%至−24%，互相抵消。后续排除这两类、再观察约一个月的剩余流量，HR positive-handling +9.6%、negative-handling −3.0%、invitation-to-application +2.4%，均为相对变化；这是**事后定义子集、未作多重比较校正**的方向证据，不是预注册全局收益。线上收益还包含入排序权重效果，不能换算为 offline pass@1 或全部归因于分类器。

## 本地复现

### 数据协议与代码映射

仅 review-only，无执行入口、合成 scorer、外部 API、私有 JD/简历或本地结果。不会用题目答案/固定 teacher 标签夹具冒充三任务能力，不把 GSPO 公式单测宣传为工业后训练复现。

### 结果、负控与边界

未运行任何实验，不生成虚假零指标。保留抽取/逐维/整体匹配差异、32B 零/负结果、全局 A/B 无显著提升、post-hoc 子集偏差与 single-trajectory 限制。缺少 family 字段使论文分组效应无法在其离线样本上重核。

### 同主题比较与边界

实读同卡 [MMoE](../../reproductions/kdd2018-mmoe-mmoe/README.md)。MMoE 用任务专属 gate 组合共享 experts，改变参数共享结构；51job 在单个语言模型中用独立任务样本、单任务 optimization step、任务 reward 与课程调度组织后训练，并没有实现 MMoE gates。避免同 batch reward 混合不等于解决所有梯度冲突或获得正迁移，整体匹配零增益仍须保留。

### 完整实验与成本决定

Table5：4B LoRA rank32、最大长度12,288、batch32、完整组1,250步，4×NVIDIA H20 96GB；另有32B对照。四个 RL arm 各4 epochs，每epoch6,000 prompts×16rollouts，另加难度重标定。六教师云 API 最长5,000-token CoT、私有 JD/简历/HR 标签及两个月真实 A/B 都不在单 A100/A30 或 Mac 可承接的完整预算内。**成本过高，不复现（审查 DONE）**；不下载大资源、不付费、不探跑、不自动重试。

### 来源核对

固定 abs/HTML/PDF/TXT 已完整取得。PDF SHA256：2f5c1aaa1c3eb40cee3500f09af8ae9a0b00ce6b55f0fa982555fbb523310394。已读 §4.1.2、Table5、§4.5、§5.4–5.5、§6，并目视核验 Figure1；不声称在本地验证作者全部模型输出。
