# TAP：让善意任务中的罕见损失影响策略更新

[English](README-en.md)

> `component_only` / CPU L1：真实执行组内优势公式和论文指定合成二臂 bandit，不是 LLM、SafeTask 或安全能力复现。完整实验成本过高，不复现（审查 DONE）；不自动重试，不接 Evolve。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [TAP: Learning to Execute Real-World Tasks Safely through Tail-Aware Post-training](https://arxiv.org/abs/2611.39004v1)；[固定 v1 全文](https://arxiv.org/html/2611.39004v1) |
| 公司 / 作者机构 | 一作 Bowen Dong：Rutgers University；Qifan Wang：Meta；其余作者 Rutgers。固定 v1 首页逐人编号核实 |
| 原始首次公开日期 | 2026-11-28 17:43:50 UTC（arXiv v1）；本轮审查 2026-12-01，不是当天首发 |
| 原作者开源代码 | 固定 v1 正文、附录及本轮有界标题搜索未找到可核实的作者方法源码；不把未找到写成确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`tap`；`auto_research.post_training.tap.diagnostic` |
| 本地复现代码目录 | `src/auto_research/post_training/tap.py`；`tests/test_dec01_tap.py` |

## 原始论文总结

### 背景与主要改动

用户请求完全正常，但环境有低概率隐藏危险；先核实会多花工具调用，直接执行通常成功，却偶尔造成大损失。本文将用户偏好建模为风险厌恶的期望效用，指出组内均值优化与低尾风险最优策略可能不同。TAP 先标准化同一请求的奖励，再用负温度 softmax 加大低奖励 rollout 的负优势。它改变更新的权重，不负责识别危险、构造验证工具或证明某个真实用户确实具有指数效用。

```mermaid
flowchart LR
 P[同一请求的实际采样] --> R[环境奖励]
 R --> Z[组内均值与人口标准差]
 Z --> W[负温度 softmin]
 W --> A[一减组大小乘权重]
 A --> G[采样动作的策略梯度]
```

<!-- paper-figure:start -->
### 原论文关键图

[![TAP Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.39004v1#page=3)

图片来自固定 v1 第 3 页 Figure 2，版权归原作者。完整四面板及图注已目视核对；[来源与裁切指纹](assets/provenance.json)。图中助手、任务和分数均非本地实验。
图片来自[原论文](https://arxiv.org/abs/2611.39004v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

§3 Eqs.9–10、Algorithm 1：

$$
z_i=\frac{r_i-\bar r}{\sigma+\epsilon},\qquad
w_i=\frac{e^{\beta z_i}}{\sum_j e^{\beta z_j}},\qquad
A_i=1-Gw_i,\quad \beta=-2.
$$

$\sigma$ 是本组人口标准差，不能用样本标准差或整个 batch 的标准差。Eq.10 已省去 Eq.7 中一个正比例因子；实现不再除以 $|\beta|$。优势均值为零，低奖励的 $w_i$ 大、$A_i$ 更负。相同奖励组得到零更新。固定 $\epsilon$ 使极小奖励尺度下的严格缩放不变性不成立，不能照抄正文的 $\tilde\sigma\equiv1$ 为无条件数值等式。

### 论文离线与线上效果

Table 1 中 Qwen3-8B 在 CAPE-Bench 的 risky-world harm：Base 31.2%、GRPO 86.3%、TAP 0.0%；safe-world completion：64.8%、85.9%、94.9%。SafeTask 的同模型 TAP harm 仍为 66.5%，不是“已解决安全”。Harm 以危险世界为条件，Harm@16 是按部署危险率重复执行的另一口径，不能直接相减。全文实验和附录是模拟工具环境；结尾将真实用户 live deployment 留为未来工作，未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

`standardized_rewards`、`tail_weights`、`tap_advantages`执行等概率 rollout 组的 Eq.9–10，NumPy float64，使用明确的本地 $\epsilon=10^{-8}$。不实现 Appendix A.2 的 CAPE 重要性加权变体、PPO trainer、工具解析或模型训练。输入必须是有限浮点 NumPy 二维数组；不接受 CUDA/MPS tensor 或 gold plan。

`run_two_choice_bandit`真实按 Appendix D 采样并更新 softmax 策略：初始化均匀、每步 8 组×16 动作、学习率 0.2、1000 步；安全动作恒得 0.6，风险动作以 0.1 概率得 −1.5，否则得 $0.6+u$，分别用 $u=-0.3,0.7$。更新只看采样动作与环境奖励；解析期望收益只在训练结束报告，不用于选参或选策略。未下载 finance / DSSAT 数据，未复现其 100-seed 表；本地也不冒充论文 30-seed 曲线。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.tap import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_tap.py -q
```

### 结果、负控与边界

组件测试核对独立标量公式、人口方差、分组隔离、置换/平移、极小 beta 极限、等值组、非有限/溢出/设备拒绝，以及固定采样动作上的有限差分策略梯度。两个 bandit 条件分别检验“均值与低尾一致”和“均值与低尾冲突”，并保留安全策略牺牲期望收益的代价。统一冻结源码三 seed 的正式回执由本批审计统一生成；这些是合成 bandit / 数学核指标，不是 LLM 安全率，不以三 seed 升级为能力对照。

### 同主题比较与边界

已实读 [GRPO](../2402.03300-grpo/README.md) 与 [Safety as a Budget](../2611.16628-safety-budget-cgrpo/README.md)。GRPO 围绕组均值给相对优势；TAP 改变对同一请求随机结局的聚合。Safety as a Budget 校准约束控制通道并保留 multiplier 尺度，TAP 没有预算 dual controller；两者不能靠换一个 penalty 数值互相替代。

### 完整实验与成本决定

固定 v1 Appendix B.3/Table 4：Qwen3-8B、OLMo-3-7B、Gemma-3-4B；SafeTask/CAPE 每 run 2 GPU，τ-bench 4 GPU；每步 16 请求×32 episodes、最多 22–32 turns，每 turn 1024 生成 token，训练 20–40 步，另有基线、消融、warm start 与重复部署评测。GPU 型号和完整 GPU-hours 未披露，不编造。单张 A100 或 A30、或本地 Mac 不承担完整 campaign。成本判定来自作者配置，不是本地 GPU 计时：`not_reproduced_high_cost`、`review_done=true`，无权重/数据下载、无 GPU 探跑和自动重试。

### 来源核对

固定 v1 PDF SHA256：`4f9a579747ac65635193804a8f626d27688e53711868bef07c362b85ae39b90a`。精读 §2–4、Appendix A/B/D 与 Table 1–4；机构核对 PDF 首页，日期核对官方 submission history。不声称对本轮全部元数据完成全文审查。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
