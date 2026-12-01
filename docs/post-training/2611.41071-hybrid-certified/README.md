# HybridCertified：把胜者偏差用于保守升级检验

[English](README-en.md)

> `component_only` / L1 CPU 精确统计核；另有作者冻结correctness数组的确定性重放。没有新训练或模型采样，不把重放冒充独立多seed能力实验。完整模型campaign**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection](https://arxiv.org/abs/2611.41071v1)；[固定v1全文](https://arxiv.org/html/2611.41071v1) |
| 公司 / 作者机构 | Qianyi Chen、Bo Li；Tsinghua University，School of Economics and Management |
| 首次公开日期 | **2026-11-30 12:42:24 UTC**，arXiv v1；本轮2026-12-01收录 |
| 原作者开源代码 | [作者仓库](https://github.com/Cqyiiii/when-winner-curse-protects)公开；README明确尚未选择research-code license，本地独立按公式实现，不复制代码，不提交其数组 |
| 本地 Adapter / 稳定键 | `adapter: null`；`hybrid-certified`；`auto_research.post_training.hybrid_certified.diagnostic` |
| 本地复现代码目录 | `src/auto_research/post_training/hybrid_certified.py`；`tests/test_dec01_hybrid_certified.py` |

## 原始论文总结

### 背景与主要改动

验证集选出的最佳parent分数偏乐观，但升级检验看的是child减parent，因此parent乐观在差值中取负。论文并未仅凭平均偏差声称安全，而在预分配child、iid评估行、相同二元得分选parent和固定最小index平局等条件下，证明复用面板的精确单侧McNemar仍控制false upgrade。行内不同候选可任意相关；跨行iid不能删掉。

复用一个已知parent结果只需再评分child，fresh pair则需要两次评分。completion certificate在所有未读结果都不能改变最终判决时提前停，不把固定终点检验换成反复显著性测试。

```mermaid
flowchart LR
 S[仅用S的parent分数选胜者] --> C[预先固定的child]
 S --> H[复用行每项补一次child评分]
 C --> H
 F[独立fresh pair每项两次评分] --> H
 H --> B[精确二项尾概率]
 B --> E[所有completion判决相同才提前停]
 E --> D[部署child或保留parent]
```

<!-- paper-figure:start -->
### 原论文关键图

[![HybridCertified原论文Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41071v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.41071v1#page=2)第2页Figure 1，版权归原作者所有。完整图和原图注已目视核对；[来源指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

设修复数$b=\#(P=0,C=1)$、退化数$c=\#(P=1,C=0)$：

$$
p(b,c)=2^{-(b+c)}\sum_{r=b}^{b+c}\binom{b+c}{r},\quad p(0,0)=1,\quad A=\mathbf1[p\le1/20].
$$

未读复用parent=0/1分别为$u_0,u_1$，未读fresh pair为$f$。可达极值为$p_{min}=p(b+u_0+f,c)$、$p_{max}=p(b,c+u_1+f)$。$p_{max}\le\alpha$才提前接纳，$p_{min}>\alpha$才提前拒绝。否则继续；fresh pair是不可拆的两次调用原子。

若用同一面板挑child，原保证不成立。Appendix A.8给出19项三类型反例：false-upgrade精确概率$20531654/387420489>0.05$。本地测试保留反例，不把exact p-value误写成任意自适应安全。

### 论文离线与线上效果

两项prospective主预算下，Hybrid相对NoUpdate的部署准确率增益为Banking77 **5.37pp**、SIGMORPHON **4.51pp**；与calibrated Fresh的差异未建立准确率优越性或等价性。每cohort平均少读96.1与45.5次endpoint是冻结顺序的虚拟重放，不是GPU训练/墙钟节省。未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`exact_tail`用整数与`Fraction`计算完整二项尾，不用normal、mid-p或浮点近似做判决。`audit`通过lazy callback只读实际查询的child/fresh结果；固定S→F次序、固定horizon与cutoff。`completion`独立于概率分布保证路径级判决不变；selected-winner概率保证另需论文假设，API不能认证实际数据来源。

### 作者事实数组的确定性重放

作者固定commit `8c2600e1326d7c21b6d30bcae66e1f932deb4020` 的两份npz总计103106字节，仅缓存在本批cache，不提交。Banking77 SHA256 `f034d719a618dabfddb50569487afbf42adb6c04bb14522581b8e0f81eb73ffe`；SIGMORPHON `8d13a1523a2e5683061fac7bcf43fe36cfb24f4cc4494c37ea746fdd127ac907`。仓库未声明research-code/data许可；没有看到显式禁止此事实重放的条款，不推定开放再分发权。

独立实现完成304项Hybrid判决及相应304项FreshExact核对，均匹配作者actions，且每条completion与全终点相同。冻结源码`1c2b8e99`的[正式重放记录](../../research-audits/dec01-latest/hybrid-public-outcomes.json)实测4.984147秒；初次5.2142秒记录保留在cache，不替代正式source-bound回执。主预算Banking77接纳22/48、平均省96.1458333次；SIGMORPHON接纳27/64、平均省45.453125次。parent仅用S选，所有部署决定冻结后才读取T计算5.37109375pp与4.512786865pp。不同预算是描述性重放，不在test上选最优预算；没有实现或冒认FreshUnconditional校准。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.hybrid_certified import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_hybrid_certified.py -q
```

### 结果、负控与边界

有限穷举验证completion极值、lazy不读未查询值、原子调用成本、无discordance拒绝、各discordance数的条件null size，并保留自适应child反例。固定数组是已有观测的统计复算，不是新模型泛化；0个独立训练seed。与另两组件合计57项针对性测试通过，统一冻结运行由root runner记录。不接Evolve，不接受CUDA。

### 同主题比较与边界

实读[Certified Selective Automation](../../agent-research/2609.34320-certified-selective-eval/README.md)：它按任务簇bootstrap估计自动判断区域的错误上界；本篇对iid二元parent/child的升级null做精确条件检验。cluster bootstrap与精确McNemar的样本单位、目标和依赖假设不同；不能将本篇iid保证移植到相关任务簇。

### 完整实验与成本决定

Appendix B.4两项主研究共336次parent训练、112次child训练、44288 optimizer steps、630784个physical endpoint evaluations；另有历史与35B-A3B机制实验。作者release不含全部模型、原始文本/回答或端到端重训pipeline。完整新采样campaign**成本过高，不复现（审查 DONE）**，不下载checkpoint、不启动GPU、不自动重试；103KB冻结事实CPU重放是另一个已完成的有界范围。

### 来源核对

精读v1 §§2–3、A.8、B.4、作者README与目录，直接查看原图。官方全文HTML指纹见本批`post-primary-review.json`；未声称全量论文水位审完。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
