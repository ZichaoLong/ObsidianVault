---
type: repository-guide
status: active
tags: [tide, examples]
---

# Tide 教学与数学核对程序

各程序只用 Python 标准库，在仓库根目录执行 `python3 20-tide-decentralized-neural-network/examples/<文件名>`。有限算例仅核对数学定义和图结构。

| 程序 | 核对范围 |
|---|---|
| [one_tick.py](one_tick.py) | [从图写成程序](../presentations/design-introduction/README.md#一拍是怎样算出来的)。把一拍的接收、选择、记忆与输出写在一个函数里。示范在途消息、暂停和只改出口的提前读出。局部函数与类型复用参考代码，逐拍核对切面与端口值 |
| [four_node_checks.py](four_node_checks.py) | [共同教材 §5.6](../tide-learning-note.md#56-将开篇的计算写成局部函数)与[构造课](../constructions/building-a-network-learning-note.md)的四节点图。核对两个上游、轮流选择、落选写入、评分、份额、直达时延、反馈、分配与入口 KV。在 120 个短序列上分别比较按到达时刻重排的赢家与输出，以及仅入选时累加的状态与合批发送。用独立按位置递归核对两种载荷与三种记忆选择的 750 组三步输入 |
| [conditional_composition_checks.py](conditional_composition_checks.py) | [共同教材 §8.6](../tide-learning-note.md#86-手算一次中断)的在途消息与切面、前缀和、支路更新、归一化导数、[带权架构 §1.2](../constructions/weighted-propagation-learning-note.md#12-三个节点连续接收两次)的连续读数。[条件内容](../instances/conditional-compositions.md)的标量递归与正时延图按位置比较，覆盖四入口历史的 125 组三步输入、平局、缺席、私有写入和通路交换 |
| [chunk_contract_checks.py](chunk_contract_checks.py) | 反馈、选择与分段继续，极大不交族的边界，1,100 张有序 DAG 上联合与分开调用的最少阶段数 |
| [positive_delay_graph_reference.py](positive_delay_graph_reference.py) | 正时延图的有限切面、规范记录与分段继续 |
| [explicit_residual_moe_checks.py](explicit_residual_moe_checks.py) | 专家贡献、显式残差合并、两轮局部状态与工作量。独立的专家对照图读取其轨迹 |
| [region_allocation_checks.py](region_allocation_checks.py) | 区域发送公式、独立活动集求解、导数与零温边界 |
| [role_bounded_allocation_checks.py](role_bounded_allocation_checks.py) | 角色 quad／Shannon、received 下界、独立活动面、全输入可行性、缺席及光滑分支导数 |
| [recurrent_memory_checks.py](recurrent_memory_checks.py) | 短卷积快照左端点、Delta／SSD 公式、弱事件与分段继续 |
| [hb_lh_checks.py](hb_lh_checks.py) | HB 构图与时间、分区、hub 删除；LH-DAG／PDG 教学构造和标量继续 |
| [hb_settle_checks.py](hb_settle_checks.py) | Lattice 字地址、Exchange 位覆盖、度数与 Settle 对齐 |
| [hb_compact_checks.py](hb_compact_checks.py) | 紧凑图相位、来源覆盖、独立交换轮数及深度扩展 |
| [backbone_capacity_checks.py](backbone_capacity_checks.py) | 二次幂预算、逐头适配器、四档接收的完整参数与闭式计数、加宽时的适配秩变化及活跃代理 |
| [regional_attention_checks.py](regional_attention_checks.py) | 共同编码、跨候选记忆影响、完整分配、多头、重排与零／弱边界 |
| [incoming_attention_checks.py](incoming_attention_checks.py) | 接收自注意力的单／多头手算、顺序与强度缩放、零／弱消息、逐消息相互作用及三档参数增量 |

HB 算例和[主干面板](../explorers/backbone-atlas/README.md)共用[构图与计数代码](../reference/backbones/README.md)。整网实现另见[实现核对](../reference/weighted-message-implementation-checks.md)。这些检查不提供训练或设备吞吐证据。
