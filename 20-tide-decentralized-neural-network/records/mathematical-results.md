---
type: mathematical-review
status: active
tags: [tide, mathematics, review]
---

# 数学结论对照与复核边界

读表时先固定比较的对象。规范值、已经取得的证据、允许发出的调用和物理成本分属不同问题。表中列出推理所需的关键条件，完整的量词、记号和证明随各篇定义维护。每项的最后一栏也是修改定义时应重新检查的地方。

## 版本和计数

按正文中明确标为定理、引理、命题或推论的陈述计数。附录复证不重复计算，同一事实的一般版和专篇版分别列出。以下按提交固定比较基准。

| 提交 | 正典 | 局部 | 拓扑 | 数学备忘 | 合计 |
|---|---:|---:|---:|---:|---:|
| 97bd0de 治理前 | 33 | 14 | 0 | 5 | 52 |
| fb090e2 抽出共同篇 | 35 | 15 | 2 | 5 | 57 |
| 2566ccc 复审后 | 35 | 15 | 2 | 5 | 57 |
| c85126a 教材重排后 | 35 | 15 | 2 | 5 | 57 |
| 1f52b0f 客户端复核后 | 35 | 15 | 2 | 5 | 57 |
| 2026-12-29 按构造与部件重组 | 35 | 15 | 2 | 5 | 57 |

从 97bd0de 到 fb090e2，按篇、对象和结论配对，治理前 52 项都有对应。忽略空白和分页标记后，42 项的陈述文字相同。其余十项为原正时延图 1–4、9、10、12，TimedDAG 1、6 和分块 2。第二、三版之间发生文字变化的是共同 3、5，分块 2 和多通路 1。文字相同仍须追踪上游定义。新增五项为共同 5、6 的一般表述，条件内容 1 和多通路 1、2。

## 2026-12-30 弱候选被读取和发起查询的区别

