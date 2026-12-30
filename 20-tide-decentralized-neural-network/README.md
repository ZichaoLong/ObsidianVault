---
type: index
status: active
cssclasses: [textbook-math]
tags:
  - tide
  - mathematics
  - semantic-anchor
---

# Tide 数学教材与语义总览

给一份信号 $x$，先让它直达出口。再添一条支路，就可以把原值和加工结果加在一起。多添一种加工方法，就能在两者中选一种。把这次选择留下的份额记在出口，下一次收到零时，仍然可以读到它。

## 从四个节点开始

1. **沿图算一次。** [共同教材](tide-learning-note.md)从一条直达边画到四个节点。输入 $x=\sqrt3$，选加倍的支路就得到 $3\sqrt3$。再给它一个系数，输出变成 $6-\sqrt3$。
2. **自己构造一段。** [怎样构造一段 Tide 网络](constructions/building-a-network-learning-note.md)从希望看到的输出倒推时延和记忆，给出完整的两次计算。沿原图试换独立评分、共同查询、二次分配和私有写入。
3. **接入下一段。** 沿[两路交换图](constructions/building-a-network-learning-note.md#4-自己接第二段)试算第二段，再对照[完整实例](instances/conditional-compositions.md#5-局部用完一个门跨区再保留一份强度)。用[实例核对表](reference/model-specification.md)写自己的规格，参照[两轮程序](examples/mixed_record_checks.py)独立检查中间记录。
4. **自己说明为什么成立。** 用[图与求值理论](#正典教材)检查会不会串入别的位置、什么时候能确认缺席、怎样从中途继续。

[从第一条边开始播放](presentations/design-introduction/index.html#1.1)，或在[图集](figures/README.md#逐步展开的四节点图)按顺序取用单幅图。教材与展示共用[五张图源](figures/manual/)，克隆后即可看教材。展示从[两个上游](presentations/design-introduction/index.html#2.2)引出区域选择，再看[一拍的分工](presentations/design-introduction/index.html#3.1)、[快慢两路的汇合](presentations/design-introduction/index.html#4.2)和[从节点图到区域图](presentations/design-introduction/index.html#5.1)。图集的导出物和展示按[维护地图](../ARTIFACTS.md)构建。

## 语义

### 正典教材

[共同教材](tide-learning-note.md)定义同一套递归。后四篇分别研究结构条件和求值办法。只需设计一个小网络时，读完共同篇可以直接进入构造课。

| 想判断什么 | 从哪里开始 |
|---|---|
| 输入怎样变成完整记录，保存什么可以继续 | [共同语义 §6—8](tide-learning-note.md#6-从输入历史到有限记录) |
| 有限输入什么时候全部算完 | [TimedDAG](theory/graphs/timed-dag-region-selector-learning-note.md) 给出空间无环图上的末时刻上界和合法暴露 |
| 什么条件下可以只按输入位置计算 | [SettleGraph](theory/graphs/settlegraph-learning-note.md) 用秩差时延和日程对齐保证每节点每位置至多一次处理 |
| 如何一起计算多个时刻 | [分块求值](theory/evaluation/timed-dag-chunk-prefill-learning-note.md) 研究精确见证、完备性、阶段依赖和整窗条件 |
| 加入反馈以后怎样求有限窗口 | [PositiveDelayGraph](theory/graphs/positive-delay-graph-finite-cut-learning-note.md) 给出在线关闭、反馈进展和强连通分量的边界 |

按规格限制有 $\mathrm{SettleGraph}\subseteq\mathrm{TimedDAG}\subseteq\mathrm{PositiveDelayGraph}$。共同正时延规格允许反馈。TimedDAG 另需空间无环、各端口输入有限非空和输出端口集合非空。严格区域分层可以支持整窗求值，按位置单次结算还需时间对齐。具体记忆与评分选择不由图名决定。

### 构造和部件

[条件增量构造](constructions/conditional-contributions-learning-note.md)在固定汇合处使用系数，给出寻址、归一化、传播与计数。[持续带权构造](constructions/weighted-propagation-learning-note.md)把一套接收、写入、分配和广播规则组合起来，并证明相应的数值性质。两者都可以只用在一段。可以在同一段用二次分配决定增量，再让汇合点给另一条边发新的强度。

| 要改变哪一步 | 函数与例子 |
|---|---|
| 收到什么，保留什么 | [接收聚合](components/reception-learning-note.md)区分按来源求和、来源残差和同刻自注意力 |
| 谁保存过去 | [入口独有 KV](components/memory/kv-memory-learning-note.md#53-只在入口使用-kv)与[私有写入](constructions/building-a-network-learning-note.md#34-想让落选者记住输入) |
| 用矩阵记住过去 | [基础循环](components/memory/affine-delta-learning-note.md)给出 affine、Delta 和有序仿射复合 |
| 组合更长的记忆计算 | [固定时间短卷积](components/memory/causal-convolution-learning-note.md)为[Gated DeltaNet](components/memory/gated-delta-learning-note.md)和[SSD](components/memory/ssd-learning-note.md)提供部件 |
| 比较所需的信息从哪里来 | [节点描述与区域评分](components/selection/region-scoring-learning-note.md)分开本地报告、共同查询和候选自注意力 |
| 选多少人，给多少强度 | [区域分配](components/selection/region-allocation-learning-note.md)给出总量、阈值、节点与角色约束。[求解和分析](components/selection/allocation-analysis-learning-note.md)给出反向与极限 |
| 哪条边收到什么 | [逐边发送](components/emission-learning-note.md)区分系数消费、强度、广播和缺席 |

要顺读一套持续带权的计算，先读[带权构造 §1—5](constructions/weighted-propagation-learning-note.md)，再读[区域分配 §2](components/selection/region-allocation-learning-note.md#2-指定总量的一次分配)，最后用 [KV §5.1](components/memory/kv-memory-learning-note.md#51-从接收到输出)的同一组三个候选算到读出。带权构造 §6 的各项结论有自己的写入与控制条件。

### 替换与计量

- [来源与读出](theory/properties/provenance-and-readout.md)说明选择不同观察量时，哪些信息仍须保留。
- [函数保持的扩展](theory/properties/function-preserving-growth.md)研究新增支路、内部细化及保序打包。
- [容量、实际访问和有限通信](theory/properties/capacity-and-locality.md)分开连接、调用、唯一参数与实际消息。
- [自适应查询下界](theory/evaluation/adaptive-routing-prefill-lower-bound.md)给出特定精确黑盒模型下的轮数限制。

## 语义应用

### 具体拓扑与完整实例

topologies/ 定义节点、区域、边、端口和时间。instances/ 引用拓扑与局部函数，给定初态、参数及输入读出，形成完整模型，并推导传播与计算量。

[应用目录](instances/README.md)区分拓扑、局部组合、参数归属与教学用途；[主干候选的形成与取舍](instances/backbone-design.md)保存从参考 LH、异时输出到 HB 各分支的理由、取舍和替代方案。拓扑与局部组合相互约束，具体候选按其意图选择，已有目录不穷尽设计空间。

[三档整体参数绑定](instances/parameter-profiles.md)统一规定新 FC／HB／LH 实例的 independent、region_shared、layer_shared，覆盖 Agg、记忆、评分和 Full，含 KV 基座例外、私有状态及训练通信。它说明如何绑定原教材参数；旧教学实例继续保留自己的归属。

| 图 | 拓扑定义 | 完整绑定 |
|---|---|---|
| 全连接分层 | [每层一个区域、相邻层全连接](topologies/fully-connected-layered.md) | [KV、稠密 Attention 与混合记忆实例](instances/fully-connected-layered-weighted-message.md) |
| 原 HB-Lattice | [多区域展开收拢与稀疏邻域](topologies/hb-lattice.md) | [KV、发送规则比较与混合记忆实例](instances/hb-lattice-weighted-message.md) |
| HB 多跨度图 | [普通通路、可选 hub、三种分区与时间绑定](topologies/hb-multiscale.md) | [K／S／X 三组主绑定、共享与继续](instances/hb-multiscale-weighted-message.md) |
| HB-Exchange 位交换 | [展开、分阶段交换与收拢](topologies/hb-exchange.md) | [Settle 三种空间图的共同主绑定](instances/hb-settle-weighted-message.md) |
| LH-DAG／LH-PDG | [双侧层次、局部网格与可选反馈](topologies/lh-exploration.md) | [复用主局部候选的探索绑定](instances/lh-exploration-weighted-message.md) |

还要指定初态、参数身份、端口日程和读出，才能由拓扑与局部函数得到完整绑定。单位强度传播、输入连续性、软硬极限与联合求值分别使用各自的前提。

原有全连接与 HB-Lattice 两份实例先给出完整的 KV 基础绑定，再从小图上的两个连续输入位置展开计算：[全连接例子](instances/fully-connected-layered-weighted-message.md#2-两层图上的两次输入)展示接收、状态、选择及下一层聚合；[HB 例子](instances/hb-lattice-weighted-message.md#2-三层图上的分叉汇合与记忆)展示多区域分叉、稀疏邻域与汇合。随后分别讨论传播性质、可替换的局部绑定和计算量。

[显式残差 MoE 教学绑定](instances/explicit-residual-moe.md)另从通用 TimedDAG 直接构造：每个专家单独占节点，基线旁路与专家贡献在合并节点汇合；先无状态，再加入本地激活计数。它与上述带权 KV 实例独立，供 Transformer 到 Tide 的教学过渡使用。

## 研究与实现

| 入口 | 用途 |
|---|---|
| [接口索引](reference/semantic-interface-index.md)与[规格核对](reference/model-specification.md) | 数学对象、函数签名、调用标签和切面返回 |
| [研究意图与探索路径](memos/design/design-requirements-and-architecture.md) | 意图与机制的多对多关系、语义与应用的支撑、启发和后续探索；保留计算例子与有界通信推导 |
| [架构选择](memos/design/architecture-design-space.md)与[容量及通信](theory/properties/capacity-and-locality.md) | 三类功能、可改变的职责、参数访问和实际依赖范围 |
| [阶段回传审阅](records/reviews/2026-12-28-language-model-signals.md)与[外部参照](memos/background/conditional-computation.md) | 研究判断所依据的样本、论文和解释边界 |
| [从一条边到一张网络](presentations/design-introduction/script.md) | 从一条消息读到[逐拍程序](examples/one_tick.py)，再用同一张图说明限制通信时可能失去什么 |
| [展示材料](presentations/design-introduction/README.md) | 可逐步推进的离线 HTML、PDF、画面预览与讲者备注 |
| [教学图集](figures/README.md) | 节点与区域、P/S/U/F、带权消息与局部模块图，以及定义出处与绘图源文件 |
| [主干比较绑定与尺寸阶梯](instances/backbone-comparison.md) | FC／HB 的统一局部绑定、独立／共享、二次幂预算、合理维度及可复算规模表 |
| [主干拓扑与规模面板](explorers/backbone-atlas/README.md) | 三种 HB 空间图与窄图、完整邻接、端点矩阵、公式、时间，以及 FC／HB 主干规模筛选 |
| [主干参考构造与计数](reference/backbones/README.md) | 面板与数学核对共用的构图、潜在传播和参数形状代码 |
| [教学与数学核对程序](examples/README.md) | 各程序的覆盖范围、运行入口及与公共参考代码的关系 |
| [带权消息设计空间](memos/design/weighted-message-design.md) | 理解整体设计空间、信息与梯度依赖、候选取舍及外部证据 |
| [可选研究问题与对照](memos/training/weighted-message-research-questions.md) | 按需选择目标、比较和观测；优先级由研究者安排 |
| [条件内容对接范围](reference/conditional-interface.md) | 已有接口、分段核对与尚未实现的部分 |
| [带权消息实现核对](reference/weighted-message-implementation-checks.md) | 核对函数值、反向规则、数值边界、组合与切面继续 |
| [研究备忘](memos/README.md) | 设计分析、学习问题、数学补充与外部背景 |
| [学习资源](resources/learning-resources.md) | 按问题选读的书目和练习 |
| [数学结论对照与复核边界](records/mathematical-results.md) | 按篇查定理、引理、命题和推论的前提、证明依据及版本差异 |
| [语义版本与下游采用](records/semantic-versions-and-adoption.md) | 现有接口、绑定变化、选择和状态的兼容范围 |
| [旧内容迁移索引](records/history/migration-map.md) | 从原章节定位共同定义、各图专篇和区域分篇 |

## 维护与生成

仓库内的[研究维护技能](skills/tide-research-maintenance/SKILL.md)组织意图、机制、语义和实例变更；[数学写作技能](skills/tide-math-writing/SKILL.md)用于教材与数学正文，[展示写作技能](skills/tide-presentation-writing/SKILL.md)用于讲述、图示和展示。按任务读取相应文件，无需全局安装。具体意图与配置仍由上述设计文档、教材和实例维护。

本线的教材、图集、实例和展示之间的同步职责见[全仓维护地图](../ARTIFACTS.md#各条工作线的维护地图)。定义变化后先核对受影响的图形与展示维护源，再按组构建；构建成功不能替代语义核对。图集与展示的具体编辑方式见各自 README。
