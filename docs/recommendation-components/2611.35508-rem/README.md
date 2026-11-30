# REM：从“看起来相似”到“规格确实相同”的视觉搜索重排

[English](README-en.md)

> `component_only` / CPU L1：AVF-IPF属性计分、受限policy与词典序融合。没有VLM、teacher、行为挖掘或生产搜索；完整实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](https://arxiv.org/abs/2611.35508v1)，固定v1；方法名REM |
| 公司 / 作者机构 | 第一作者 Qing Liu（与 Lianyu Du、Qiuyu Zhao 等贡献），Taobao & Tmall Group of Alibaba |
| 首次公开日期 | **2026-11-26 04:08:13 UTC**；本轮2026-11-30捕获，不是当天首发 |
| 原作者开源代码 | 固定v1未给专属作者代码仓；本轮未找到已独立核实的方法源码，不等同确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`rem`；`auto_research.reproductions.rem_components.diagnostic` |
| 本地复现代码目录 | `src/auto_research/reproductions/rem_components.py`；`tests/test_nov30_industrial_components.py` |

## 原始论文总结

### 背景与主要改动

200mL与250mL商品包装可能几乎一样，视觉相似并不等于SKU准确匹配。REM先用商品内容与历史搜索/筛选行为，让teacher区分“哪个属性重要”和“哪个候选值有事实支持”，再蒸馏只读内容的student；查询端VLM从检索出的闭合schema选属性。最后按意图调节AVF-IPF属性权重、视觉/属性分级的优先顺序与粒度，以个性化分数打破最细层内的平局。

```mermaid
flowchart LR
 A[商品内容与历史行为] --> B[双视角teacher]
 B --> C[只读内容student与属性schema]
 D[查询图像] --> E[检索schema约束VLM]
 C --> E
 E --> F[属性匹配AVF-IPF]
 G[离线意图policy缓存] --> H[分级词典序重排]
 F --> H
 I[视觉与个性化分数] --> H
```

<!-- paper-figure:start -->
### 原论文关键图

[![REM Figure 2：离线行为监督、在线schema预测与分级重排](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35508v1#page=3)

原文第3页 **Figure 2**，完整流程、图注均已目视核对；只裁无关正文。版权归原作者，arXiv的非独占分发许可不等于图片CC许可。[来源、坐标与指纹](assets/provenance.json)。图是作者系统，本地未复现其中LLM/VLM。
<!-- paper-figure:end -->

### 核心公式

对属性值对p，Eq.7–9按**拥有该pair的商品数**计数，不按重复字段行数：

$$
\operatorname{IPF}(p)=\log\frac{|P|+1}{N(p,P)+1},\quad
\operatorname{AVF}(p,Q)=\log\frac{|C_Q|+1}{N(p,C_Q)+1},\quad W=\operatorname{IPF}\operatorname{AVF}.
$$

Eq.10–12仅对查询与候选共有pair求和，再乘属性级 $\rho_{Q,a}$。policy为 $\pi=(\rho,o,\mathcal G)$，约束 $\rho\in[0,5]$、o为vis/attr的两种排列、两个granularity取自2/3/4/5/8。Eq.14按以下键**升序词典序**排列：

$$
\operatorname{key}(c)=(L_{o_1}(c),L_{o_2}(c),-S_{pers}(c)).
$$

tier越低越相关，个性化越高越优；后级只能重排前级已打平的候选，不是把三个分数加权求和。论文没有定义 $Q^g$ 的具体阈值，本地不凭空发明量化算法。

### 论文离线与线上效果

Table3在2500条查询上，Top1准确匹配相关性+5.54个百分点；Table4加入RAG后属性F1从82.11%到89.25%，附加P50延迟33ms。它们属于不同评测，不能当本地增益。

§4.3每实验两周、5%合格流量、同期生产对照。Table6的分级融合相对其加权求和生产baseline：CTR **+1.19%**、CVR **+1.87%**、交易数 **+2.16%**、GMV **+4.11%**；表中属性粒度实验有各自baseline，不能把所有行相加。作者报告重排比较p<.01，未给置信区间，不补造区间或本地显著性。

## 本地复现与边界

### 数据协议与代码映射

`attribute_pairs`接收显式schema键值，不猜字符串parser；每商品用set计数。`avf_ipf`执行Eq.7–9；`factor_scores`执行Eq.10–12，输入是调用方给出的query pair与商品库存，**没有真实相关性答案或候选选择oracle**。`Policy`验证边界；`hierarchical_rank`执行Eq.14。

调用方须提供已经量化的两个tier映射，整数位于[0,g)，不从测试标签选阈值。本地默认4/4只为API示例，不声称作者静态baseline采用同样粒度。完整排序键相同则保留输入顺序，是额外声明的确定性平局约定。未实现teacher、student、query VLM、检索器、intent聚类、policy候选生成/验证选择或CTR/CVR预测；没有可执行Evolve映射。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rem_components import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov30_industrial_components.py -q
```

### 结果与负控

三个教学商品中，红色是共有属性、权重为0；200mL只属于一个商品，匹配分数为 $(\log2)^2$。切换vis/attr轴顺序可改变头部，但再大的个性化分数也不能跨越更高优先级的tier。正式[三seed指标](metrics/component-cpu-seeds42-44.json)与[本轮原始记录](../../research-audits/nov30-latest/raw-cpu.json)绑定执行源；相同教学输入重复三seed不是推荐能力对照。

负控核商品级去重、无匹配/共有属性零分、rho=0、词典序与加权和的区别、两种轴顺序和全平局稳定性；拒绝缺失候选、重复ID、假pair字符串、错误tier、越界rho/granularity和非CPU调用。没有下载商品、图像或行为数据，也不把人工给定tiers当作模型理解能力。

### 完整实验与成本决定

§4.1从一年、8000+类目构造110万商品SFT实例，用Qwen3.7-Max API生成teacher目标，30B-A3B student训练5epoch；query VLM在420万pair上训练30epoch，**32张H20**，线上还用50张H20。12,000意图簇各生成8个policy并在隔离t+1日志选型，最终人工报告集不参与选择。私有数据、多阶段大模型/付费调用与生产基础设施超出单A100/A30或Mac预算。总耗时未披露，不猜GPU小时；完整实验**成本过高，不复现（审查 DONE）**，不下载、不探跑、不重试。CPU排序核不是训练链路替代品。
