# VIPE：保持任务逻辑，优化视频模型看到的图像

[English](README-en.md)

> `review_only`；继承既有 `not_reproduced_high_cost` 终态：成本过高，不复现（审查 DONE）。本次只补正式文档与教学材料，不重开实验、不实现编辑器或选择小核、不创建本地指标或 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Visual prompt engineering for video models](https://arxiv.org/abs/2607.25537v1)；[固定 v1 全文](https://arxiv.org/html/2607.25537v1)；[作者项目页](https://visual-prompt-engineering.github.io/) |
| 公司 / 作者机构 | Robert Geirhos、Yuxuan Li、Thaddäus Wiedemer、Neha Kalibhat、Zi Wang、Mani Malek、Oyvind Tafjord、Kevin Swersky、Been Kim、Priyank Jaini；固定 v1 byline 均为 Google DeepMind |
| 原始首次公开日期 | arXiv v1：2026-07-28 10:18:58 UTC；本轮为历史正式资料补录，不是 12 月新论文或新修订；未穷尽更早全渠道公开记录 |
| 原作者开源代码 | [项目页](https://visual-prompt-engineering.github.io/)可访问，并链接 VPCT 数据等资源；在固定稿和当前项目链接中未核到 VIPE 算法执行代码，不能把数据或任务项目当作算法源码 |
| 本地 Adapter / 稳定键 | `adapter: null`；`visual-prompt-engineering`；稳定身份 `multimodal-models:visual-prompt-engineering`；无 operator |
| 本地复现代码目录 | 未建立；仅本目录文献审查 |

## 原始论文总结

### 背景与主要改动

同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。

```mermaid
flowchart LR
 X[原图与任务文本] --> I[Ideator提出保留逻辑的编辑]
 I --> E[Editor生成多个图像变体]
 E --> F[可选Filter核查质量与保真]
 F --> V[视频模型生成]
 V --> R[任务Autorater评估]
 R --> A[仅ACE闭环回馈编辑探索]
 A --> I
```

<!-- paper-figure:start -->
### 原论文关键图

[![VIPE Figure 1 原始示例面板](assets/paper-figure-01.png)](https://arxiv.org/html/2607.25537v1#S1.F1)

固定 v1 Figure 1 的原始示例位图，展示球轨迹及数字排序的抽象/写实输入与生成帧，已目视核对，未经生成式修改。原 HTML Figure 1 还包含另外排版的流程元素；此位图不是整页截图，流程由上方 Mermaid 解释。图中成功/失败是作者示例，不是本地结果。图片来自[原论文](https://arxiv.org/abs/2607.25537v1)，版权归原作者所有；[来源与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式与搜索协议

§2 定义样本为图像/文本对 $(x_i,t_i)$。Ideator 从 $k$ 个参考样本及构想指令生成编辑文本；Editor 针对同一图像采样 $m$ 个候选，可选 Filter 按质量与原图保真打分：

$$
t_{edit}\sim I(X,t_{ideate}),\qquad v_{i,j}\sim E(x_i,t_{edit}),\qquad v_i^*=\arg\max_{v\in V_i}S(v,x_i).
$$

这里的 $S$ 不是读取任务 gold 答案的正确性 oracle。VPCT 人工设计写实改写使用 Nano Banana Pro，Gemini 3.1 Pro 从 $m=5$ 候选中筛选，作者另人工检查任务未被意外简化。自动 freeform 方案用 Gemini 3.1 Pro ideator、Nano Banana 2 editor 和 Gemini filter；ideator **不接收下游任务反馈**，是开环。

§4.2/Appendix E.2 的 ACE 则每次添加、移除或替换一个概念，构造编辑树并接收 autorater 回馈。树有三层，分支数为 $(6,5,3)$；每节点生成三段参考视频并取有效二元评分均值，达到任务成功阈值的节点不再展开。学习 task-specific constitution 后再探索，部分阈值按任务难度调整；不是一个通用固定阈值。单概念约束、空间保真约束、图像编辑实现和任务评分都不能被纯字符串规则替代成完整算法。

### 论文离线与线上效果

§3 的 VPCT 结果按整个数据集重复 10 次、共 1,000 样本报告 95% 区间：Veo 3.1 从 41.3% 到 59.3%，Omni Flash 从 56.3% 到 67.5%。不自然纹理的 3D 消融通常不能达到写实改写效果，支持“仅增加深度感不足”的解释；这不是对所有模型或任务的普遍因果证明。

§4 Figure 3 的实心柱是每任务/划分 20 个变体中的整体最佳变体，斜纹柱是 **逐样本 oracle 最佳选择上界**，二者不能互换。错误率降低也不是准确率相对增幅：若准确率从 20% 到 60%，错误率从 80% 到 40%，才是 50% error reduction。

§5 VPCT 中，原图 20 次视频生成的多数投票为 50.0%；已知有效 VIPE 提示的一次生成为 59.3%，VIPE 加 20 次投票为 68.0%。该比较区分“已知有效提示”和“还需搜索提示”。Appendix F 对 Maze/RushHour 只用 pass rate 作聚合潜力代理，未实现可直接多数投票的轨迹/序列聚合器。§8 人工场景一致性从抽象条件 0% 到全写实条件 59%；不能把该一致性指标当作任务正确率。

未报告生产线上 A/B。以上均为作者离线任务、模型/API 和评价协议下的结果，不是本地测量。

## 本地复现

### 数据协议与代码映射

无图像编辑、模型下载、数据集下载、视频生成、付费 API 调用、autorater、ACE 树搜索或本地分数。仅核对固定 v1、作者项目和已有成本终态；不通过合成“编辑成功”夹具冒充视频推理能力。项目中可访问数据也不等于公开了编辑/筛选/搜索的完整执行代码。

### 同主题比较与边界

已实读同属本轮 `generative-visual-task-solving` 主题的 [Video models are zero-shot learners and reasoners](../2509.20328-video-zero-shot/README.md) 中英页。零样本论文直接把任务图与文字交给固定权重视频模型，再按任务从视频提取答案；VIPE 在这个生成器之前额外引入 ideator、图像 editor 和可选 filter，ACE 还带闭环反馈。二者都可以不更新视频模型权重，但外部工具干预不是“输入输出示例纯 ICL”，也不能把 prompt 保真筛选、生成结果 oracle 覆盖与实际可部署选择混为一谈。不同模型版本、提示和评分协议下的数字不作直接排名。

### 完整实验与成本决定

旧账本批次 `20261021-google-meta-review-and-two-components` 已对精确身份 `2607.25537` 记录 `deferred`、`review_done=true`、`not_reproduced_high_cost`，并禁止自动重试。本轮正式资料补录保留该闭环，不把旧审查伪装成本轮新实验。

§4 自动 VIPE 单个实验评估 18,160 段视频；Appendix B 给当时 720p、8 秒 Veo 3.1 视频约 USD 3.20/段，五次编辑加筛选约 USD 0.40/VIPE。据此 **18,160 × 3.20 = USD 58,112** 仅为该视频部分的作者历史配置推算，编辑/filter 和其他实验另计；不是当前报价，也不是本地花费。“比重复视频采样更省钱”不等于整个 campaign 低成本。

预算只有一张 A100 或 A30，或本地 Mac；完整多模型、变体、重复和自动编辑矩阵明确超出预算。**成本过高，不复现（审查 DONE）**；不下载模型/数据、不探跑、不重开旧终态、不自动进入实施队列，也不创建用于能力排名的指标。

### 来源核对

本轮阅读固定 v1 byline、官方 submission history、§2–6/§8–9、Appendix B、E.2 搜索配置及 F，项目链接与旧账本终态；未声称穷尽所有附录、版本差分或更早公开渠道。HTML SHA256：`7941d2f1bb74be8efa0cc00a9c597a036e7274b306c7aab981bb04b48b8e0316`。旧审查指纹是其明确标注的摘要回执 SHA，不替代本轮原始 HTML 指纹。
