# ADD：把区域概率校准与条件蒸馏解耦

[English](README-en.md)

> `component_only` / L1 CPU logits损失与梯度核；没有视觉编码、裁图教师、EMA或on-policy生成。完整实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Decoupled Visual On-Policy Self-Distillation](https://arxiv.org/abs/2611.40583v1)；[固定v1全文](https://arxiv.org/html/2611.40583v1) |
| 公司 / 作者机构 | Baoquan Gong、Hexu Ren、Xinrui Jiang、Bing Cao；Tianjin University、University of Electronic Science and Technology of China |
| 首次公开日期 | **2026-11-30 07:07:17 UTC**，arXiv v1；本轮2026-12-01收录 |
| 原作者开源代码 | 本轮固定v1正文与附录未找到作者源码仓库；不声称确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`add-opd`；`auto_research.post_training.adaptive_decoupled_distillation.diagnostic` |
| 本地复现代码目录 | `src/auto_research/post_training/adaptive_decoupled_distillation.py`；`tests/test_dec01_add_opd.py` |

## 原始论文总结

### 背景与主要改动

视觉自蒸馏让看局部裁图的教师监督看整图的学生，但reverse KL把区域内部的条件对齐loss乘上学生分给该区域的概率质量。学生对某区域分配质量很小时，重要的区域内差异也可能被压低；还存在通过降低外层权重而不是修正条件分布来减loss的梯度路径。

ADD保留区域质量校准，将条件对齐的外层权重换成教师/学生质量较大者，并对权重stop-gradient。它不是简单切换forward/reverse KL，也不是按最大差异token截断后重新归一；student top-K之外仍有一个真实tail质量桶。

```mermaid
flowchart LR
 S[学生prefix的整图logits] --> K[学生topK和tail]
 T[同prefix裁图教师logits] --> K
 K --> P[按teacher减student概率符号分区]
 P --> M[三区域质量reverse KL]
 P --> C[区域内conditional reverse KL]
 W[sg max teacher质量 student质量] --> C
 M --> L[质量项加lambda条件项]
 C --> L
```

<!-- paper-figure:start -->
### 原论文关键图

[![ADD原论文Figure 2](assets/paper-figure-01.png)](https://arxiv.org/html/2611.40583v1#S3.F2)

图片来自[原论文](https://arxiv.org/html/2611.40583v1#S3.F2)Figure 2，版权归原作者所有；官方HTML图片原样保存，已目视核对，[来源指纹](assets/provenance.json)。图注内容：裁图教师在学生轨迹上监督整图学生；原reverse KL的质量耦合会掩盖监督并形成降权捷径；区域min–max与固定权重分别应对这两种问题，同时保留质量校准。PDF端点读取失败，不伪称已保留PDF内嵌图注。
<!-- paper-figure:end -->

### 核心公式

在学生选出的$\mathcal C_K$中，$V^+=\{v:p_T(v)\ge p_S(v)\}$、$V^-=\{v:p_T(v)<p_S(v)\}$；平局属于正区。$w_R^a=\sum_{v\in V^R}p_a(v)$，$p_a^R(v)=p_a(v)/w_R^a$。剩余词表为tail，$\mathbf w^a=(w_+^a,w_-^a,w_{tail}^a)$。

$$
L_{ADD}=KL(\mathbf w^S\Vert\mathbf w^T)
+\lambda\sum_{R\in\{+,-\}}sg(\max(w_R^T,w_R^S))\,KL(p_S^R\Vert p_T^R).
$$

原始截断RKL的精确分解把条件项权重写成$w_R^S$；ADD不是此原loss的代数重写。max来自质量校准区间上的最坏条件损失，$sg$阻断直接改变权重的捷径。学生top-K membership、符号分区与教师都不反传；区域质量校准和学生conditional概率仍反传。空区域贡献0，不用人为epsilon改变目标。

### 论文离线与线上效果

Table 1中三种baseline在2B/4B上加ADD后六项平均准确率均改善，例如VAD-4B从78.60%到79.44%；并非每个单独benchmark都改善，HR-Bench等可下降。论文主配置$K=100$、$\lambda=0.7$，未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`add_loss`接形状、dtype相同的CPU有限logits，可覆盖单位置或多位置均值；按学生分布选top-K，教师使用同一候选集合；tail通过未选log-probabilities的logsumexp计算，避免把被截断质量丢掉。log域归一与空区域有限分支防止`logsumexp(-inf)`反传NaN。这里每个输入位置等权，不声称实现任何baseline的trajectory/position选择器。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.adaptive_decoupled_distillation import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_add_opd.py -q
```

### 结果、负控与边界

核对独立手算的top-K+tail loss、RKL分解、同分布零loss与有限零梯度、冻结教师、logit平移不变性，以及去掉权重detach后值不变而梯度改变。固定logits一步loss下降只是局部目标诊断，不是视觉准确率。与另两组件合计57项针对性测试通过；统一冻结源码指标由批次runner记录。拒CUDA、不接Evolve，不把seed42/43/44当独立视觉训练。

### 同主题比较与边界

实读同卡[AbstentionOPSD](../2611.36016-abstention-opsd/README.md)：它在学生prefix上用冻结弃答提示教师做完整词表reverse KL，逐completion等权；ADD改的是同一位置内部的质量/条件梯度结构，并保留student top-K与tail。教师信息、词表处理与reduction都不同；可组合不等于目标相同，不能拿两篇本地数学数值比较能力。

### 完整实验与成本决定

§4.1、Appendix B：Qwen3.5-2B/4B在6241对synthetic视觉QA上训练一epoch，prompt/response上限8192/1024，三种baseline及ADD成对比较，另有数学/代码任务。作者使用RTX PRO 6000 GPU服务器，EMA教师update rate0.05或冻结VAD教师；没有给出可直接迁移到单A100/A30的总耗时。本轮按模型、长序列、多臂、生成与教师打分规模判定完整campaign**成本过高，不复现（审查 DONE）**，不探跑或下载来证明昂贵，不自动重试。

### 来源核对

精读固定v1 §3、§4.1–4.2、Appendix B.1–B.2及图注；官方HTML SHA256 `8db296736dba74486bebd21111403e202a3c27a424673d229c0d31fc450dd964`。PDF传输失败已记录，方法不依赖第三方摘要；不声称全部附录或全域水位审完。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
