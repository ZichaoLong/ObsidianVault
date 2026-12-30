---
type: background-reference
status: reference
tags:
  - tide
  - compiler
  - dataflow
---

# 编译器与 dataflow 的相关概念

本文介绍编译器、数据流与流处理中的相关概念，并讨论它们对状态表示、执行重排和实现验证的用途。Tide 的对象与函数定义见[数学教材](../../README.md)。

## 1. 为什么区分参考语义与执行顺序

处理器可以乱序执行，但必须保持 ISA 声明的可观察行为。编译器可以融合、重排和消除中间表示，但必须保持源程序或 IR 的契约。对 Tide 有用的是同一个问题：哪些状态与输出属于模型，哪些只是运行时安排？

一个 pack/reorder 实现不必保留每个临时 buffer，却必须保持以后还会读取的节点状态、选择历史、消息及读出。只比较一次最终 logits，可能漏掉后续继续时的差异。

参考：[Tomasulo 1967](https://doi.org/10.1147/rd.111.0025)；Hennessy 与 Patterson 的 *Computer Architecture: A Quantitative Approach*。

## 2. SSA、状态版本与显式依赖

SSA 给每个变量定义独立名字，便于看清 def-use 关系；MemorySSA 等表示进一步处理可变内存。其启发是给实际函数作用、状态版本、输入来源与可见性清楚命名。

静态控制流图的循环不意味着一次有限执行有同刻循环依赖：循环迭代展开后，先后版本仍可构成 DAG。但不能因此声称所有有限输入都终止。Tide 的正时延图教材用自然数时间、有限节点/边与全函数构造有限切面；这是自身假设下的结果。

参考：[Cytron 等，SSA](https://doi.org/10.1145/115372.115320)；[LLVM MemorySSA](https://llvm.org/docs/MemorySSA.html)。

## 3. 抽象解释与安全压缩

抽象解释以较小的抽象状态追踪具体程序的性质。它通常追求健全的充分条件，并不总是精确恢复原程序。

Tide 的 cache 压缩、消息聚合也需要声明抽象映射，但精确等价与保守分析应分开：一个来源集合上界可以安全地多记依赖；一个替代原模型的压缩状态则要保证未来输出仍可由它决定。对应条件与反例见 [来源、聚合与读出](../../theory/properties/provenance-and-readout.md)。

参考：[Cousot 与 Cousot，Abstract Interpretation](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml)。

## 4. Translation validation 与验证编译器

Translation validation 检查一次具体变换的前后程序是否等价；验证编译器则证明整个编译过程保持语义。前者适合探索中的局部 lowering，后者需要更稳定、较小的形式核心。

Tide 实现可以为某种 map fusion、布局变换或 scan 提供局部证明及差分测试。测试能发现错误，不是对所有输入的数学证明；浮点、内存别名、状态提交和求解器覆盖范围都应注明。

参考：[Pnueli 等，Translation Validation](https://doi.org/10.1007/BFb0054170)；[Alive2](https://alive2.llvm.org/ce/)；[CompCert](https://compcert.org/)。

## 5. KPN 与 SDF：相同图可以表达不同程序

Kahn process network 使用确定的顺序进程、FIFO、阻塞读取与概念上无界的通道，结果确定性依赖这些通信条件。任意可查看队列是否为空、按先到者决定输出的网络不自动属于 KPN。

Synchronous Dataflow 则规定固定生产/消费率，适合推导重复向量、静态周期调度和 buffer 需求。动态稀疏选择可能改变实际事件集合，不能只看固定空间拓扑就套用 SDF 调度。

有环网络的 bounded queue 可能造成无限通道模型没有的死锁。背压属于实现时，还需证明它不会改写输出或让本可完成的有限切面永久阻塞。

参考：Gilles Kahn, *The Semantics of a Simple Language for Parallel Programming*, IFIP 1974；[Lee 与 Messerschmitt，Synchronous Data Flow](https://doi.org/10.1109/PROC.1987.13876)。

## 6. Logical time、seal 与进展

Lamport 的逻辑顺序区分因果先后与物理完成时间。Naiad/Timely 进一步跟踪带时间消息及未完成工作的能力，说明为什么“现在没看到消息”不等于“以后不可能再有早消息”。

流处理语境里的 watermark 强度并不统一：某些 event-time watermark 是估计，需要迟到数据策略；另一些进展跟踪从尚未完成的工作推出更严格的边界。Tide 的 seal 必须按教材的确定谓词使用，不能由超时、空队列或统计预测代替。

当前教材使用自然数全序时间。偏序时间与 antichain 是可研究的外部工具，不是已有定义的隐含组成部分。

参考：[Lamport 1978](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)；[Naiad](https://www.cs.princeton.edu/courses/archive/fall22/cos418/papers/naiad.pdf)；[The Dataflow Model](https://doi.org/10.14778/2824032.2824076)。

### 逻辑时间和跨位置求值

先固定一个已知输入窗口。逐拍定义要回答一份信号能和哪一份相遇。跨位置求值要回答拿到哪些信息后，可以同时求出许多拍的结果。例如时延为一的直达边把 $x,y$ 送到时刻 1、2。选中的支路把 $2x,-y$ 送到时刻 2、3。只要这些发送已经确定，出口三次求和就能同时做。这里用同一条时间轴把消息排进列。机器可以先产生整行。

**相邻工作的不同做法。** 下列对照核对了原论文中的具体构造，范围限于已知序列、事件依赖和并行求值。

- [WaveNet §2.1](https://arxiv.org/abs/1609.03499)用因果卷积连接不同偏移的输入。已知整段真实输入时，训练中各时刻的预测可以并行。逐样本生成还要等待前一次预测。[Transformer §3.2、§4](https://arxiv.org/abs/1706.03762)在已知序列上用掩码约束位置可见性。两者都说明保留因果关系可以与并行求值并存。
- [JODIE §3.4](https://arxiv.org/abs/1908.01207) 的 t-Batch 让同一用户或物品的交互按时间进入后续批次，同一批里没有重复的用户或物品。[Temporal Graph Networks](https://arxiv.org/abs/2006.10637) 的节点记忆、消息聚合与批间延后更新给出另一种时间组织。若将这类做法用于 Tide，须核对节点看见的旧状态和同刻报告是否改变，特别是同一实体在批内多次出现时。
- [Mamba §3.3](https://arxiv.org/abs/2312.00752) 为选择性状态空间递推设计扫描，[Gated Delta Networks](https://arxiv.org/abs/2412.06464) 为带门的 Delta 递推推导分块算法。它们说明要利用状态更新的代数结构。某个节点可以做扫描，仍须另查跨候选的选择与历史依赖。

**Tide 可以具体回答的部分。** 给定相容的左切面、已封闭的区间输入和严格升层的区域边，等所有前驱的整窗发送确定，某区在每一拍的实际输入便已齐备。区内没有消息边。若能精确求出全窗的准备、选择和状态轨迹，就能保留每次入选时所需的内容、快照和控制，再把同一节点不同时间的 Full 放在一批里。可把昂贵的 Full 留到后面，靠的是本次 Next 和区域历史更新都不读本次 Full。对各层归纳，得到[整块定理及批数上界](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#63-分层推进算法)。要说明参考记录相同，须保留缺席、在途消息和右边界。若每拍的选择与计算只用这一拍已经确定的到达，整窗内各拍就能独立计算。若区域按上次赢家轮换，直接独立比较各拍就会错。

因此应区分**一次交给一个区域多少拍**、**块内的串行依赖有多长**和**设备花多长时间**。整块定理有精确契约和等待整窗的前提。它不要求 Settle 的按位置对齐。区域回返可能迫使算法分段，实际依赖及可用的联合算法决定能否合并。统一自然数时钟方便定义相遇、缺席和切面。上面的研究也提供了其他表达依赖的方式，现有结论没有证明统一时钟是序列并行的必要条件。

## 7. 有限前缀完成与整体停止

持续运行的正时延环可以永远不整体静止，却在每个有限 cut 前只产生有限作用。这与流计算的 productivity 问题相近。当前 PositiveDelayGraph 教材已对自己的固定正整数时延与有限发射规则给出有限切面及继续结论，不应继续把这部分列成尚未解决的 SCC 猜想。

更一般的时间域或无限发射规则则可能失去局部有限性。例如可积聚到有限时刻的无限递增实数时间序列，会出现另一种问题；这不属于当前自然数正时延模型，也不是继续扩展它的计划。

参考：[Data-Oblivious Stream Productivity](https://doi.org/10.1007/978-3-540-89439-1_7)。

## 8. 按用途选择计算与分析工具

下列工具处理不同问题；使用时分别核对其前提。

| 用途 | 概念与条件 | 对 Tide 的对应 |
|---|---|---|
| 联合求出状态前缀 | Prefix scan 使用可结合且可有效表示的转移摘要 | 节点状态块须给出精确联合函数，条件见[分块教材 §5.1](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#51-状态顺序与因果状态块)；函数复合的结合律本身不保证摘要紧凑或求值高效 |
| 追踪来源 | 数据库 provenance 保存所需的来源信息 | 聚合后能回答哪些来源问题，取决于保留了什么；指定后继只依赖总和时，可以只维护相应观察 |
| 判断顺序无关性 | CALM／confluence 在各自的程序与通信条件下研究结果 | 神经状态更新的执行重排仍须验证其局部函数和依赖 |
| 维护变化后的结果 | Differential Dataflow 使用带时间集合与增量维护 | 可启发派生索引和执行布局；这些表示须保持既有模型的可观察行为 |

参考：[Blelloch，Prefix Sums](https://www.cs.cmu.edu/~guyb/papers/Ble93.pdf)；[Provenance Semirings](https://doi.org/10.1145/1265530.1265535)；[Logic and Lattices for Distributed Programming](https://doi.org/10.1145/2391229.2391230)；[Differential Dataflow](https://www.cidrdb.org/cidr2013/Papers/CIDR13_Paper111.pdf)。

## 9. 对实现仓库的实际用途

这些谱系支持一种工作方式：先固定模型和可观察行为，再用显式依赖表示设计变换，给局部充分条件，并验证实际 kernel、布局和状态保存。它们不要求上游笔记承担完整编译器、设备执行层或实验验收系统。
