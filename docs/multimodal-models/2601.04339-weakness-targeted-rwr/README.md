# Unified Text-Image Generation with Weakness-Targeted Post-Training

> **仅文献审查，未复现**。完整实验成本过高，不复现（审查 DONE）；没有本地 loss fixture、模型、指标或可执行算子。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1 日期](https://arxiv.org/abs/2601.04339v1) / [本次固定 v4 全文](https://arxiv.org/pdf/2601.04339v4) |
| 公司/作者机构 | FAIR at Meta SuperIntelligence Labs / University of Texas, Austin / University of Washington / UCLA；首作者 Jiahui Chen 属 Meta 与 UT Austin，工作在 Meta 完成 |
| 首次公开日期 | **2026-01-07 19:19:44 UTC（v1）**；本次 API 的 v4 updated 为 2026-11-25 23:29:13 UTC，不是新首发 |
| 来源日期差异 | 固定 v4 首页自带 Date: November 30, 2026；通用摘要网页仍显示 v3 缓存。不用这些值替代首发时间，公告日期未核实。 |
| 原作者开源代码 | 固定 v4、官方摘要与有界标题检索未找到可独立核实的作者方法源码仓库；BAGEL/奖励模型上游不等于本方法代码，未核到不写成确定未发布 |
| 本地 key / Adapter | `weakness-targeted-rwr` / `adapter: null` |
| 本地复现代码目录 | 无：本项仅审查，不创建 reproduction-code directory 或普通加权 loss 代理 |
| 原文指纹 | v4 PDF SHA256 `306d394489697303a6851cd5c3ec0c8ad8291021a5e55bab8193fdd08e66bd76` |

## 原始论文总结

### 背景与主要改动

固定 v4 研究 BAGEL-14B 的离线图文 reward-weighted regression（RWR）。模型先生成 reasoning，再由可学习的 `<|vision_start|>` 触发图像生成；prompt 不重新插入图像条件，只通过 reasoning 影响后续生成。这个 token 学习控制转换，但不改变发生在 `</think>` 后的时点，也不是每个去噪 step 都生成语言。

MMGW 以相对位置、物体朝向、文字、数量、结构五类失败模式构造约 3,500 个 prompts，每个自产 100 组 reasoning+image，共 357,300 个训练样本。QwenVQAScore 用 Qwen2.5-VL-7B 对图像与目标描述的匹配作奖励标签。只做一轮生成、标注与训练，并非已执行在线 RL。

```mermaid
flowchart LR
 A["人工失败样例与70B扩写prompt"] --> B["BAGEL自产reasoning与image"]
 B --> C["7B视觉judge奖励；独立奖励有效性检查"]
 C --> D["全训练集z-score与指数权重"]
 D --> E["文本CE与图像flow loss；学习image-start"]
 E --> F["隔离benchmark与模式/数据消融"]
```

### 原论文关键图

[![固定v4 Figure 2：五类 MMGW 失败样例](assets/paper-figure-01.png)](https://arxiv.org/pdf/2601.04339v4#page=4)

> 原论文 Figure 2，五个样例、prompts 与完整图注均保留。图片来自[原论文](https://arxiv.org/pdf/2601.04339v4)，版权归原作者所有；它说明作者的数据构造，不是本地生成。[来源记录](assets/provenance.json)。

### 核心公式

固定 v4 §3.1 使用全训练集奖励的 global z-score，不做 per-prompt 标准化或 clipping：

$$
z_i=(r_i-\mu_r)/\sigma_r,\qquad w_i=\exp(5z_i),\qquad
\mathcal L=\mathcal L_{CE}+0.1\mathcal L_{MSE}.
$$

两条加权路径的分母**不同**：文本为 $\sum_i w_i\ell^{CE}_i/\sum_iw_i$，图像为 $\sum_iw_i\ell^{MSE}_i/N$（按图像 token 平均）。MMGW 上平均权重 73.9、最大 262，因此 image-weighted 配置还改变有效图像 loss scale；梯度范数 clipping=1.0。不能把消融全部解释为“奖励给对了模态”，也不能将两种归一化改成同一种而仍称严格复现。

QwenVQAScore 以 $\sigma(\log p(\text{Yes.})-\log p(\text{No.}))$ 评分，但论文明确其并非完美判别器。奖励分布双峰本身不证明判别有效，需要同 prompt 内 pairwise accuracy、detector 与人类独立参考。

### 论文离线与线上效果

固定 v4 作者报告相对 multimodal baseline 的 GenEval 约 +5 个百分点、OneIG-Bench 文字渲染约九倍；dense-prompt alignment 和知识生成大体相当，不是所有任务都改善。Image-only RWR 在文字渲染与 dense prompts 上仍强于带 reasoning 的生成；reasoning 在知识类 prompts 更有用。

§3.3/Table 1 的独立参考给 QwenVQAScore 约 0.75 的同 prompt pairwise accuracy，人类 leave-one-out 为 0.944；其阈值 0.5 仍漏掉半数以上 detector 判错图。§3.1/Appendix D 的 modality-switch 对照统计上无差别，而且仅使用存活的 OCR-reward checkpoint，不是主表 checkpoint。prompt 集比较还混有奖励可学习性、语义重叠与样本权重分布差异，不能把收益只归因于 weakness targeting。未报告真实生产线上 A/B；所有数字均为原文，未本地复测。

## 本地审查与复现边界

### 审查范围与代码映射

已核固定 v4 首页机构、§3 方法、§4–5 模态与数据策略、Table 1 奖励验证、Appendix D/F 与 Table 14 成本配置，并对照官方 v1 日期。未把元数据到达时间或 PDF 自署日期当新首发。未实现编码器、自产样本、reward labeling、BAGEL 更新、图像解码或 benchmark；没有本地 metrics，不进入 Evolve。

### 同主题比较与边界

[CV-OPD](../../reproductions/2610.13264-cv-opd/README.md) 在同一学生前缀上比较正/负视觉 crop 教师，以 JSD 与 margin 训练学生依赖正确证据。本篇用单张自产图像的标量奖励同时重加权文本/图像目标。前者约束视觉证据变化下的分布关系，后者依赖奖励区分好坏样本；reward 高不等于正负证据归因正确，局部 JSD 通过也不证明高质量图像生成。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**：`full_experiment_status=not_reproduced_high_cost`，`full_experiment_review_done=true`，不自动重试。依据 §3.2/§3.3/Appendix F Table 14：BAGEL 14B、357,300 组自产图文、Llama-3-70B prompt 扩写、Qwen2.5-VL-7B 奖励标签，多模态与 image-only 多臂/数据消融；每臂 5,500 steps、每 rank 50,000 token sequence，另含生成评测。原文未给卡数或总 GPU 小时，不臆造。完整链路对单 A100/A30 或 Mac 明显过重；不下载大模型/样本、不试跑探针，也不以普通指数加权 loss 代替定义算法。
