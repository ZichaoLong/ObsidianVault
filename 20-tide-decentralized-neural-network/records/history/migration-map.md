---
type: migration-index
status: reference
as-of: 2026-12-29
cssclasses: [textbook-math]
tags:
  - tide
  - history
---

# 旧内容重写与追溯索引

## 2026-12-29 从构造进入部件

下表按 1f52b0f 的相对路径查找现行正文。原有未改名的[共同篇](../../tide-learning-note.md)在开篇、§3.4、§5.6、§8.6 和 §9 复用四节点。SettleGraph 的共用记号改引共同篇。详见[逐项结论及证明依据](../mathematical-results.md#2026-12-29-从旧编号查现行证明)。

| 旧路径 | 现行教材或理论 |
|---|---|
| `local-semantics/weighted-message/recurrent-memory/affine-delta-learning-note.md` | [基础循环记忆：仿射写入与 Delta 写入](../../components/memory/affine-delta-learning-note.md) |
| `local-semantics/weighted-message/recurrent-memory/causal-convolution-learning-note.md` | [固定逻辑时间上的短卷积](../../components/memory/causal-convolution-learning-note.md) |
| `local-semantics/weighted-message/recurrent-memory/gated-delta-learning-note.md` | [Gated DeltaNet 的带权局部记忆](../../components/memory/gated-delta-learning-note.md) |
| `local-semantics/weighted-message/kv-memory-learning-note.md` | [带权 KV：写入、描述与内容读取](../../components/memory/kv-memory-learning-note.md) |
| `local-semantics/weighted-message/recurrent-memory/ssd-learning-note.md` | [Mamba-2／SSD 的带权局部记忆](../../components/memory/ssd-learning-note.md) |
| `local-semantics/weighted-message/allocation-analysis-learning-note.md` | [分配的求解、导数与极限](../../components/selection/allocation-analysis-learning-note.md) |
| `local-semantics/weighted-message/region-allocation-learning-note.md` | [从候选评分到区域分配](../../components/selection/region-allocation-learning-note.md) |
| `local-semantics/weighted-message/region-scoring-learning-note.md` | [从节点描述到区域评分](../../components/selection/region-scoring-learning-note.md) |
| `local-semantics/conditional-residual/conditional-residual-learning-note.md` | [基础值必达时怎样添加条件增量](../../constructions/conditional-contributions-learning-note.md) |
| `local-semantics/weighted-message/architecture-learning-note.md` | [让强度随内容继续传播](../../constructions/weighted-propagation-learning-note.md) |
| `memos/mathematics/adaptive-routing-prefill-lower-bound.md` | [自适应路由的查询轮数下界](../../theory/evaluation/adaptive-routing-prefill-lower-bound.md) |
| `timed-dag-chunk-prefill-learning-note.md` | [TimedDAG 的分块预填充：因果状态块与最大前沿](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md) |
| `positive-delay-graph-finite-cut-learning-note.md` | [正时延图的反馈、有限切面与联合求值](../../theory/graphs/positive-delay-graph-finite-cut-learning-note.md) |
| `settlegraph-learning-note.md` | [单次结算图 SettleGraph：从一次输入到有状态序列](../../theory/graphs/settlegraph-learning-note.md) |
| `timed-dag-region-selector-learning-note.md` | [带区域选择的 TimedDAG](../../theory/graphs/timed-dag-region-selector-learning-note.md) |
| `memos/mathematics/capacity-and-locality.md` | [容量、实际访问与有限通信](../../theory/properties/capacity-and-locality.md) |
| `memos/mathematics/function-preserving-growth.md` | [函数保持生长的条件](../../theory/properties/function-preserving-growth.md) |
| `memos/mathematics/provenance-and-readout.md` | [来源、聚合与读出](../../theory/properties/provenance-and-readout.md) |

原 architecture 的 §2.1—2.5、式 (3)、(4) 按原次序转入[接收 §2](../../components/reception-learning-note.md#2-接收聚合)。式 (1)、(2) 在两处保留，用于指定数值投影和归一化。原附录 A.1 的接收论证移到[接收 §3](../../components/reception-learning-note.md#3-归一化的边界与极限)。[带权构造 §2](../../constructions/weighted-propagation-learning-note.md#2-接收聚合)的新式 (3)、(4) 是应用，引用旧公式须连篇名一起改。附录 A.1 保留固定有限槽及整网有界性步骤。

新增的[构造课](../../constructions/building-a-network-learning-note.md)、[逐边发送](../../components/emission-learning-note.md)和[实例核对表](../../reference/model-specification.md)串起同一张图的几次替换。更早的路径和冻结版本按当时的提交查阅。

## 2026-12-28 专篇重排

以 2566ccc 为旧版。TimedDAG 原 §6–13 顺序移到 §1–8，联合投影在 §7.4。正时延图原 §3 的环和快照分在 §1–2，原 §5 的在线推进移到 §3，§6–7 的继续合在 §4，§8–10 的调度、分量、联合求值依次移到 §5–7。专篇公式各自从 1 起，旧公式按正文出现顺序一一对应。编号命题与变化见[数学结论对照](../mathematical-results.md)。

## 2026-12-28 共同定义与各图的专有结论

| 原位置 | 当前维护入口 |
|---|---|
| TimedDAG §1--5，正时延图 §1 | [共同教材 §1--5](../../tide-learning-note.md) 的类型、边、端口、描述、控制与状态 |
| TimedDAG §6.3--6.4、§10.1--10.5，正时延图 §2、§4 | 共同教材 §6--7 的切面递归、相容性、四类作用与事件图。TimedDAG §7.4 保留联合记录投影 |
| TimedDAG §11，正时延图 §6--7 | 共同教材 §8 的在途界、恢复与二段复合。在线完成和封闭证书见正时延图 §3–4 |
| 原有定理编号与公式引用 | 专篇保留专有编号，标有“共同式”的编号指共同教材。旧实验的冻结版本仍按原提交读取 |

## 2026-12-28 带权选择的分篇

区域教材现分篇编号，原 §1--2、§4--5 在[分配篇](../../components/selection/region-allocation-learning-note.md)，原公式 6--16 改为 1--11。§3.1—3.8 依次成为[评分篇](../../components/selection/region-scoring-learning-note.md) §1—8，原公式 1--5 保持。§6--8、附录 A 与 S 归[分析篇](../../components/selection/allocation-analysis-learning-note.md) §1—3 及同名附录，原公式 17--23 改为 1--7。配置含义和各项证明条件保持。

## 2026-11-16 研究意图与语义应用

将跨层研究缘由与具体候选记录分开维护，入口按语义与语义应用组织。四份正典和全部局部教材保持；这次整理说明意图、语义支撑、拓扑和局部组合的关系，不新增数学条件。

| 原位置或职责 | 当前维护入口 |
|---|---|
| `memos/design/design-requirements-and-architecture.md` 的总体需求说明 | 同路径的[研究意图与探索路径](../../memos/design/design-requirements-and-architecture.md)，保留两次计算与可达范围推导 |
| `memos/design/hb-and-lh.md` | [instances/backbone-design.md](../../instances/backbone-design.md)，主干候选的形成、取舍与替代选择 |
| 拓扑、局部组合与参数绑定的分散入口 | [instances/README.md](../../instances/README.md)，语义应用的阅读路线 |

局部机制、脑科学与物理启发继续位于 memos/design/；memos 按研究文档用途组织，其内容可以跨越语义与应用。面板、生成报表和展示同步引用，生成物仍由维护源重建。

## 2026-11-15 局部教材与三档参数绑定

整理前版本为 [636d755](https://github.com/ZichaoLong/ObsidianVault/commit/636d755)。角色分配合入原区域教材，参数归属说明迁到实例层，原局部函数继续按绑定使用。

| 原位置 | 当前维护入口 |
|---|---|
| `local-semantics/weighted-message/role-bounded-allocation.md` | [区域教材 §4.1.5](../../components/selection/region-allocation-learning-note.md#415-带角色上下界的二次分配)，求解与导数在分析篇 §1.5，连续性在 §3.3，配置在 S.4 |
| `local-semantics/weighted-message/parameter-profiles.md` | [instances/parameter-profiles.md](../../instances/parameter-profiles.md)，三档整体参数绑定 |

旧 shared 对应 layer_shared，原计数保持；新增 region_shared 按实际区域拆分共享组。既有 MoE 教学实例与展示维持原位置和内容。

## 2026-11-15 主干面板与参考计算

整理前版本为 [85dccd9](https://github.com/ZichaoLong/ObsidianVault/commit/85dccd9)。本次调整目录职责和当前引用，四份正典、连接规则、置换种子、配置标识、参数计数与时间绑定保持。

| 原位置 | 当前维护入口 |
|---|---|
| `explorers/hb-timed/` | [主干拓扑与规模面板](../../explorers/backbone-atlas/README.md)，包含三类 HB 的图与时间、FC／HB 规模筛选 |
| 旧面板的 `topology.py` | [reference/backbones/multiscale.py](../../reference/backbones/multiscale.py) |
| 旧面板的 `settle_topology.py` | [reference/backbones/settle_graphs.py](../../reference/backbones/settle_graphs.py) |
| 旧面板的 `capacity.py` | [公共计数](../../reference/backbones/capacity.py)与[面板报表输出](../../explorers/backbone-atlas/capacity_reports.py)分离 |
| `memos/design/hb-timed-and-lh.md` | [主干候选的形成与取舍](../../instances/backbone-design.md) |
| `topologies/hb-settle-exchange.md` | [HB-Exchange 位交换图](../../topologies/hb-exchange.md)，继续采用原 Settle 时间绑定 |
| `presentations/design-introduction-script.md` | [展示目录内的讲述脚本](../../presentations/design-introduction/script.md) |

构建组由 `hb-topology-atlas` 改为 `backbone-atlas`，CI 名称同步。旧机器的忽略产物不会随 Git 迁移，按[升级说明](../../explorers/backbone-atlas/README.md#从旧目录升级)将旧目录移至仓库外保存，再重建新组；仓库内不保留第二套展示源。历史提交身份与核验快照仍按原版本解释。

## 较早的整理背景

2026-09-14 的整理将 20-tide 定位为数学教材与语义上游；下表记录 2026-09-20 的非正典目录整理及 2026-10-20 的后续归属。内容对应按主题追溯。整理前完整版本可从提交 **133d638** 追溯；更早一次大整合前的材料见 **d27819f**。

例如在仓库根目录执行：

~~~bash
git show 133d638:20-tide-decentralized-neural-network/tide-mathematical-foundations.md
~~~

## 内容去向

| 原文件／部分 | 现行落点 |
|---|---|
| README、current-mainline 核心定位与学习路线 | [TIDE：数学教材与语义总览](../../README.md)、[数学符号与函数对应索引](../../reference/semantic-interface-index.md) |
| 旧数学基础中的图、事件与切面定义 | 正典教材；不保留第二套核心定义 |
| transition、状态嵌入、生长与节点细化 | [函数保持生长的条件](../../theory/properties/function-preserving-growth.md) |
| kernel 分块、scan 与有限组合 | 图级条件见 [正典分块预填充教材](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md)；旧局部推导从 Git 历史追溯 |
| owner、数值依赖与读出归因 | [来源、聚合与读出](../../theory/properties/provenance-and-readout.md) |
| 自适应路由下界 | [自适应路由的查询轮数下界](../../theory/evaluation/adaptive-routing-prefill-lower-bound.md) |
| selector、记忆、恢复与负载 | [带权消息架构的设计空间与取舍](../../memos/design/weighted-message-design.md) |
| 训练困难、可归因比较与诊断 | [稀疏路由的学习风险与诊断](../../memos/training/sparse-routing-risks-and-diagnostics.md) |
| 执行能力、成本与物理映射 | 当前实现、设备映射和 profiling 由独立实验仓库维护；旧稿从 Git 历史追溯 |
| LH 早期实现与语义设计来源 | [LH 实现与早期语义设计](lh-design-origins.md)，不作为当前能力声明 |
| 脑科学调查与数字模型启发 | [人脑信号传播调查](../../memos/background/neuroscience-survey.md)、[脑科学启发的模型问题](../../memos/design/neuroscience-inspired-model-questions.md) |
| 编译器与 dataflow | [编译器与 dataflow 的相关概念](../../memos/background/compiler-and-dataflow.md) |
| 统计力学与信息动力学 | [路由统计与物理类比](../../memos/design/routing-statistics-and-physical-analogies.md) |
| SCC 旧迁移索引、学习路线 | [按问题选读的学习资源](../../resources/learning-resources.md) |

## 退出的规则

- 旧文“唯一正式入口”“七份核心职责文件”等权威声明退出。
- 空输入时保存坐标自动逐时更新、从非候选中激活等旧规则不沿用。时间衰减重写为统一逻辑时间上的有效状态解码，不产生自主激活。
- 零时延不再列为研究候选；解释正时延为何重要的反例仍可用于教学。
- Full 结果回写未进入核心；边界说明见 [[../../theory/graphs/timed-dag-region-selector-learning-note#84-让完整输出改变后续状态或选择|TimedDAG §8.4]]。
- region 隐含共同读写 KV／SSM 的处方删除；参数共享与明确 owner 的普通消息机制保留。
- 任意 DAG 分区收缩仍是 DAG 的泛化删除；合法分块必须检查真实跨块依赖。
- “stateful 但无负载历史就是 token-local”、全项目强制生长阶梯、已完成语义仍称待定义等表述删除。
- 旧单位时延窗口边界、显式 allocator 与固定 phase 只按原受限范围追溯，不覆盖一般正时延教材。

旧架构图、toy 代码与运行时计划不再作为当前目录内容；需要追溯时使用 Git 历史。当前正时延图的教学参考程序由[实现核对文档](../../reference/weighted-message-implementation-checks.md)定位。

书籍目录保持为本地阅读资源，不纳入本次数学语义提交；不根据文件名判断或删除 PDF。

## 2026-10-20 路径与内容归属

本次整理前版本为 [2e196c1](https://github.com/ZichaoLong/ObsidianVault/commit/2e196c1)。四份正典教材逐字保持。

| 原路径或内容 | 当前落点 |
|---|---|
| `weighted-kv-hb-lattice-example.md` | [HB-Lattice 实例](../../instances/hb-lattice-weighted-message.md)，图与时间构造可组合不同记忆 |
| `weighted-kv-implementation-checks.md` | [带权消息实现核对](../../reference/weighted-message-implementation-checks.md)，覆盖整条局部支线 |
| `memos/architecture/selector-and-memory.md` | [带权消息设计总览](../../memos/design/weighted-message-design.md)，整体候选与依赖分析 |
| `memos/learning-systems/weighted-kv-experiment-plan.md` | [可选研究问题](../../memos/training/weighted-message-research-questions.md)，按需问题与对照 |
| `semantics-anchor.md` 的共同定义汇总 | [接口索引](../../reference/semantic-interface-index.md)；原路径当时保留为入口，现已删除 |
| KV 与循环教材的整网性质 | [共同架构 §6](../../constructions/weighted-propagation-learning-note.md#6-数值性质的组合)及附录 A；两种记忆各证局部条件 |
| 版本页的详细修订表 | [文档修订记录](document-revisions.md) |

前次整理保留 KV 与分层实例的正文路径；下节记录随后完成的目录分层。历史章节号按对应提交解释。

早期学习书目见 `133d638:20-tide-decentralized-neural-network/appendices/tide-directed-learning-roadmap.md`。

## 2026-10-20 目录分层与拓扑拆分

整理前版本为 [e4f1cda](https://github.com/ZichaoLong/ObsidianVault/commit/e4f1cda)。四份正典逐字保持。局部函数、拓扑、完整实例、检索核对和版本记录分别归入对应目录；设计问题与外部文献分开归类。

| 原正文路径 | 现行正文路径 |
|---|---|
| local-architecture-learning-note.md | [local-semantics/weighted-message/architecture-learning-note.md](../../constructions/weighted-propagation-learning-note.md) |
| region-allocation-learning-note.md | [local-semantics/weighted-message/region-allocation-learning-note.md](../../components/selection/region-allocation-learning-note.md) |
| weighted-kv-sparse-activation-example.md | [local-semantics/weighted-message/kv-memory-learning-note.md](../../components/memory/kv-memory-learning-note.md) |
| recurrent-memory-learning-note.md | [local-semantics/weighted-message/recurrent-memory/affine-delta-learning-note.md](../../components/memory/affine-delta-learning-note.md) |
| weighted-kv-layered-example.md | [instances/fully-connected-layered-weighted-message.md](../../instances/fully-connected-layered-weighted-message.md) |
| hb-lattice-example.md | [instances/hb-lattice-weighted-message.md](../../instances/hb-lattice-weighted-message.md) |
| semantic-interface-index.md | [reference/semantic-interface-index.md](../../reference/semantic-interface-index.md) |
| local-architecture-implementation-checks.md | [reference/weighted-message-implementation-checks.md](../../reference/weighted-message-implementation-checks.md) |
| semantic-versions.md | [records/semantic-versions-and-adoption.md](../semantic-versions-and-adoption.md) |
| memos/history/document-revisions.md | [records/history/document-revisions.md](document-revisions.md) |
| memos/history/migration-map.md | [records/history/migration-map.md](migration-map.md) |
| memos/history/lh-history.md | [records/history/lh-design-origins.md](lh-design-origins.md) |
| memos/architecture/local-architecture-design.md | [memos/design/weighted-message-design.md](../../memos/design/weighted-message-design.md) |
| memos/learning-systems/local-architecture-research-questions.md | [memos/training/weighted-message-research-questions.md](../../memos/training/weighted-message-research-questions.md) |
| memos/learning-systems/learning-risks-and-diagnostics.md | [memos/training/sparse-routing-risks-and-diagnostics.md](../../memos/training/sparse-routing-risks-and-diagnostics.md) |
| memos/background/neuroscience-model-ideas.md | [memos/design/neuroscience-inspired-model-questions.md](../../memos/design/neuroscience-inspired-model-questions.md) |
| memos/background/statistical-mechanics.md | [memos/design/routing-statistics-and-physical-analogies.md](../../memos/design/routing-statistics-and-physical-analogies.md) |

[全连接分层拓扑](../../topologies/fully-connected-layered.md)与 [HB-Lattice 拓扑](../../topologies/hb-lattice.md)分别接收两份原实例中的节点、区域、边、端口与时间定义。位置编码、记忆配置、输入强度、传播和实际工作量保留在完整实例中。两篇实例的混合记忆绑定移到 §3，联合求值及成本覆盖各自声明的 KV 与循环模块。

该次整理曾为正典引用保留根目录的 `weighted-kv-sparse-activation-example.md`、`weighted-kv-layered-example.md` 与 `semantics-anchor.md`，并保留数学备忘和教学程序的正典链接。随后按下节清除向下引用和转向入口。

## 2026-10-20 移除转向入口

以 [e6f5513](https://github.com/ZichaoLong/ObsidianVault/commit/e6f5513) 为基线，四份正典清除对局部语义、实例、索引、备忘和程序的引用，数学内容保持。三个旧入口直接删除：

| 已删除入口 | 当前正文 |
|---|---|
| `semantics-anchor.md` | [数学符号与函数对应索引](../../reference/semantic-interface-index.md) |
| `weighted-kv-sparse-activation-example.md` | [带权 KV 教材](../../components/memory/kv-memory-learning-note.md) |
| `weighted-kv-layered-example.md` | [全连接分层的带权消息实例](../../instances/fully-connected-layered-weighted-message.md) |

仓库内入口已直接引用上表正文。外部旧链接按表迁移；正典的逐篇改动和引用引入时间见[修订记录](document-revisions.md#2026-10-20定义顺序与正典引用边界)。

## 2026-10-20 循环记忆候选归类

整理前版本为 [254c870](https://github.com/ZichaoLong/ObsidianVault/commit/254c870)。下表路径均相对于 local-semantics/weighted-message/；原位置不保留转向页。

| 原路径 | 现行教材 |
|---|---|
| `recurrent-memory-learning-note.md` | [recurrent-memory/affine-delta-learning-note.md](../../components/memory/affine-delta-learning-note.md) |
| `gated-delta-memory-learning-note.md` | [recurrent-memory/gated-delta-learning-note.md](../../components/memory/gated-delta-learning-note.md) |
| `ssd-memory-learning-note.md` | [recurrent-memory/ssd-learning-note.md](../../components/memory/ssd-learning-note.md) |
| `causal-convolution-learning-note.md` | [recurrent-memory/causal-convolution-learning-note.md](../../components/memory/causal-convolution-learning-note.md) |

本次目录整理及共同推导的正文调整见[修订记录](document-revisions.md#2026-10-20循环记忆目录与共同推导)。

## 背景与补充推导的来源

以下材料的早期正文可从 Git `133d638` 追溯。现行文档保留各自声明的论证或文献范围；目录整理不构成新的外部研究核验。

| 材料 | 早期来源 |
|---|---|
| 函数保持生长 | `tide-mathematical-foundations.md` 第五部分；`tide-model-architecture-and-training.md` 第一部分 |
| 来源、聚合与读出 | `tide-mathematical-foundations.md` 第一部分 §2、§3.6 与第三部分 |
| 编译器与 dataflow | `tide-background-history-and-references.md` 第一部分 |
| 人脑信号传播调查 | 同上第二部分，文献范围为 2026-07-22 |
| 脑科学启发的模型问题 | 架构旧文第三部分 §14 |
| 路由统计与物理类比 | `tide-statistical-mechanics-and-information-dynamics.md` |
