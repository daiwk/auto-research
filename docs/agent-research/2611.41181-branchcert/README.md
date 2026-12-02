# BranchCert：共享已付评分的任意时刻接纳证书

[English](README-en.md)

> `component_only`，CPU L1 有限表统计机制；不提出程序、不运行模型，也不把合成结果当自我改进能力。完整模型实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Pay Once, Certify Every Round](https://arxiv.org/abs/2611.41181v1)；[固定 v1 全文](https://arxiv.org/html/2611.41181v1) |
| 公司/作者机构 | Ziming Wang：香港科技大学；Jingmin Zhu：Monash University；Yuheng He：中山大学；Qingyu Yin：新加坡国立大学；Xiuyu Li：中国人民大学，按 v1 首页 |
| 原始首次公开日期 | **2026-11-30 13:37:08 UTC**，arXiv v1；12 月 1 日公告、12 月 2 日收录不是首发日 |
| 原作者开源代码 | [ZenAlexa/pay-once-certify-every-round](https://github.com/ZenAlexa/pay-once-certify-every-round)；代码 MIT，记录 CC BY 4.0；独立实现公式，未复制上游源码 |
| 本地 Adapter / 方法键 | `adapter: null`；`branchcert`；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/agent_research/branchcert.py`；`tests/test_dec02_branchcert.py` |

## 原始论文总结

### 背景与主要改动

每轮有一个 parent 和 K 个固定候选，要在 Q 个目标上满足总分差要求。逐候选重新评 parent 会重复付款；固定样本上反复查看普通置信区间又不能任意停时。BranchCert 对同一目标共享一条均匀无放回任务顺序，parent 每格首次读取才计费，用无放回 confidence sequence 给出 ACCEPT、NONE BETTER 或预算耗尽的 UNDECIDED。+H 在读取顺序生成前冻结历史预测和合法逐格范围，用残差而非原差值下注；不要求预测准确，但要求范围包含真实差值。

```mermaid
flowchart LR
 H[已付历史冻结预测与范围] --> C[每目标共享随机任务序]
 C --> R[延迟读取候选与共享parent]
 R --> W[七种财富混合与运行中越界屏蔽]
 W --> B[与精确未读区间相交]
 B --> V[接纳 排除 或预算未决]
```

<!-- paper-figure:start -->
### 原论文关键图

[![BranchCert 原始 Figure 1：共享成本与逐次证书](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41181v1#page=2)

图片来自[原论文](https://arxiv.org/abs/2611.41181v1)，版权归原作者所有；第 2 页完整 Figure 1 和图注直接渲染，未重绘科学内容，已目视核验。[来源、裁剪与 SHA256](assets/provenance.json)。图内为作者结果，不是本地测量。
<!-- paper-figure:end -->

### 核心公式

二元差 $d_i=y_{kqi}-z_{qi}$，总差 $D_{kq}=\sum_i d_i$，门槛 $T_q=N_qb_q$。仅根据已付格，$R=\sum_{O_c}y-\sum_{O_p}z$ 的精确区间为：

$$
[R-(N-|O_p|),\ R+(N-|O_c|)].
$$

冻结预测 $p_i$ 后，$e_i=d_i-p_i$。假设整数总差为 $m\in[-N,N]$ 时，第 t 次读前残差条件均值为：

$$
\nu_t(m)=\frac{(m-S_{t-1})-(P-P_{t-1})}{N-t+1},\qquad
M_t^\pm(m)=\sum_\theta w_\theta\prod_{j\le t}[1\pm\lambda_j^{\theta,\pm}(m)(e_j-\nu_j(m))].
$$

$\theta\in\{.05,.1,.2,.3,.5,.7,.9\}$ 等权；正向下注分母为未读残差最小值到 $\nu$ 的距离、反向为 $\nu$ 到未读最大值的距离，均下限 .05。混合的是财富而非 log 财富。下界单侧水平为 $\alpha/(2K)$，上界为 $\alpha/(2Q)$；曾越过阈值的假设持续排除，不只看当前财富。统计集合与精确区间相交为空时退回精确区间，但不清除历史越界屏蔽。

每次复查所有候选：某候选所有目标下界达到门槛即可接纳；任一目标上界低于门槛则排除。选择第一个未排除候选，再读其未认证目标中 $(U-T)/N$ 最小者；候选已读半行时 flush 剩余 parent。实现每个新读 parent 格（包括普通配对前和 flush）后先复查 exact/统计界，再决定是否付费读 child，符合证书允许的自适应调度，修复了最后一个 parent 付费格已决定却误报预算未决的边界。+H 的已知 parent 预测为 $(s_i+2\bar y)/(n_i+2)-z_i$，范围 $[-z_i,1-z_i]$；未知 parent 预测 0、范围 $[-1,1]$。

### 论文离线与线上效果

固定 v1 在六条 Qwen3.5-9B 提示自改进链上报告 +H 平均读取 19.4% 表格，精确区间基线 39.9%，未出现错误判决。它认证固定任务表要求，不自动证明新分布泛化；fresh-task 结果另计。未报告生产线上 A/B。上述为作者记录，不是本地收益。

## 本地复现

### 数据协议与代码映射

`ResidualCS` 实现整数假设、七财富混合和持久越界集合；`history_prediction` 实现 Eq.3；`certify` 只经回调逐格揭示二元结果，共享任务顺序、已付缓存、first-payment、调度和预算。预付结果可信性、候选在本轮固定、历史冻结早于任务随机序和合法范围由调用者保证。核不会查看未读答案来选候选。输入预测数组会复制冻结。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.branchcert import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_branchcert.py -q
```

### 结果、负控与边界

定向测试覆盖精确区间、财富过程的枚举鞅检查、缓存不重复收费、预算未决、完整表零歧义、冻结历史与非法范围拒绝，并新增最后一个 parent 格即可判决的两项回归；尚无 K≠Q 的 wrapper 单侧分配回归，不能把原文公式审查说成该负控已执行。三个新 CPU 核共 49 项单测通过；统一冻结执行和结构化指标由批执行器单独生成，不在这里把单测称作正式复现。初次执行证据保留在本批 `attempt1/`、`attempt2/`，修复后新 freeze 重跑。仅 CPU，拒绝 CUDA/MPS；不接入 Evolve，不认证自适应编辑器的数据隔离或模型能力。

### 同主题比较与边界

[TAME](../2611.40416-tame/README.md)约束平均增益与 start/record 类别底线，保证依赖 fresh/iid 或只释放 bit 的复用条件。BranchCert 则在固定有限评分表上用均匀无放回 confidence sequence 减少读取成本；它不自行创建 TAME 的类别历史底线，TAME 的分数 gate 也不等于任意停时证书。两者保护对象、抽样与信息披露条件不能互换。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。固定 v1 六条 Qwen3.5-9B 链、每链 8 轮、每轮 27,000 格；live Granite4.2-8B 重执行及最长 12 轮、108,000 acceptance cells 的循环使用每 loop 一张 H100。作者 H200 单轮测量完整表 2,385/3,212 秒，证书路径约 1,735–2,448 秒、1,200–2,500 万输出 token，且额外评估不计入读表预算。这些是作者配置/测量，非本地计时。单 A100/A30 或 Mac 预算下不下载模型、数据记录或探跑，不自动重试。仅交独立 CPU 统计核。

### 原文审读范围

固定 v1 定义、Eq.1–4/7、Algorithm 2、统计保证及实现/成本附录、作者 README 和首页机构；非逐页审完全部证明。第 2 页原图完整核验。日期/版本、HTML/PDF SHA 和成本来源见本批 `post-primary-review.json`。本轮不是全量新增池审查，不推进水位。

### 结构化本地指标

[三 seed CPU 机制指标](metrics/component-cpu-seeds42-44.json)绑定统一冻结源码 `10f3c04cd829b4a66bb3ad41b814a99a21822757` 与原始执行。仅 L1 诊断，不是模型能力、GPU 评测或 Evolve 晋级证据；不将整批耗时误写为单组件计时。
