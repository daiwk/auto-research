# Sampler Replay：重放采样器前向值，而非把训练器当目标

[English](README-en.md)

> CPU L1 autograd 核：真实 STE、外部记录 expert 路由、全词表梯度等价与 ATW。没有量化大模型或 RLVR 能力实验；完整 campaign 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Sampler Replay](https://arxiv.org/abs/2611.41862v1)；[固定 v1 全文](https://arxiv.org/html/2611.41862v1) |
| 公司/作者机构 | Milad Aghajohari、Kamran Chitsaz、Sarath Chandar、Alessandro Sordoni、Michael Noukhovitch、Aaron Courville；首页列 Mila、Université de Montréal、Polytechnique Montréal、Chandar Research Lab、Canada CIFAR AI Chair |
| 原始首次公开日期 | **2026-11-30 18:45:22 UTC**，arXiv v1；12 月 1 日公告，12 月 2 日收录 |
| 原作者开源代码 | [chandar-lab/Sampler-Replay](https://github.com/chandar-lab/Sampler-Replay)；本轮未核到项目级许可证，独立实现数学核，未复制上游源码 |
| 本地 Adapter / 方法键 | `adapter: null`；`sampler-replay`；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/post_training/sampler_replay.py`；`tests/test_dec02_sampler_replay.py` |

## 原始论文总结

### 背景与主要改动

RLVR 的 rollout sampler 常带量化、陈旧参数或不同 kernel，和可微 trainer 不完全一致。论文把 sampler 视作最终关心的模型，trainer 是其梯度代理：在 trainer 前向中替换成同一 prefix/position 的采样器隐藏状态、logits 和 expert 选择，但反向沿 trainer 图传播。只做 logits replay 是 Score Centering 的梯度特例，不是所有 replay 或 RSC 正则项的等价实现。

```mermaid
flowchart LR
 S[冻结sampler记录同prefix状态与logits] --> R[trainer前向值重放]
 T[可微trainer图] --> R
 R --> L[外部优势乘采样token logprob]
 S --> A[层最大余弦距离 ATW]
 A --> L
 L --> G[仅沿trainer Jacobian反向]
```

<!-- paper-figure:start -->
### 原论文关键图

[![Sampler Replay 原始 Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41862v1#page=2)

图片来自[原论文](https://arxiv.org/abs/2611.41862v1)，版权归原作者所有；第 2 页完整方法面板、作者曲线与图注直接渲染，已目视核验。[来源与 SHA256](assets/provenance.json)。曲线不是本地实验。
<!-- paper-figure:end -->

### 核心公式

设 trainer 值 $h_\pi$、sampler 记录 $h_\mu$，stop-gradient 为 sg：

$$
\tilde h=h_\pi+\mathrm{sg}(h_\mu-h_\pi),\qquad
L=-\frac1T\sum_t \mathrm{sg}(w_tA_t)\log\mathrm{softmax}(\tilde\ell_t)_{y_t}.
$$

数学上前向等于记录值、反向对 trainer 是恒等 Jacobian。作者文档指出 BF16 中减加可能消去有效位；本地按该语义 clone live，再在 no_grad 下 copy 记录，保持前向 bit 与原 trainer 梯度，而不是声称 float 减加总精确。

logits-only replay 与全词表 SC 的梯度相同：

$$
L_{SC}=-A[\log p_y-\sum_v q_v\log p_v],\qquad
\nabla_\ell L= A(q-e_y),\quad q=\mathrm{softmax}(\ell_\mu).
$$

两者损失数值不必相同；q、优势与 ATW 权重必须 detach。只抽一个替代 action 不能在每次有限样本上宣称精确全词表等价。ATW 使用所有记录层中的最大余弦距离：

$$
d_t=\max_l[1-\cos(h^l_{\mu,t},h^l_{\pi,t})],\qquad w_t=\max(0,1-d_t/\tau).
$$

这是论文承认的偏差/方差启发式，不是无偏保证。外部 expert 选择重放时实际执行记录 ID 对应的 expert；trainer 提供的 gate weights 保持可微。隐藏状态与 token 必须严格同 prefix、位置和层，不能把不同 rollout 记录塞入以获得表面一致。

### 论文离线与线上效果

v1 Figure 1 在 Qwen3-4B 的 Sokoban 和 DAPO、W8A8/W4A8 与 INT4 KV 条件下报告 replay 更稳定；整篇还研究权重扰动和 staleness、0.6B 至 30B 模型。曲线依任务、误差源和 ATW 阈值变化，不等于所有 mismatch 都获益。未报告生产线上 A/B；未把作者曲线写成本地测量。

## 本地复现

### 数据协议与代码映射

`replay` 做 bit-preserving 前向和 trainer-only Jacobian；`policy_loss` 对齐 token/advantages，可选全词表 SC；`trust_weights` 对齐层状态并 detach 最大层距离；`routed_experts` 实际调用记录 expert ID，对 trainer gate 反传、不给未选 expert 梯度。这里只是独立 CPU autograd 核，无 vLLM、checkpoint、量化 kernel、rollout、奖励器或多机传输。不会从缺失模型制造假的路由/隐藏状态 fixture 再声称能力成功。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.sampler_replay import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_sampler_replay.py -q
```

### 结果、负控与边界

测试包括 float32/BF16 记录 bit、恒等 Jacobian、记录无梯度、全词表 SC 梯度等价、恒定 reward 的期望零漂移、ATW detach/最大层及端点和中间权重、真实记录 expert 路由与 gate 梯度、状态shape/优势对齐与零范数拒绝。独立审查发现极端有限输入溢出和极小阈值在 dtype 中下溢；修复采用逐向量缩放后求余弦，拒绝当前 dtype 无法表示的阈值以及不可表示的 logprob/loss，新增 float32/64 极端值及阈值回归，不静默返回 NaN。三个核现共 49 项单测通过；优势 requires_grad 的显式回归及所有非法维度并未穷尽。先前证据保留 `attempt1/`、`attempt2/`，修复后新 freeze 重跑。CPU-only 拒 CUDA/MPS；无 Evolve、真实 RLVR 或模型能力主张。

### 同主题比较与边界

[Regularized Score Centering](../2611.21791-regularized-score-centering/README.md)中心化带 TIS 权重的 score，并加入单独截断的 reverse-KL 约束。Sampler Replay 直接改变前向点及隐藏层/路由，ATW 按状态差异启发式衰减。logits-only 的全词表梯度等价不包含 RSC 的 ratio、辅助采样或 KL 正则；不据此声称两完整算法相同。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。原文多模型、多扰动和三 seed，Qwen3-30B-A3B 至 800 steps；作者 `docs/replay.md` 给四张 H100 上 Qwen3-4B Sokoban 600 steps 约 24 小时。记录隐藏状态在 4096/8192 token 的单 step 约 197/387 GiB；论文约 370 GiB 对应最大 batch 256 的配置，不能合成一个通用常数。单 A100/A30 或 Mac 不承担该 campaign，不下载模型或数据、不进行量化探跑、不自动重试。CPU 核不替代带宽与端到端策略收益。

### 原文审读范围

固定 v1 §3 replay/SC/ATW 与实验和系统成本部分、作者 README/replay 文档、首页作者机构和 Figure 1；非全文每个附录表逐页复验。源 SHA 和未声明许可证限制保存在本批审计，未推进水位。

### 结构化本地指标

[三 seed CPU 机制指标](metrics/component-cpu-seeds42-44.json)绑定统一冻结源码 `10f3c04cd829b4a66bb3ad41b814a99a21822757` 与原始执行。仅 L1 诊断，不是模型能力、GPU 评测或 Evolve 晋级证据；不将整批耗时误写为单组件计时。
