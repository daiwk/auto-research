# Video ICL：冻结视频模型，从上下文示例学习视觉任务

[English](README-en.md)

> 历史覆盖缺口正式补录。仅实现 CPU `l1_mechanism` 提示元数据与评测定义核，不含视频生成、任务能力或可部署选择器。完整商业 API 矩阵成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Video models are in-context learners，arXiv 2611.40122v1](https://arxiv.org/abs/2611.40122v1)；[固定 v1 全文](https://arxiv.org/html/2611.40122v1)；[作者项目](https://video-in-context-learning.github.io/) |
| 公司 / 作者机构 | Andreas Hochlehnert、Thaddäus Wiedemer、Paul Hayes、Thomas Kipf、Been Kim、Robert Geirhos；固定 v1 首页六位均 Google DeepMind，前两位共同领衔 |
| 原始首次公开日期 | arXiv v1：**2026-11-29 22:34:50 UTC**；12 月 1 日是分类公告日，PDF 页眉 2026-12-1 是排版日期，均不改写首发时间；本次 2026-12-02 为历史覆盖补录 |
| 原作者开源代码 | 固定论文与当前[项目页](https://video-in-context-learning.github.io/)未找到本方法执行代码仓库；项目展示与作者个人 GitHub 不是完整源码发布证据。不声称穷尽全球发布渠道 |
| 本地 Adapter / 稳定键 | 无完整 Adapter；`video-icl`，稳定身份 `multimodal-models:video-icl`；无 Evolve 集成 |
| 本地复现代码目录 | [multimodal_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/multimodal_models)，模块 `video_icl.py`；测试 `tests/test_video_icl.py` |

## 原始论文总结

### 背景与主要改动

论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。

§3 探索 32 种可行格式：editing / inpainting / extension / generation 四类交互，以及独立文件、空间网格或时间拼接的示例布局。零样本文字也完整写明色彩规则，非故意省略规则的弱基线。固定 720p 网格中增加示例会压缩 query 分辨率，且可能引入跨示例干扰；统一评估分辨率不消除生成时的像素预算差异。

```mermaid
flowchart LR
 T[任务文字与输入输出示例] --> G[权重不变的商业视频模型]
 Q[Query图像或视频] --> G
 G --> V[多次生成视频]
 V --> R[只取显式query时空区域]
 R --> E[任务特定评分与同query统计]
 E --> O[仅评估用GT oracle上界]
```

<!-- paper-figure:start -->
### 原论文关键图

[![Video ICL 固定 v1 Figure 1：示例与色彩任务曲线](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40122v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.40122v1#page=2)，版权归原作者所有。固定 PDF 第 2 页 Figure 1 与完整图注直接渲染、裁切并目视核对，非重绘；[来源、裁切与 SHA256](assets/provenance.json)。图中视频输出、置信区间和幂律拟合均为作者结果，不是本地 CPU 指标。
<!-- paper-figure:end -->

### 核心公式与统计合同

控制任务 Chromatic scramble v1（Eq.1）对 8-bit RGB 定义：

$$
r'=255-b,\qquad g'=g,\qquad b'=(r+128)\bmod256.
$$

Appendix E.1 另给 v2：$(r,(b+128)\bmod256,255-g)$；v3：$((g+128)\bmod256,255-r,b)$。这些确定性变换产生 target，不是模型预测。原评估 I2I 使用 OpenImages 中 50 张自然图；V2V 使用筛除未成年人片段后的 DAVIS 2017 前 50 段视频、每段前 24 帧。每个 query 的示例从其余 49 项无放回抽取，不能把 query 自身作为示例。

Appendix B/E.1 只评分 query 时空区域，去掉上下文、前缀和为满足 API 长度而重复的尾帧；所有设置用 Lanczos 降到最小共同分辨率。I2I 取生成 query 区域的最后一帧；RGB 除以 255。以不修改 query 的 no-op 误差为分母：

$$
e_{I2I}=100\frac{\operatorname{MSE}(\hat I,I)}{\operatorname{MSE}(I_{orig},I)},\qquad
e_{V2V}=\frac{100}{24}\sum_{t=1}^{24}\frac{\operatorname{MSE}(\hat I_t,I_t)}{\operatorname{MSE}(I_{orig,t},I_t)}.
$$

V2V 是**逐帧归一后平均**，不是合并帧后再求比值。no-op 为 100%，正确 target 为 0%；误差可以超过 100%。无界误差跨 query/attempt 使用 IQM（去掉两端各 25%、平均中间 50%）；有界 [0,1] 和二元误差用普通均值，不用 IQM。API 超时或安全过滤的缺失率另报，不能把缺失静默当成功。作者报告 Omni 完成率 85.3%–100%、Seedance 90.9%–100%，并检验将缺失置为 100% 后趋势不变；本地不实现隐式删除或插补。

95% 区间用 9,999 次 query-cluster bootstrap：相同 query ID 在全部 $C$ 个 shot 条件中联合重采样，保留被抽 query 的所有 attempt。令 $d_k^{(b)}=\hat y_k^{*(b)}-\hat y_k$，$\bar d^{(b)}=C^{-1}\sum_jd_j^{(b)}$，则：

$$
\tilde y_k^{*(b)}=\hat y_k+\sqrt{\frac C{C-1}}\left(d_k^{(b)}-\bar d^{(b)}\right).
$$

取调整值的 2.5/97.5 百分位；仅二元误差区间截到 [0,1]。这是消除共享 query 基线变异的条件间比较区间，不是把 attempt 当独立样本的边际区间。幂律仅拟合 $k\ge1$ 的 log2 shot 与 log2 统计量；Figure 1 的 $p$ 是 cluster-bootstrap slope 标准误得到的双侧平斜率检验，不是线上 A/B，也不是全部任务都显著。

### 论文离线与线上效果

Table 1 的 I2I 中，1-shot 在 32 种格式的 31 种优于 0-shot；4-shot 再优于 1-shot 的格式为 I2I 28/32、V2V 20/32。Figure 1B 的控制任务幂律为每翻倍 shot 误差相对变化 −5.9%、$R^2=0.86$、$p<0.001$；不能把它读成所有任务每翻倍保证下降 5.9 个百分点。

§4 在法线、深度、人体姿态、视频对象分割、迷宫、物理模拟、VBVR-Pro 和元胞自动机八类任务中比较两模型。多数任务存在优于零样本的示例设置，但深度收益较小、VBVR-Pro 到 5-shot 仍有与零样本重叠的区间，一些任务呈 U 形。VBVR-Pro 两模型采用不同的最佳交互格式，因此该部分也不是所有提示条件完全匹配的模型排名。作者明确未达到专用模型水平。Appendix D 的 Wan 2.1 三视角 continuation scoring 是另一个模型实验（197/198、99.49%、对随机 1/3 的精确双侧二项检验 $p<0.001$），不是本地组件或完整视觉 ICL 实现。未报告生产线上 A/B。

§5/Appendix F 用 GT 对多次生成做 oracle best-of-N：先按每个 query 自己的 no-op MSE 归一，再枚举大小为 $n$ 的 attempt 子集、取子集最小误差并平均，最后跨 query **用均值而非 IQM**。作者发现更多上下文可使 BoN 缩放曲线更陡，称为超可加；结论针对这些受控任务和 oracle 上界。部署仍需另建不看 GT 的 verifier。更低 oracle 误差不意味着已能找到该视频。

## 本地复现

### 数据协议与代码映射

| 本地函数 | 保留的原文定义 / 明确边界 |
| --- | --- |
| `chromatic_scramble` | 精确 v1/v2/v3 uint8 变换；不是模型 |
| `QueryRegion` / `extract_query_region` | 调用方明确给出半开时间/行/列边界；越界拒绝，不猜 shot 网格、前缀或 padding |
| `lanczos_downscale` | 明确共同宽高，仅下采样；不自动选择布局或对齐 |
| `normalized_mse` | I2I 末帧、V2V 对齐 24 帧逐帧比值；分母 0 拒绝，不自加 epsilon |
| `aggregate_errors` | 无界 IQM；原文未写非整数裁剪舍入，故本地要求展平样本数能被 4 整除；bounded/binary 任意非空样本数取均值 |
| `query_cluster_ci` | 同 query 联合重采样与 Morey 调整；每次 ragged 重采样也重新检查 IQM 整除条件；默认 9,999 次 |
| `oracle_best_of_n_bound` | 只接受每 query 至多 10 次外部 MSE，精确枚举至多 252 子集；只返回上界统计，不输出选中索引、视频或可部署策略 |

不实现商业生成器、视频解码、完整 prompt packing、数据集采样、语义评分、幂律显著性或 Wan 模型。调用方必须提供实际 query 元数据、共同分辨率与对齐结果。CPU 路径拒绝 CUDA/MPS，无需 GPU 验证；不以 RGB 变换或合成误差替代视频 ICL 能力。oracle 使用 GT 仅在隔离评估函数中，不提供给被评估 Agent/模型，不接 Evolve。

### 结果与负控

54 项单测核验色彩边界、裁切/复制、I2I 末帧、V2V 逐帧比值（教学例 62.5%，不同于合并比值 40%）、IQM 与二元均值、独立手算 Morey 分布、ragged attempt、oracle 子集与归一化顺序，以及缺失/NaN/越界/零分母/错误设备拒绝。冻结提交 `f910f6a8f3bcf2e4cd55d8a8bf8ee92f776d6695` 的 CPU seeds 42/43/44 均通过 6 项控制，三 seed 统一 runner 合计 0.0766 秒，不是视频模型时延；教学 no-op=100%、exact=0%、oracle n=4 均值=30%，缩小诊断使用 199 次 bootstrap（公共函数默认 9,999）。[三 seed L1 结构化指标](metrics/component-cpu-seeds42-44.json)与[统一原始回执](../../research-audits/video-icl-backfill/raw-cpu.json)保留冻结绑定。这些是小数组定义核控制，不是生成成功率或模型收益；不写独立组件计时，不进能力排行或 Evolve。

### 同主题比较与边界

同属 `generative-visual-task-solving` 的 [Video zero-shot](../2509.20328-video-zero-shot/README.md)在不提供输入输出示例的情况下，用闭源 Veo 生成过程完成任务；本篇研究固定权重如何利用上下文示例。[GenCeption](../2607.09024-genception/README.md)的权重后训练和 [VIPE](../2607.25537-visual-prompt-engineering/README.md)的输入编辑又是独立适配轴。此处实读 zero-shot 中英正文作主要比较；不能把四篇因都输出像素而混成同一协议。zero-shot 的 pass@10 覆盖和本篇 oracle MSE 上界都不是可部署 selector，二者也不是相同评分单位。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**，终态 `not_reproduced_high_cost`。Appendix F 的 Figure 4 即 50 query ×10 attempt ×10 正 shot =5,000 段 Omni 视频；扩展 Figure 11 每数据集约 5,500 段 Omni（约 USD 3,000）和 2,000 段 Seedance（约 USD 8,000），还有任务、格式及其他对照矩阵。Appendix A 的历史费率为 VideoArena 报 Omni USD 9.64/生成分钟、Seedance USD 40.82/分钟，作者实际 Replicate Seedance 账单 USD 58.06/分钟；实验为 2026 年 10–11 月、720p、24fps。这些不是当前报价或本地支出，不据此捏造本地 GPU 小时。

单 A100/A30 或 Mac 不承担完整 API campaign。此次付费调用、权重和数据下载、完整模型实验均为 0；仅小数组 CPU 定义核，不自动重试高成本终态、不进入能力排行或自动实施队列。

### 来源与覆盖边界

本轮实读固定 v1 首页、§2–6、Appendix A–C、D 结果/评分定义、E.1、F；未声称逐项重评所有任务的视频或全部附录实验。固定 PDF SHA256 `9449ec8956e560a15939c73659e632b3627570333e97aa0f87514c0a85edef3f`；HTML SHA256 `c00c701efabbdf8d799cf14e794b95511b335926950ff91f813728162a07d04f`。12 月 1 日捕获过身份不等于已正式收录；本轮补齐该历史覆盖缺口，不把它伪装成 12 月 2 日首发、新修订或新释码。
