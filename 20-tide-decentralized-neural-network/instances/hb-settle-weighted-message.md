---
type: mathematical-instance
status: active
cssclasses: [textbook-math]
tags: [tide, hb, settlegraph, weighted-message]
---

# HB-Settle 三种空间图的共同主绑定

三种 Settle 空间图共用一组局部函数，原 [HB-Lattice 教学实例](hb-lattice-weighted-message.md)保留原绑定。同端点与各自原生图的比较目的见[主干记录 §5](backbone-design.md#5-settle-的交换与三档参数绑定)。

## 1. 空间候选与时间

| 名称 | 消息边与分区 | 数值起点 | 时间 |
|---|---|---|---|
| Lattice | [原 HB 拓扑](../topologies/hb-lattice.md)，基础递归关系、偏移 $\{0,1\}$ | $b=2,h=3,n=32$；7 层，22 区，704 节点 | $D=L+2=9$，保留原周期 |
| Multiscale-Settle | [多跨度图](../topologies/hb-multiscale.md)原样复用端点，group 分区 | 9 层，$n=32,h=4$，非末层全位置 hub；92 区，1712 节点 | 跨度时延，$D=M+1=10$ |
| Exchange-Settle | [位交换图](../topologies/hb-exchange.md) | $m=3,n=32,h=0$；10 层，46 区，1472 节点 | 相邻层时延 1，$D=M+1=11$ |

独立设计 Settle 时优先选 Exchange。可在非末层每位置启用 4 个 hub，分为 D 区与 H 区，成为 91 区、1652 节点的增强对照；末层只有 D。原 7／10／13 层阶梯保留，另有独立选择平台轮数的窄图；$n=8/16/32/64/128$、二次幂预算与内容维度由[比较绑定](backbone-comparison.md)统一给出，不增加局部函数种类。多跨度图的其他 hub 掩码与分区继续按其原定义；第一轮无需全部展开。

三个候选均取 $r_v=\ell+1$（此处层号从零起），$\delta(e)=r_{\mathrm{dst}}-r_{\mathrm{src}}$，输入为 $Dt+1$，保留当前 $D>\max r_v$。$M$ 是包含首尾的层数，旧图的 $L=M$；$D$ 是本页输入周期，$T$ 是 Timed 讨论中输入周期的名称。它们不代表三种 Settle 语义。原图一基层号与面板零基层号只差地址记法。

## 2. 完整的局部绑定

[HB 主实例 §1—3](hb-multiscale-weighted-message.md)给出载荷、尺寸、初态、矩阵形状、尺度与温度。沿用 Upd、Mem、$p_v,G_v$、Read$^+$、`encoded`／`self_attention` 评分、received 下界的 `role_bounded_quad`、Next 和广播。D 区可按比较绑定改用角色 Shannon 或 pool，H 区保持角色 quad。

记忆取 K（全 KV）、S（全 SSD）或 X（普通 KV、hub SSD）。无 hub 时 X 与 K 相同。Exchange 无 hub 默认 K，有 hub 默认 X。含 Agg 在内的全部部件优先统一采用[区域共享配置](parameter-profiles.md) `region_shared`，对照档为 `independent` 和 `layer_shared`。

| 对象 | 本页绑定 |
|---|---|
| Agg | 默认 source_residual；可按 [HB §1.1](hb-multiscale-weighted-message.md#11-接收自注意力的完整替换)完整替换为 incoming_self_attention，使用本表来源类及相同三档参数归属 |
| 来源类别 | Lattice：ext、DDL；Exchange：ext、DDX，以及启用时的 DH1、HH1、HD1；Multiscale：沿用原边族 |
| 普通区 | $k_D=\max(1,\lceil n/32\rceil)$，$K=n$，普通边界 $(0,\mu_v)$ |
| 增强图 H 区 | $h=4,k_H=2,K=4$，hub 边界 $(\mu_h/4,\mu_h)$；共同角色分配 |
| 区域历史 | 单点；全部候选保留 Upd；零控制不求 Full |
| 时间 | $P_{\mathrm{in}}=D$；$\operatorname{Pos}_v(\theta)=(\theta-r_v)/D$，KV 窗口 $128D$，短期率 $\log2/(8D)$，SSD conv_stride=$D$ |
| 输入 | 首层全部现存节点各有入口，$(1,E_{\mathrm{role}(v)}x_t)$；无 hub 只需 $E_D$ |
| 输出 | 末层 D 的逐端口原始记录 $Z$；需要单槽时使用共同 ReadOut，全部缺席返回零 |

为统一比较，Lattice 按边族分类，旧例按父节点身份分类。各对照须固定输入投影、任务头和读出规则或说明变化。Pronounce 的任务组织由下游确定。

## 3. 求值、传播与比较范围

三图均严格区域分层。同源路径对齐，已知输入窗口时可按区域拓扑序取得完整上游驱动，再应用 KV／SSD 的精确块见证。窗口边界仍保存节点状态；输入位置之间的完整间隔切面没有在途消息。改变时间日程不要求设备按数值间隔空转。

对表中普通节点独立成区的三个主配置，每个源 D 都连接到每个基础后继位置中的至少一个 D；正接收的普通区由共同分配下限产生正发送，故沿基础展开收拢关系，每个输入位置都有普通终端输出。这个结论不保证每个终端节点激活、每条交换边发送或所有来源内容保留。Hub 增强保持这条独立普通通路。

空间候选比较用于研究对齐计算中的交换组织：原 Lattice 通过展开传播共同背景、收拢汇合分支；位交换让不同分支的新中间结果更早相遇；多跨度 Settle 保留跨层捷径，适合与 Timed 做端点一致的比较。三图默认规模不同，表中的配置不直接构成同资源实验。

机制对照固定同一多跨度空间图、参数配置和局部函数，分别训练 Timed 与 Settle 版本。只改时延时，两侧共同取 $D>M$ 的输入周期，并固定相同输入日程、Pos、窗口、衰减和卷积抽头。各自实用时间配置的对照则按 HB 主实例 §2 换算，并注明还改变了局部时钟。

架构对照允许 Settle 与 Timed 各选原生图，匹配任务、可见前缀、读出能力、训练预算和资源口径。异时版可能更早给出结果，质量可升可降。逻辑路径短不保证物理时延低，等参数量也可能有不同的作用、写入及 Full 次数。下游同时记录质量、延迟、吞吐和计算／通信量，核心不加累计 token 活跃预算。
