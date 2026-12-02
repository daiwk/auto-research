# 12月2日：有限新稿与官方释码审查

[English](../../en/research-audits/dec02-latest/README.md)

本批收录8篇，包含4个CPU L1机制组件、1个CPU L0证据接口、3篇仅资料。不是8篇今天首发：arXiv新稿、旧稿新释码、官方报告发布日期和公告日期分别核对。No Reset的先前workshop精确日期仍是明确的文献来源例外，不把11月30日arXiv首发冒称全渠道首次公开。

## 交付范围

| 论文 | 本地范围 | 不包含什么 |
| --- | --- | --- |
| [Google Scientific Dataset Curation](../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md) | 官方报告与高成本审查 | 不以自造匹配规则替代LLM抽取 |
| [Google Citation Antigravity](../../agent-research/google-deepmind-20261130-citation-antigravity/README.md) | L0：已核状态筛选、层级原文定位与逐字引用合同 | 不判断引用真伪、不实现检索或NLI |
| [Google Frozen Forecasting](../../multimodal-models/2507.13942-frozen-forecasting/README.md) | L1：外部轨迹输出的FD²、10样本和时间方差统计 | 不加载767M预测器、训练readout或测视频能力 |
| [Meta No Reset](../../post-training/2611.41417-no-reset/README.md) | 持久会话、Seq-RL与成本审查 | 不跑30B训练、容器矩阵或公式替身 |
| [BranchCert](../../agent-research/2611.41181-branchcert/README.md) | L1：共享随机前缀、首付缓存与双向mixture证书 | 不生成程序或调用模型评估 |
| [SPANNER](../../foundation-models/2611.41556-spanner/README.md) | L1：小矩阵完整不变量、精确token投影及层子空间距离 | 不下载模型库，不声称完整谱系评测 |
| [Sampler Replay](../../post-training/2611.41862-sampler-replay/README.md) | L1：真实CPU autograd STE、记录路由、ATW与score-centering | 不实现vLLM rollout/量化引擎或完整RLVR |
| [SuffiCE](../../post-training/2611.41420-suffice/README.md) | 上下文压缩方法与高成本审查 | 不用摘要相似度替代行为保持目标 |

8项完整campaign均为**成本过高，不复现（审查DONE）**，不进入自动重试/实现队列。5个CPU组件/接口的42/43/44最终诊断总耗时0.123940秒，仅合成数值与合同检查；没有checkpoint/训练数据下载、模型API或CUDA路径，因此没有新GPU回执或能力晋级。原图来自固定原文并保留来源与指纹。8对中英文、32道逐题校对四级双语问答和8项同主题deep更新同步。

独立交叉审发现并修复Sampler Replay极端有限数值/阈值溢出及BranchCert最后一个parent付费单元后的精确判决遗漏，新增14项回归；旧源码证明与初次0.153804秒诊断保留在[attempt1](attempt1/disposition.json)，中间修复记录保留在[attempt2](attempt2/disposition.json)。最终证据重新绑定新提交，不覆盖或混用旧结果。

## 来源覆盖与例外

请求窗口12月1日至2日，更新重叠边界11月27日。官方arXiv API返回HTTP403：这不是成功的空池，也不是“没有新论文”。保留失败回执、不重试或绕过；前次成功的3541身份库存不因该失败变为撤稿、排除或待实现。

九类官方公告完整解析2385个身份、3433个事件，相对前批公告新捕获2349个；事件公告均为12月1日。它们可能是新稿、cross-list或旧稿修订，**不能从公告日期推断首发日期，捕获数量也不是实现积压**。本轮仅完成上表8项有限方法与成本审查，不声称2385项全部审完。

Google/Meta核对机构byline、官方报告和仓库事件。Fuxi官方仓库仍为paper coming soon，不造论文身份或方法复现；旧仓库维护push不自动重开高成本实验。机构列表与GitHub限流等异常在各自审计中分别记录，不当成没有新稿。

[工业证据核查](industrial-primary-review.json)对Trust Matters、LAMP、MELODI、SIMPOS和BACH检查正文实验协议。模拟A/B、离线工业日志、公开数据与serving讨论不等于生产A/B；没有为了收录而改归领域。ANTIDOTE摘要可读但PDF超时，保留未核例外，不标全文审完。

**审查水位仍为2026-11-15**。下轮API成功前仍保留11月27日重叠边界，不能以本次403推进扫描边界。

## 可审计产物

[固定范围](task-scope.json) · [来源覆盖](source-coverage.json) · [API失败索引](metadata-index.json) · [公告索引](announcement-index.json) · [Google选择](google-primary-selection.json) · [Meta选择](meta-primary-selection.json) · [冻结源码](frozen-sources.json) · [CPU原始结果](raw-cpu.json) · [独立机制审查](independent-component-review.json) · [验证](verification.json) · [清理](cleanup.json)