再次与 1f52b0f 配对，沿下节的比较口径，57 项明示结论和原有 234 个编号公式块仍一一对应。下述修正涉及[区域评分 §7.5](../components/selection/region-scoring-learning-note.md#75-数值性质与工作量)的未编号推理。

固定有限槽、有限参数和有界编码。权重收敛且至少一项极限为正时，各实际查询的分母有统一正下界。一个权重趋零的候选在别人的加权和中贡献趋零。若它的编码在零与固定正值间交替，它自己的查询分母可以有两个不同的子序列极限。原先把所有分母都写成趋于正数，条件不足。

正极限候选的编码收敛时，它们的查询与最终分数仍收敛。[分配分析 §3.1](../components/selection/allocation-analysis-learning-note.md#31-零接收与正温度连续性)对弱候选另用控制上界或趋零总量。此处保留原分配及带权传播命题的适用域。[数值例](../examples/regional_attention_checks.py)分别检查两条子序列和正权重候选的读数。

## 2026-12-29 从旧编号查现行证明

以 1f52b0f 为对照，按[篇名迁移](history/migration-map.md#2026-12-29-从构造进入部件)和篇内顺序配对。上表的“局部”合计构造与部件，“数学备忘”沿原分类计入其他理论。57 项的种类、编号和次序均相同。只比较陈述段或陈述框，略去空白、链接地址和架构改名，57 项陈述相同。后文第一列逐项链接到现行陈述所在节。无编号项按所属篇的出现顺序区分。正时延图的旧号保留更早的 2566ccc 对照。

- TimedDAG 引理 2 改用正时延图 §3.2 的一般证明。有限图有完整发送集，各来源仍须给出覆盖下界，等于目标时刻时不能关闭。定理 3 还需全区成员关闭。正时延图命题 12 引用分块 §4.5 的固定依赖论证。两处复用都不增加无环或整窗假设。
- 带权传播的三项命题与推论留在 §6，附录 A 仍证明组合步骤。接收本身的归一化与有界性移到[接收篇 §3](../components/reception-learning-note.md#3-归一化的边界与极限)。从原始记录到有效投影、从局部极限到整网的前提未移除。
- [多通路 §4](../topologies/local-lanes.md#4-地址与扩展的代价)收紧一项未编号计数。收拢和分发的实际消息数相等需无交换、本路逐轮必发、末轮有输出且合并节点逐次上送。仅有一个目标、树高一时，末轮放弃即可使收拢数降到零。命题 1、2 的结构结论不依赖这项发送假设。

按旧篇名与式号核对 1f52b0f 的 234 个编号公式块。原带权架构式 (3)、(4) 按[接收篇 §2](../components/reception-learning-note.md#2-接收聚合)定位，其余按继承篇的原号定位。忽略空白和引用块标记，234 个块的公式相同。现行 18 篇有 241 个编号公式块。这个比较不涵盖行内定义、无编号等式和证明。

## 从复审稿到本次教材

比较 2566ccc 与 c85126a。57 项均能逐项对应。只比较陈述段或陈述框，忽略空白和分页标记，保留编号和引用，有 32 项文字相同，25 项有改动。下表覆盖全部 25 项。计数不包括证明和正文中的增补。

| 篇 | 陈述有改动的项 | 复核结果 |
|---|---|---|
| TimedDAG | 1—3 | 重定位规格、递归、纤维及候选定义。末时刻上界与实际支持分开 |
| 分块 | 2、3、4、原 4a | 明列相容完整左切面、输入封闭、精确完备性，以及重现本次调用所需的证明依赖。原 4a 改号为 5 |
| 正时延图 | 原 5—15 及 13a，共 12 项 | 编号、式号与引用随文迁移。原 9、13a 明列相容边界，原 15 明列证明依赖。原 14 的充分条件推广见下文 |
| 分配分析 | 1—4 | 从无编号改为逐项编号，更新评分条件引用 |
| 门控 Delta、SSD | 各自的引理 | 明写有界接收内容和强度，与所引用的共同架构条件对齐 |

**一个推广。** 正时延图定理 11 对每个精确且完备的契约族成立。原有的单作用后备从最早未决槽推出完备性。只登记较长的联合块时也可以适用，但须证明每个尚未完成的可达闭包都有可取调用。若第一块就缺少输入，精确性本身不能启动递归。

**两个界限。** 阶段最优性只比较同一宏作用分解、同一组足以重现调用的证明依赖和同一公开规则。换一个块、换一个关闭证明或允许同阶段读取回答，必须重算依赖。严格分层图的整窗上界另有调度假设，逐次消费就绪短前缀可以分裂整块。这些条件分别写在分块定理 3、4 和正时延图命题 12 及其后的严格分层讨论中。

**编号公式。** 十五篇教材在两个版本中各有 234 个编号公式块。按篇内出现次序配对，去掉编号、空白和引用块标记，232 个块的内容相同。分块式 (34) 只增加句点。式 (40) 重写了总结，分别列出递归正确性和整窗上界的条件。公式比较不涵盖行内定义、无编号公式或证明。

## 正典的对象、条件和论证

[共同语义](../tide-learning-note.md)的前四项由治理前正时延图同号结论迁来。第 5、6 项抽出一般证明，正时延图另查在线前提。

| 号 | 固定条件与结论 | 证明依据与边界 |
|---|---|---|
| [定理 1](../tide-learning-note.md#66-有限切面的主定理) | 全函数、局部有限注入和正时延下，每一有限切面有唯一有限记录 | 时间归纳，逐边逐端口计数。无机器时限 |
| [推论 2](../tide-learning-note.md#67-不同切面彼此相容) | 任意较早切面等于限制 | 空槽和端点状态保留，消息按发送截取 |
| [定理 3](../tide-learning-note.md#67-不同切面彼此相容) | 固定日程下外部前缀相同推出记录相同 | 同刻纤维归纳。相同载荷改时刻可破坏等式 |
| [定理 4](../tide-learning-note.md#72-事件秩) | 每一有限切面的作用图无环 | 时间与同刻作用的字典序。空间可以有环 |
| [定理 5](../tide-learning-note.md#83-从切面状态恢复) | 同规格、同完整切面和同区间输入给出同段记录及右切面 | 旧在途与新发送合取。充分性不含最小性 |
| [定理 6](../tide-learning-note.md#85-复合定理) | 相邻区间按共同边界复合 | 共享状态识别一次，旧消息不重复登记，允许空段 |

[SettleGraph](../theory/graphs/settlegraph-learning-note.md)比较位置记录和按时间展开的记录。

| 号 | 条件与结论 | 证明依据与边界 |
|---|---|---|
| [定理 1](../theory/graphs/settlegraph-learning-note.md#62-有限性与唯一性) | 严格分层且对齐时，每位置唯一结算 | 按区域拓扑序归纳，每节点至多一次 |
| [推论 2](../theory/graphs/settlegraph-learning-note.md#64-单输入与终端读出的边界实例) | 全入口有输入、非空必选、有值广播给出有值终端 | 取最高秩激活者。允许全弃时失效 |
| [定理 3](../theory/graphs/settlegraph-learning-note.md#9-整段输入与分段继续) | 任意位置边界可继续 | 绝对位置与节点、区域状态齐全，逐步复合 |
| [引理 4](../theory/graphs/settlegraph-learning-note.md#102-单位置支撑) | 每个非空纤维来自同一位置 | 沿父边加秩差，位置时刻互异 |
| [定理 5](../theory/graphs/settlegraph-learning-note.md#103-完整记录对应) | 与 TimedDAG 记录一一对应 | 用 4 填空档，位置边界无在途。统一上界可宽松 |
| [命题 6](../theory/graphs/settlegraph-learning-note.md#12-接入已有模型时的函数保持) | 实际支持上共同值聚合、发射、读出均保持且输出存在，则保持载荷 | 区域归纳。状态投影另证 |

[TimedDAG](../theory/graphs/timed-dag-region-selector-learning-note.md)要求空间无环、各端口输入有限非空、日程严格递增、输出端口集合非空。

| 号 | 条件与结论 | 证明依据与边界 |
|---|---|---|
| [定理 1](../theory/graphs/timed-dag-region-selector-learning-note.md#13-有限性与唯一性定理) | 整次记录有限唯一 | 共同 1 加追溯路径，末条消息到达也有界 |
| [引理 2](../theory/graphs/timed-dag-region-selector-learning-note.md#35-节点纤维关闭引理) | 每个来源下界严格越过目标时刻，节点纤维关闭 | 引用正时延图引理 1 的双包含证明。等号不够 |
| [定理 3](../theory/graphs/timed-dag-region-selector-learning-note.md#36-区域候选集合关闭定理) | 区域全体成员关闭则候选集不再变 | 逐成员用 2。旧历史仍须就绪 |
| [命题 4](../theory/graphs/timed-dag-region-selector-learning-note.md#47-一条顺序参考轨迹) | 存在完整合法参考轨迹 | 时间与同刻秩递增，发送后推进下界 |
| [定理 5](../theory/graphs/timed-dag-region-selector-learning-note.md#48-完整暴露的终值) | 完整合法暴露次序给出同一终值 | 限制同一规范值。任意实现仍须证明精化 |
| [定理 6](../theory/graphs/timed-dag-region-selector-learning-note.md#64-分段继续定理) | 从规范前缀切面继续等于一次算完 | 共同 5、6 和本篇 1，须留在途 |

[分块预填充](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md)按所登记的契约和证据比较。

| 号 | 条件与结论 | 证明依据与边界 |
|---|---|---|
| [命题 1](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#23-精确联合求值与精化) | 完整外部边界与精确见证允许替换 | 沿实际执行顺序归纳。支持与负信息同样必要 |
| [定理 2](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#44-最大前沿算法) | 左切面完整、输入封闭、契约精确完备则有限终止且精确 | 每轮至少确定一个新槽，精确性依赖 1 |
| [定理 3](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#45-契约相对的自适应秩) | 固定调用分解与证明依赖时阶段数等于最长链 | 阶段末公开，按秩取尽。重分块不受此下界约束 |
| [定理 4](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#63-分层推进算法) | 严格分层、整窗区域状态与节点输出见证给出整块上界 | 层间归纳。即时前缀可以分裂 |
| [定理 5](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#66-静态分量窗口算法)（原 4a） | 静态分量顺序可精确求窗，严格分层时退为 4 | 分量边界须含选择依赖，内部可仍为顺序 |

[正时延图](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md)的本表左栏采用 2566ccc 的编号。

| 原号 → 现号 | 条件与结论 | 证明依据与边界 |
|---|---|---|
| 5 → [引理 1](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#32-节点前沿与纤维关闭) | 来源覆盖到严格更晚则纤维关闭 | 按原子来源双包含 |
| 6 → [定理 2](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#32-节点前沿与纤维关闭) | 整区关闭则候选确定 | 对所有成员用原 5 |
| 7 → [引理 3](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#33-节点完成怎样推出出边封闭下界) | 已完成且消息已纳入，出边下界可加时延 | 由到达反推发送。仅算完不足 |
| 8 → [定理 4](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#34-输入已封闭的切面一定可以有限推进) | 输入已封闭可推进任意有限切面 | 从早到晚重复原 7。无全局静止保证 |
| 9 → [定理 5](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#44-从切面状态恢复) | 在线完整切面足以恢复 | 原 8 建立边界，应用共同 5 |
| 10 → [定理 6](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#46-跨过几个切面) | 相邻完整区间复合 | 共同 6，跨段反馈不改变身份 |
| 11 → [定理 7](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#61-消息强连通分量与缩点有向无环图) | 消息强连通分量缩点无环 | 环将导致分量可合并 |
| 12 → [定理 8](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#63-区域包含于消息强连通分量的条件) | 整个区域在单一消息分量内时可逐分量计算 | 缩点序与时间归纳。跨界选择会破坏独立性 |
| 13 → [命题 9](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#64-依赖完备静态图) | 加选择依赖的静态图覆盖事件依赖 | 按作用归属逐类投影 |
| 13a → [定理 10](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#65-默认静态分量的窗口调度) | 默认静态分量可精确求窗 | 分量内保留反馈，分量间用原 13 |
| 14 → [定理 11](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#731-最大前沿递归) | 封闭窗口、相容左切面与精确完备族保证前沿精确终止 | 逐阶段替换为参考记录。最早未决槽证明单作用后备足以保证完备性 |
| 15 → [命题 12](../theory/graphs/positive-delay-graph-finite-cut-learning-note.md#731-最大前沿递归) | 同一宏图上阶段数最优 | 使用分块定理 3 的固定图论证，不含替换证明的策略 |

## 构造、部件、拓扑与其他理论

原无编号陈述按正文出现次序对照。区域分析四项原在分配篇，现为分析篇命题 1—3 与推论 4。每项分别核对所选分配族和配对运行。

| 篇与项 | 条件与结论 | 证明依据与边界 |
|---|---|---|
| 条件增量 [命题 1](../constructions/conditional-contributions-learning-note.md#14-补全局部函数) | 每位置一次输出及准备、计算和消息计数 | 对齐、直接边必达。空分支仍有输出 |
| 带权传播 [命题 1](../constructions/weighted-propagation-learning-note.md#62-零消息与正温度输入) | 中性更新与零控制下可删零消息 | 比较数值投影，原始支持可能不同 |
| 带权传播 [命题 2](../constructions/weighted-propagation-learning-note.md#62-零消息与正温度输入) | 有界内容、正温极限、局部连续推出有限窗连续 | 沿时间归纳，弱输入取零投影 |
| 带权传播 [命题 3](../constructions/weighted-propagation-learning-note.md#63-局部分配极限与整网极限) | 局部控制沿输入收敛推出整网收敛 | 需含随上游变化的输入，逐点极限不够 |
| 带权传播 [推论](../constructions/weighted-propagation-learning-note.md#63-局部分配极限与整网极限) | 每次固定输入最终精确则有限窗共同精确 | 取有限次调用的共同温度界 |
| 分配分析 [命题 1](../components/selection/allocation-analysis-learning-note.md#22-指定总量的零温分配) | 指定总量、各次线性最优唯一则趋于零温解 | 紧性与唯一性，有限斜率另给精确性 |
| 分配分析 [命题 2](../components/selection/allocation-analysis-learning-note.md#24-区域阈值与单位强度硬选择) | 单位输入和严格评分条件下区域阈值硬化 | 二元可行域，带权 3 |
| 分配分析 [命题 3](../components/selection/allocation-analysis-learning-note.md#25-节点增益与固定阈值的硬化) | 单位输入、二元上限且配对硬运行满足评分条件则增益与固定阈值硬化 | 同步输入变化，逐槽归纳 |
| 分配分析 [推论 4](../components/selection/allocation-analysis-learning-note.md#25-节点增益与固定阈值的硬化) | 二次或固定幂正则充分小正温即精确 | 有限斜率与共同温度界，Shannon 不通用 |
| KV [引理](../components/memory/kv-memory-learning-note.md#7-有效状态与局部性质) | 空缓存、有界输入满足四项记忆条件 | 有效缓存投影与归一化分母 |
| 仿射 1 · [命题](../components/memory/affine-delta-learning-note.md#41-仿射复合) | 有序摘要可结合，空段为单位 | 展开复合，次序不能交换 |
| 仿射 2 · [引理](../components/memory/affine-delta-learning-note.md#5-有效状态与局部性质) | 零初态有限窗满足记忆条件 | 有限递推与零写入 |
| 短卷积 [引理](../components/memory/causal-convolution-learning-note.md#3-弱接收与固定时间) | 有界输入下弱写入影响趋零 | 有效缓存投影，时间递增 |
| 门控Delta [引理](../components/memory/gated-delta-learning-note.md#5-有效状态与组合性质) | 有限时间、有限参数、零初态及有界输入下满足记忆条件 | 卷积引理与有限步矩阵递推 |
| SSD [引理](../components/memory/ssd-learning-note.md#5-有效状态与组合性质) | 有限时间、有限参数、零初态及有界输入下满足记忆条件 | 逐步连续与零接收保持 |
| 多通路 [命题 1](../topologies/local-lanes.md#3-边时刻与可达范围) | 图严格分层、对齐且度有界 | 按端点计边，最长路径按顶点计 |
| 多通路 [命题 2](../topologies/local-lanes.md#3-边时刻与可达范围) | 位交换前若干轮影响范围逐次翻倍 | 每次翻转新位。只计结构可达 |
| 查询下界 [定理](../theory/evaluation/adaptive-routing-prefill-lower-bound.md#3-最坏情况查询轮数) | 固定查询预算和足够大地址域时最坏轮数下界 | 对抗构造，精确确定性黑盒 |
| 查询下界 [推论](../theory/evaluation/adaptive-routing-prefill-lower-bound.md#3-最坏情况查询轮数) | 指定工作预算族无一致次线性深度 | 按预算选择地址域，非任意固定模型 |
| 函数保持 1 · [命题](../theory/properties/function-preserving-growth.md#11-状态投影与一步转移) | 初态嵌入与一步交换给出任意有限序列保持 | 逐步归纳，投影以外可变化 |
| 函数保持 2 · [命题](../theory/properties/function-preserving-growth.md#3-有限-dag-的节点细化) | 用内部 DAG 局部替换后仍无环 | 分内部环和投影闭游走 |
| 函数保持 3 · [命题](../theory/properties/function-preserving-growth.md#42-保序打包与分段等价) | 选取预先可算、未选状态恒等且分支有精确块时保序打包等价 | 独立分支保留选中顺序、原时间及未选槽的合并值 |

## 未单列为定理的检查点

- 共同式 (32)、(36) 逐槽计数。时间窗固定时只有有限事件。每边每刻至多一条，跨界只计最近一个边时延内的发送，含恰好在边界到达者。载荷字节数另计。
- 对照三种 Read、两种采用、Next 和 Full 的参数。空纤维保持状态，空区域保持历史，未选候选仍有状态作用。返回零值与没有记录分开。
- 分块核对真实状态更新、缺席证据、严格层高和普通闭包。反馈链的轮数取决于可用契约。关联扫描的结合性不能代替选择历史的依赖证明。
- 分配核对乘子端点、活动集固定时的导数、弱接收、温度和并列。局部导数、约定的反向和正向函数各有自己的条件。
- [来源与读出](../theory/properties/provenance-and-readout.md)的状态商按未来观察判断。[容量与局部性](../theory/properties/capacity-and-locality.md)的计数固定观察范围，参数共享按并集计，结构路径只给可能性。实例还须回查真实端口、区域与时间绑定。

这里按数学对象组织无编号检查点，不把每个公式变形、例中等式或经验判断列为独立定理。有限算例可检出错误，普遍命题依赖正文证明。
