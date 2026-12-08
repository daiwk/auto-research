# 2026-12-08 论文扫描与 CPU 组件

本轮优先核对 Google DeepMind 的新公告论文、Meta 的新报告和作者公开仓库，并补入上轮已核生产对照的 Shopee 论文。固定四篇，交付四个 CPU L1 组件、双语说明与原图、16 道双语问答和四项同主题深读。

| 论文 | 首发及公告 | 本地执行 |
| --- | --- | --- |
| [Google DeepMind AI Agents Can Self-Govern](../../agent-research/2612.07908-peer-governance/README.md) | 12 月 4 日首发，12 月 7 日公告 | 固定陪审团离线票数、期限和资格核算 |
| [Shopee 工业重排序](../../recommendation-components/2612.04447-shopee-odt/README.md) | 12 月 2 日首发，12 月 4 日公告 | ODT 缓存上下文注意力和单选条目 KV 追加 |
| [ReActOPSD](../../post-training/2612.07712-react-opsd/README.md) | 12 月 4 日首发，12 月 7 日公告 | 已校验提示的路由及固定 token 蒸馏损失与导数 |
| [函数坐标终点预测](../../foundation-models/2612.07984-function-coordinate-forecast/README.md) | 12 月 4 日首发，12 月 7 日公告 | CLR、基于困惑度的权重和剩余位移转移 |

## 来源覆盖

11 月 27 日重叠起点保持不变。12 类官方公告和近期列表均解析完整，近期视图为滚动五个公告日期。两视图合计 **5,241 个公告身份**。两组 Atom 分页到达终点，合计 **6,097 个身份**，较上轮新增捕获 949 个，81 个共有身份的题名或时间字段有变化。最新公告为 12 月 7 日，Atom 最新观察首发为 12 月 6 日 15:27:53 UTC。请求为 lastUpdatedDate，返回标题回显 submittedDate，旧稿修订覆盖仍未验证。本轮不推进 2026-11-15 审查水位。[来源回执](source-coverage.json) · [Atom 身份索引](metadata-index.json)

Shopee 正文披露一周、六地区 PDP 生产对照、各地区的订单和 GMV 指标，另有独立的菲律宾 ODT 开关测试。全方案的区域收益与局部注意力核分开解释。其他 Meta 与 Google 线索按当前证据归档。完整实验均成本过高，不复现（审查 DONE）。[Google 来源审查](google-primary-review.json) · [Meta 和工业来源审查](meta-primary-review.json) · [固定范围和成本决定](task-scope.json)

## 执行证据

[源码证明](frozen-sources.json)绑定 `e8f9acf11cf17be0ba7f9444bae1facaa2ed36e1` 的 8 个执行文件。[CPU 原始结果](raw-cpu.json)记录四个组件各运行种子 42、43、44，计时区间合计 0.063 秒。仅使用小型合成输入。独立复核发现常数极端 logits 的中心化中间值会溢出，已补回归并重新冻结实测。[两次执行记录](execution-attempts.json)保留早期结果。没有模型或训练数据下载、模型 API、GPU、训练、线上部署或 Evolve 晋级。
