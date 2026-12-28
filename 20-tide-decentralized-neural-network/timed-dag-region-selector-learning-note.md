---
type: mathematical-learning-note
status: active-learning
cssclasses:
  - textbook-math
tags:
  - tide
  - timed-dag
  - region
  - selector
  - selector-history
  - logical-time
  - mathematics
  - learning-note
---

# 带区域选择的 TimedDAG

一条消息最晚何时到达？已看见许多到达时刻很晚的值，能否断定某个较早时刻的候选已经齐全？本篇从 [[tide-learning-note|Tide 的共同数学语义]] 出发，为第一个问题增加空间无环和有限输入条件，为第二个问题引入封闭下界。共同式与共同定理均指该教材。第 7 节给出一次多端口手算，第 8--12 节讨论怎样精确求出同一份记录。

## 1. 基础记号

沿用共同教材 §1 的坐标族、空函数与不交并，位置从 $0$ 起。对每条实际输入，本篇可以找到一个包含全部事件的有限区间，因而可以把“到目前为止的记录”变成“整个计算的记录”。求值者看见记录的先后次序另用阶段编号表示。

## 2. 固定结构：时间、节点图、端口与区域划分

### 2.1 逻辑时间

时间取 $\theta\in\mathbb N$。固定时刻上的作用可以在不同阶段进入求值记录。阶段先后不能改变逻辑时间。

### 2.2 有限有向图与 DAG

取共同式 (1) 的正时延消息图，附加条件为**没有有向环**。因此从一个输入目标出发的每条有向游走至多有 $|V|-1$ 条边。即使局部函数在每条出边都发送，消息也不能沿空间边无限接续。

### 2.3 多个输入端口与多个输出端口

共同式 (2)--(4) 中取 $\mathsf O\ne\varnothing$，每个 $K_i=[L_i]$ 且 $1\le L_i<\infty$。于是输入时刻的有限集合非空，最大值存在。不同端口的最后输入时间可以不同。没有输出的运行也允许，非空要求只施加于端口集合。

### 2.4 区域是节点集合的划分

共同式 (5)--(6) 中的满射 $\rho$ 不必保持消息图的拓扑次序。譬如一条路径的第一、第三个节点可以同区。第 10.6 节说明这会怎样影响按区域联合求值。

## 3. 外部输入记录、内部消息与时间纤维

按共同教材 §3 以目标和到达时间取逆像。固定一条边及到达时间，发送时间至多有一个可能值。固定一个端口及到达时间，严格递增的注入时间也至多对应一个位置。因而一份实际完整纤维满足

$$
|B_{v,\theta}|\le|\operatorname{InPort}(v)|+|\operatorname{In}(v)|.
$$

即使某个原子已经出现，仍可能有其他边补入同一纤维。此界只给出至多能收到多少条。

## 4. 节点的局部函数

沿用共同教材 §4--5 的全函数和初态。由于输入与边都有确定的时间，Read 可以显式使用时间。若它同时读取节点历史，就算全部消息已知，也还要等上一个实际节点事件的 Next 值。第 8.8 节分别处理这两种依赖。

## 5. 区域候选集合、选择函数、选择历史与状态采用

非空纤维按 $\rho$ 分组，使用共同式 (13)--(18)。固定区域与时间，只有在知道整个候选集合以后，才能确定要用哪个 $\operatorname{SelStep}_{j,C}$。若区域中有两个候选，较早准备好的一个仍可能输给另一个。空候选只传递历史，未选候选仍有一次状态采用。空间上不能沿边返回，并不排除同一个节点在不同时刻多次准备。

## 6. 完整输入下的直接语义

### 6.1 一个有限逻辑时间上界

允许长度为零的路径停留在某个 $\gamma(i)$，并规定它的总时延为 $0$。对非空路径 $\zeta=(a_1,\ldots,a_k)$ 定义：

$$
\Delta(\zeta)=\sum_{\ell=1}^{k}\delta(a_\ell).
$$

因为有向路径长度至多为 $|V|-1$，而边集有限，所以从输入目标节点 $\gamma(i)$ 出发的路径总数有限。定义：

$$
\Delta_{\max}
=
\max\{\Delta(\zeta)\mid
\zeta\text{ 从某个 }\gamma(i)\text{ 出发，包括长度零路径}\}.
$$

再定义：

$$
\Theta_{\max}
=
\max_{i\in\mathsf I,\ k\in[L_i]}\iota_i(k)
+\Delta_{\max}.
\tag{19}
$$

第 6.5 节将证明，任何满足 $B_{v,\theta}\ne\varnothing$ 的坐标都满足 $\theta\le\Theta_{\max}$。

### 6.2 实际外部输入集合

由共同式 (3) 的具体输入 $x$ 定义：

$$
E_x
=
\{(\mathrm{ext},i,k,x_i(k))\mid
i\in\mathsf I,\ k\in[L_i]\}
\subseteq\mathsf{Ext}.
\tag{20}
$$

$E_x$ 包含每个输入位置恰好一条记录。

### 6.3 按逻辑时间递归

取 $b=\Theta_{\max}+1$，用共同教材 §6.3 在 $[0,b)$ 上递归。此处全部外部输入已经在区间内，故共同式 (21) 中 $E_{x,<b}=E_x$。依次取完整纤维和候选，准备，选择，采用状态，再仅对激活者求 Full。第 6.5 节将证明最后一步以后没有在途消息。

### 6.4 节点事件、区域选择事件与四类作用

以下对共同教材 §6.4 的集合省略固定的切面下标 $<b$。例如 $\mathcal E_x^{\mathrm{node}}=\mathcal E_{x,<b}^{\mathrm{node}}$，$\mathscr V_x^{\mathrm{ev}}=\mathscr V_{x,<b}^{\mathrm{ev}}$。准备、选择、状态采用、完整输出分别记为 $P,S,U,F$。沿用四种调用标签及结果投影。准备结果不含旧状态，Next 若还要使用旧状态，就须从边界或调用标签取得。

对有限集合 $K\subseteq\mathscr V_x^{\mathrm{ev}}$，令 $\mathsf{SemRec}(K)$ 为在 $K$ 的每个作用坐标上赋予类型正确函数值的全部记录所成的集合，$\mathcal T_x^{\mathrm{act}}\!\upharpoonright_K$ 表示规范作用记录在这些坐标上的限制。一个 $K$ 上的**联合记录规格**由集合 $\mathsf{JointRec}(K)$ 和一个预先固定的投影组成：

$$
\Pi_K:\mathsf{JointRec}(K)\longrightarrow\mathsf{SemRec}(K).
$$

$\mathsf{JointRec}(K)$ 可以另外携带辅助坐标；$\Pi_K$ 保留 $K$ 的全部规范坐标及其原值，只删除辅助坐标。它不调用参考递归，也不按输入修补函数值。实现表示先经固定解码成为这些数学值，再应用此遗忘投影；两步的类型与精确性见附录 S.9b。称联合记录 $r\in\mathsf{JointRec}(K)$ **精化到**本次规范记录，当且仅当：

$$
\Pi_K(r)=\mathcal T_x^{\mathrm{act}}\!\upharpoonright_K.
$$

四类作用属于规范记录本身，并描述函数值之间的数学依赖。一次联合求值可以同时实现许多个作用，只要它的联合记录按上述定义精化到这些作用的全部规范坐标。第 8 节说明如何确认输入已齐，第 9 节规定哪些作用可以进入部分记录，第 10 节把这些作用之间的依赖写成有向图。

### 6.5 有限性与唯一性定理

定义本次计算产生的全部内部消息与外部输出记录：

$$
M^*=\bigcup_{\theta=0}^{\Theta_{\max}}M_\theta,
\qquad
Z^*=\bigcup_{\theta=0}^{\Theta_{\max}}Z_\theta.
\tag{30}
$$

> [!theorem] 定理 1：完整计算存在、有限且唯一
> 固定第 1--5 节的全部集合、函数与参数，并给定共同式 (3) 的输入 $x$。则第 6.3 节唯一确定：
>
> - 每个完整时间纤维 $B_{v,\theta}$；
> - 每个候选集合 $\mathcal C_{j,\theta}$；
> - 每个激活集合 $\mathcal A_{j,\theta}$；
> - 每个候选节点的 $h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta},c_{v,\theta},q^{\mathrm{cmp}}_{v,\theta}$；
> - 每个区域的选择历史序列；
> - 节点事件集合 $\mathcal E_x^{\mathrm{node}}$ 与区域选择事件集合 $\mathcal E_x^{\mathrm{sel}}$；
> - 每个节点的状态序列；
> - 有限内部消息集合 $M^*$；
> - 有限多端口外部输出集合 $Z^*$。

**证明。** 由共同定理 1，取上述切面已经唯一确定其左侧所有坐标，且它们有限。

还需证明递归不会产生到达时间超出式 (19) 的消息。任取节点事件 $(v,\theta)$，它所对应的 $B_{v,\theta}$ 至少含有一个到达原子 $z$。若 $z$ 是来自输入位置 $(i,k)$ 的外部输入记录，则 $v=\gamma(i)$ 且 $\theta=\iota_i(k)$。若 $z$ 是内部消息，则它来自某条终点为 $v$ 的边；沿这条消息回到产生它的节点事件，并继续向前追溯。每追溯一条边，节点在固定图中向上游移动一次。由于固定节点图无环，经过有限条边后必定到达某个外部输入记录。因此，每个节点事件的逻辑时间都可以写成：

$$
\iota_i(k)+\Delta(\zeta),
$$

其中 $\zeta$ 是从 $\gamma(i)$ 出发的一条有向路径。它不大于 $\Theta_{\max}$。若这个节点事件沿出边 $a$ 产生消息，就把 $a$ 接到 $\zeta$ 后面；所得仍是从 $\gamma(i)$ 出发的路径，所以这条新消息的到达时间也不大于 $\Theta_{\max}$。固定时间上界、有限节点、有限区域、有限边和有限端口共同推出两类事件集合、两类状态坐标族、消息集合和输出记录集合均有限。$\square$

最终节点状态和最终选择历史分别是：

$$
(q_v^{\Theta_{\max}+1})_{v\in V},
\qquad
(y_j^{\Theta_{\max}+1})_{j\in J}.
$$

因此记 $\mathcal T_x=\mathcal T_{x,<\Theta_{\max}+1}$，取共同教材 §6.5 的全部坐标。时间纤维、函数调用和输出最多取至 $\Theta_{\max}$，两类持久状态还包含时间 $\Theta_{\max}+1$。继续到更晚的切面只会增加空纤维、空选择与恒等传递。

第 6.4 节的 $\mathcal T_x^{\mathrm{act}}$ 由这个元组中的本地量、选择、状态采用与完整输出坐标唯一导出；以后也把它视为 $\mathcal T_x$ 的规范作用投影。因此，对任意 $K\subseteq\mathscr V_x^{\mathrm{ev}}$，记号 $\mathcal T_x\!\upharpoonright_K$ 与 $\mathcal T_x^{\mathrm{act}}\!\upharpoonright_K$ 表示同一带标签作用记录。

本文把第 1--5 节的数据以及第 6 节所定义的直接语义合称为一个**带区域选择的 TimedDAG 规格**。

### 6.6 多输入、多输出

共同式 (2)--(4) 给出各端口的位置与日程。本篇式 (20) 汇集实际输入，共同式 (21) 再按目标节点与到达时间取出其中的原子。一个完整时间纤维可以同时包含：

- 不同端口产生的记录；
- 不同入边产生的消息；
- 外部输入记录与内部消息。

只要这些原子的 $\operatorname{target}$ 与 $\operatorname{time}$ 相同，它们就在共同式 (21) 的同一个集合中。由共同式 (4) 的严格递增性，同一输入端口在同一个逻辑时间至多贡献一个位置；不同端口不受这个限制。

多输出直接出现在共同式 (12) 与共同式 (28) 中。对每个 $o\in\mathsf O$，可以从 $Z^*$ 取出：

$$
Z_o^*
=
\{(\operatorname{outtime}(z),\operatorname{outvalue}(z))
\mid z\in Z^*,\ \operatorname{outport}(z)=o\}.
$$

整个外部结果是由端口标记的函数族 $(Z_o^*)_{o\in\mathsf O}$。单输入或单输出只是在 $\mathsf I$ 或 $\mathsf O$ 恰有一个元素时得到的特例。

对固定的 $(\theta,o)$，$Z^*$ 中至多有一个值 $y$：端口 $o$ 由共同式 (2) 指向唯一节点，而该节点的共同式 (12) 在坐标 $o$ 上只有一个函数值。因此每个 $Z_o^*$ 都是某个有限自然数子集到 $P$ 的函数图。

## 7. 完整手算与局部变式

第 7.1--7.5 节给出一次完整计算，第 7.6--7.9 节再分别考察描述量、选择历史、局部控制与状态延续。所有例子都只使用前面已经定义的对象。

### 7.1 固定集合与图

取：

$$
P=\mathbb N,
\qquad
V=\{s_0,s_1,a,b\},
\qquad
A=\{e_0,e_1\}.
$$

两条边定义为：

$$
\operatorname{src}(e_0)=s_0,
\quad
\operatorname{dst}(e_0)=a,
\quad
\delta(e_0)=5,
$$

$$
\operatorname{src}(e_1)=s_1,
\quad
\operatorname{dst}(e_1)=b,
\quad
\delta(e_1)=4.
$$

这张图只有 $s_0\to a$ 与 $s_1\to b$，所以没有有向环。

取两个输入端口和两个输出端口：

$$
\mathsf I=\{i_0,i_1\},
\qquad
\mathsf O=\{o_a,o_b\},
$$

$$
\gamma(i_0)=s_0,
\quad
\gamma(i_1)=s_1,
\quad
\varepsilon(o_a)=a,
\quad
\varepsilon(o_b)=b.
$$

两个输入端口都只有一个位置：

$$
L_{i_0}=L_{i_1}=1.
$$

具体输入与时间为：

$$
x_{i_0}(0)=2,
\quad
\iota_{i_0}(0)=0,
$$

$$
x_{i_1}(0)=7,
\quad
\iota_{i_1}(0)=1.
$$

取 $J=\{0,1,2\}$，并定义：

$$
\rho(s_0)=0,
\qquad
\rho(s_1)=1,
\qquad
\rho(a)=\rho(b)=2.
$$

于是 $\rho$ 是满射，区域划分为：

$$
\begin{aligned}
\rho^{-1}(\{0\})&=\mathcal R_0=\{s_0\},\\
\rho^{-1}(\{1\})&=\mathcal R_1=\{s_1\},\\
\rho^{-1}(\{2\})&=\mathcal R_2=\{a,b\}.
\end{aligned}
$$

从输入目标节点出发的最长路径是 $s_0\to a$，总时延为 $5$。因此：

$$
\Delta_{\max}=5,
\qquad
\Theta_{\max}=\max\{0,1\}+5=6.
$$

### 7.2 局部函数与选择函数

为简化状态，令每个节点的状态集合都是单点集 $\{*\}$，初态为 $*$，更新函数总返回 $*$。本节第 7.1--7.7 节都取 $\mathsf C_v=\{*\}$，每个候选的控制量为 $*$，并取默认的 $\operatorname{Next}_v(q,q^{\mathrm{cmp}},\theta,h,a,*)=q^{\mathrm{cmp}}$；完整输出忽略最后的单点控制输入。

令每个 $X_v=D_v=\mathbb N$，并定义：

$$
\operatorname{Agg}_v(\theta,B)
=
\sum_{z\in B}\operatorname{value}(z),
$$

$$
\operatorname{Read}^{0}_v(\theta,h)
=
\operatorname{Read}^{-}_v(*,\theta,h)
=
\operatorname{Read}^{+}_v(*,\theta,h)
=h.
$$

各区域都取 $\tau_j=0$ 和 $\kappa_j=0$，并取 $K_0=K_1=K_2=1$。单节点区域 $\mathcal R_0,\mathcal R_1$ 的选择函数在候选非空时选择唯一节点。

本例先令每个 $Y_j=\{*\}$、$y_j^{\mathrm{init}}=*$；每个选择作用的第三个输出仍为 $*$。因此，本例的选择历史不携带额外信息。

区域 $\mathcal R_2$ 取 $K_2=1$，其选择函数选择描述量较大的节点；若相等，固定选择 $a$。这条平局规则使它成为一个确定函数。

对任意函数自变量，$s_0$ 的完整输出函数在边 $e_0$ 上取值 $h$，$s_1$ 的函数在 $e_1$ 上取值 $h$；$a,b$ 的函数分别在端口 $o_a,o_b$ 上取值 $h$。各节点的其他坐标若存在，均取 $\bot$。这就给出了共同式 (12) 的全函数；实际计算中只有被选节点应用它。

### 7.3 时间 0 与时间 1

实际外部输入集合为：

$$
E_x=
\{(\mathrm{ext},i_0,0,2),
(\mathrm{ext},i_1,0,7)\}.
$$

时间 $0$：

$$
B_{s_0,0}=\{(\mathrm{ext},i_0,0,2)\}.
$$

所以 $s_0$ 是区域 $0$ 的唯一候选并被选择，产生：

$$
m_0=(\mathrm{msg},0,e_0,2),
\qquad
\operatorname{time}(m_0)=0+5=5.
$$

时间 $1$：

$$
B_{s_1,1}=\{(\mathrm{ext},i_1,0,7)\}.
$$

所以 $s_1$ 被选择，产生：

$$
m_1=(\mathrm{msg},1,e_1,7),
\qquad
\operatorname{time}(m_1)=1+4=5.
$$

这里 $m_0,m_1$ 的发送时间不同，但逻辑到达时间相同。

### 7.4 时间 5 的共同选择

由共同式 (21)：

$$
B_{a,5}=\{m_0\},
\qquad
B_{b,5}=\{m_1\}.
$$

所以区域 $2$ 的完整候选集合是：

$$
\mathcal C_{2,5}=\{a,b\}.
$$

本地内容和描述量为：

$$
h_{a,5}=d_{a,5}=2,
\qquad
h_{b,5}=d_{b,5}=7.
$$

因此：

$$
\mathcal A_{2,5}=\{b\}.
$$

只有 $b$ 应用完整输出函数，于是：

$$
Z_5=\{(\mathrm{out},5,o_b,7)\}.
$$

$o_a$ 仍然是模型定义中的合法输出端口；本次输入只是在该端口没有产生记录。区域 $\mathcal R_2$ 没有发送任何东西，是节点 $b$ 向自己的输出端口产生了值。

至此，式 (30) 与最终状态分别给出：

$$
M^*=\{m_0,m_1\},
\qquad
Z^*=\{(\mathrm{out},5,o_b,7)\},
$$

$$
q_v^7=*\quad(v\in V),
\qquad
y_j^7=*\quad(j\in J).
$$

在 $v\in V$、$\theta\in[0,7)$ 的范围内，非空完整时间纤维恰好是本节已经列出的 $B_{s_0,0},B_{s_1,1},B_{a,5},B_{b,5}$；其余 $B_{v,\theta}$ 全为空。相应地，除 $M_0=\{m_0\},M_1=\{m_1\}$ 与上述 $Z_5$ 外，其余 $M_\theta,Z_\theta$ 都为空。

### 7.5 这个例子已经说明什么

这个例子只使用共同递归与本篇的式 (19)、(20)、(30)，并说明：

1. 两个外部输入端口可以有不同输入位置和不同注入时间；
2. 两条路径的总时延可以使它们在同一逻辑时间到达不同节点；
3. 同一区域的这些节点共同形成一个完整候选集合；
4. 选择函数的输入由节点名字标记，不带消息观察次序；
5. 模型有多个输出端口，即使一次具体计算只在其中一部分端口产生记录。

若再增加两个都指向节点 $a$ 的输入端口，并让它们在时间 $5$ 注入，那么两个外部记录会与 $m_0$ 一同出现在 $B_{a,5}$ 中。节点 $a$ 仍只作为一个候选出现，但 $\operatorname{Agg}_a$ 会接收整个三元素集合。

### 7.6 描述量模式与状态采用模式的四种组合

本例只比较一次区域选择中的状态，不重建整个输入与消息图。把第 7.1--7.5 节的单点状态改为下列数值状态，并假定已经得到完整候选集合和本地内容：

$$
\mathcal C_{j,5}=\{a,b\},
\qquad
K_j=1,
$$

旧状态与本地内容分别为：

$$
q_a^5=0,
\quad
q_b^5=6,
\qquad
h_{a,5}=10,
\quad
h_{b,5}=1.
$$

取 $S_a=S_b=X_a=X_b=D_a=D_b=\mathbb N$，并定义：

$$
\operatorname{Upd}_v(q,\theta,h)=q+h,
$$

$$
\operatorname{Read}^{-}_v(q,\theta,h)=q,
\qquad
\operatorname{Read}^{+}_v(\widetilde q,\theta,h)=\widetilde q.
$$

于是候选新状态是：

$$
\widetilde q_{a,5}=10,
\qquad
\widetilde q_{b,5}=7.
$$

本例取 $Y_j=\{*\}$，使选择历史不影响下面的比较。

令选择函数选择描述量较大的一个节点，平局时选择 $a$。若 $\tau_j=-$，它读取旧状态 $(0,6)$，所以：

$$
\mathcal A_{j,5}=\{b\}.
$$

若 $\tau_j=+$，它读取候选新状态 $(10,7)$，所以：

$$
\mathcal A_{j,5}=\{a\}.
$$

再分别代入共同式 (16)--(17a)，由于本例 $\operatorname{Next}$ 返回计算快照，得到四种状态与选择结果：

| $(\tau_j,\kappa_j)$ | 选择函数读取 | $\mathcal A_{j,5}$ | 状态采用集合 | $(q_a^6,q_b^6)$ | 应用 $\operatorname{Full}$ 的节点 |
| --- | --- | --- | --- | --- | --- |
| $(-,0)$ | $(0,6)$ | $\{b\}$ | $\{b\}$ | $(0,7)$ | $b$ |
| $(-,1)$ | $(0,6)$ | $\{b\}$ | $\{a,b\}$ | $(10,7)$ | $b$ |
| $(+,0)$ | $(10,7)$ | $\{a\}$ | $\{a\}$ | $(10,6)$ | $a$ |
| $(+,1)$ | $(10,7)$ | $\{a\}$ | $\{a,b\}$ | $(10,7)$ | $a$ |

所以 $\tau_j$ 与 $\kappa_j$ 是两项独立数学参数：前者可能改变激活集合，后者可能改变未被选节点的未来状态。附录 S 中的 `pre/post` 与 `SD/BO` 只是这四种数学组合的系统名称。

### 7.7 一个会影响未来选择的历史

只考察区域 $\mathcal R_j=\{a,b\}$，取：

$$
Y_j=\mathbb N^{\{a,b\}},
\qquad
y_j^0(a)=y_j^0(b)=0,
\qquad K_j=1.
$$

定义选择作用在候选非空时选择历史计数最小的候选，计数相等时固定令 $a$ 排在 $b$ 前；随后只把被选节点的计数加一。假设时间 $0$ 与 $2$ 的候选集合都是 $\{a,b\}$，时间 $1$ 的候选集合为空。于是：

$$
\mathcal A_{j,0}=\{a\},
\qquad
(y_j^1(a),y_j^1(b))=(1,0),
$$

$$
y_j^2=y_j^1,
$$

$$
\mathcal A_{j,2}=\{b\},
\qquad
(y_j^3(a),y_j^3(b))=(1,1).
$$

时间 $2$ 的描述量即使与时间 $0$ 相同，旧历史不同也会改变激活集合。这里的 $y_j^\theta$ 是按选择函数递推的历史状态。

### 7.8 局部控制如何改变实际发送的值

固定正整数 $n$。给定第 2 节的固定结构，并按共同教材第 5.3 节为各区域取容量。令 $P=X_v=S_v=\mathbb R^n$、$D_v=\mathbb R$、$\mathsf C_v=[0,1]$，初始节点状态为零向量，各 $Y_j=\{*\}$、$y_j^{\mathrm{init}}=*$。令聚合为输入值的向量和，空集的和为零向量。用 $h_1,q_1$ 表示向量的第一坐标，并取：

$$
\begin{aligned}
\operatorname{Upd}_v(q,\theta,h)&=q+h,\\
\operatorname{Read}^0_v(\theta,h)&=h_1,\\
\operatorname{Read}^{-}_v(q,\theta,h)
&=\operatorname{Read}^{+}_v(q,\theta,h)=q_1.
\end{aligned}
$$

本例取 $\tau_j=0$，$\kappa_j$ 可以为 $0$ 或 $1$，$\operatorname{Next}$ 默认返回本次计算状态。先在每个区域内固定一个节点全序作为平局规则。对非空 $C$，按描述量从大到小选出 $\min(K_j,|C|)$ 个节点，平局按该全序决定，得到 $A$；同时令：

$$
w_v=1+|d_v|,
\qquad
p_v=\frac{w_v}{\sum_{u\in C}w_u},
\qquad c_v=p_v.
$$

分母严格为正，所以每个 $p_v\in[0,1]$ 都已定义，且 $\sum_{v\in C}p_v=1$。选择函数返回 $(A,(p_v)_{v\in C},*)$。这里 $p_v$ 是确定的数值权重。若希望用指数归一化等别的公式，只需将它明确写进选择函数。

再给定全函数 $G_v:S_v\times\mathbb N\times X_v\to\mathbb R^n$，作为节点内部计算，例如 $G_v(q^{\mathrm{cmp}},\theta,h)=h+q^{\mathrm{cmp}}$。对激活节点，记 $g=G_v(q^{\mathrm{cmp}},\theta,h)$，可选择以下两种完整输出：

| 发送方式 | 每个出边与输出端口的值 $\widehat g$ |
| --- | --- |
| HARD | $g$ |
| SOFTP | $h+p_v(g-h)$ |

以上公式对每个 $q^{\mathrm{cmp}},\theta,h,p_v$ 都有定义，因而给出了共同式 (12) 的全函数。未被选中的节点不应用这个函数，也不因此发送 $h$。同一个局部控制量还可供 $\operatorname{Next}$ 使用，但本例没有把它保存到状态中。

例如，两个候选的描述量分别为 $3,1$，容量为 $1$，则第一节点被选中，控制值为 $4/(4+2)=2/3$。在标量情形 $h=3,q^{\mathrm{cmp}}=6,g=9$ 下，HARD 发送 $9$，SOFTP 发送 $3+(2/3)(9-3)=7$。另一候选会影响第一节点的 $p_v$，因此这个值必须经选择函数显式传给第一节点，不能假装由它的本地 $h$ 单独决定。

### 7.9 按逻辑时间衰减，使用以后清空

先解释一种带时间戳的状态。取 $S_v=\mathbb R\times\mathbb N$，一个状态写作 $(z,s)$：$z$ 是在逻辑时间 $s$ 记录的数值。固定 $0<\alpha\le1$，并对所有状态与时间定义有效值：

$$
\operatorname{Eff}((z,s),\theta)
=\alpha^{\max\{\theta-s,0\}}z.
$$

最大值只用于让函数在整个 $S_v\times\mathbb N$ 上有定义；下面从 $(0,0)$ 出发的实际读取都满足 $s\le\theta$。指数中的间隔为逻辑时间差 $\theta-s$。

令 $P=X_v=D_v=\mathbb R$，输入聚合为值的和，$\mathsf C_v=Y_j=\{*\}$。每个节点初态为 $(0,0)$，每个区域初始选择历史为 $*$。给定固定图与容量，取 $\tau_j=+$、$\kappa_j=1$，并定义：

$$
\operatorname{Upd}_v(q,\theta,h)
=(\operatorname{Eff}(q,\theta)+h,\theta),
$$

$$
\begin{aligned}
\operatorname{Read}^0_v(\theta,h)&=h,\\
\operatorname{Read}^{-}_v(q,\theta,h)
&=\operatorname{Eff}(q,\theta),\\
\operatorname{Read}^{+}_v(q,\theta,h)
&=\operatorname{Eff}(q,\theta).
\end{aligned}
$$

选择函数按描述量选出 $\min(K_j,|C|)$ 个节点，平局按事先固定的节点全序，局部控制恒为 $*$、选择历史保持 $*$。由于 $\kappa_j=1$，所有候选都用当前输入产生的状态作为本次计算快照。令完整输出把 $\operatorname{Eff}(q^{\mathrm{cmp}},\theta)$ 送到每个出边与输出端口；再定义：

$$
\operatorname{Next}_v(q,q^{\mathrm{cmp}},\theta,h,a,*)
=\begin{cases}
(0,\theta),&a=1,\\
q^{\mathrm{cmp}},&a=0.
\end{cases}
$$

于是未被选中的候选继续积累内容，被选中的节点用本次快照产生完整输出，并把零值留给未来。这是“使用后清空”的精确含义：清空只依赖 $a$，不依赖完整输出算出了什么，也不抹掉本次快照。

取 $\alpha=1/2$。设某节点在时间 $2$ 未被选中，采用候选新状态后留下 $(8,2)$，时间 $3,4$ 没有输入，则持久状态表示保持：

$$
q_v^3=q_v^4=q_v^5=(8,2).
$$

到时间 $5$ 收到本地内容 $h=1$ 时，有效旧值是 $(1/2)^3\cdot8=1$，候选新状态为 $(2,5)$。若该节点本次被选中，则：

$$
q^{\mathrm{cmp}}_{v,5}=(2,5),
\qquad
\widehat g=2,
\qquad
q_v^6=(0,5).
$$

这里存储表示在空档没有逐时写入，按时间读取的有效值却已经衰减；把这两个对象混为一谈，就会误以为衰减违反“空纤维保持状态”。这种表示通常称为惰性表示。若把一个切面的状态改写成“该切面的有效值与当前时间”，虽然未来有效值可能相同，得到的表示也已不同；要把它当作另一种实现编码，仍应给出表示之间的映射，而不能说原始记录逐坐标相等。

空档没有节点事件，既不调用 $\operatorname{Next}$，也不自主触发选择或发送。若希望衰减跨过阈值时自行激活，必须另外定义触发输入或新的事件规则，不能从本例自动得到。

## 8. 规范记录的阶段化暴露、封闭下界与候选集合关闭

在第 6 节确定的完整记录 $\mathcal T_x$ 上，取一条递增子记录链，并记录各坐标进入链的阶段。这种递增子集族称为过滤；本文称它为 $\mathcal T_x$ 的**阶段化暴露模型**。其系统对应见附录 S。

本节的 $H_n$ 是已经进入阶段 $n$ 的**内部消息集合**；它与共同式 (14) 的选择历史状态 $y_j^\theta$ 是两种不同对象。

### 8.1 阶段编号与阶段秩

定义：

$$
\overline{\mathbb N}=\mathbb N\cup\{\infty\},
$$

保留 $\mathbb N$ 上原有的次序，规定每个 $b\in\mathbb N$ 都满足 $b<\infty$，并规定 $\infty\le\infty$。因而每个 $c\in\overline{\mathbb N}$ 都满足 $c\le\infty$。同时规定 $\min\varnothing=\infty$。这里的 $\infty$ 表示一个元素始终未进入所研究的阶段序列。

取两个函数，称为外部记录与内部消息的**阶段秩**：

$$
\alpha_E:E_x\to\overline{\mathbb N},
\qquad
\alpha_M:M^*\to\overline{\mathbb N}.
$$

对每个阶段编号 $n\in\mathbb N$，定义：

$$
E_n
=\{e\in E_x\mid\alpha_E(e)\le n\},
\qquad
H_n
=\{m\in M^*\mid\alpha_M(m)\le n\}.
\tag{31}
$$

由式 (31) 立即得到：

$$
E_n\subseteq E_{n+1},
\qquad
H_n\subseteq H_{n+1}.
$$

反之，任意这样的递增消息链都由 $\alpha_M(m)=\min\{n\mid m\in H_n\}$ 唯一表示。

$\alpha_E$ 与 $\alpha_M$ 是在 $x$ 和 $\mathcal T_x$ 之外另行选择的数据。式 (31) 据此给出相应的 $M^*$ 子集 $H_n$。

若 $\alpha_E(e)=\infty$ 或 $\alpha_M(m)=\infty$，相应元素不会进入任何有限阶段。称这条记录链**穷尽**完整记录，当且仅当：

$$
\bigcup_{n\in\mathbb N}E_n=E_x,
\qquad
\bigcup_{n\in\mathbb N}H_n=M^*.
$$

这等价于所有阶段秩都有限；由于两个集合有限，也等价于某个 $N$ 满足 $E_N=E_x$ 且 $H_N=M^*$。第 8 节的关闭结论不要求整条链穷尽。

$n$ 只给阶段排序，不传入任何节点函数；它与逻辑时间 $\theta$ 无关。多个元素可以具有相同阶段秩，$\alpha_M$ 也不必随消息的逻辑到达时间递增。

### 8.2 阶段时间纤维

定义阶段 $n$ 的时间纤维：

$$
B^{(n)}_{v,\theta}
=
B_{v,\theta}(E_n,H_n).
\tag{32}
$$

由集合包含关系立即得到：

$$
B^{(n)}_{v,\theta}\subseteq B_{v,\theta}.
$$

这里右边是第 6 节定义的完整纤维。事实上，正时延还给出：

$$
B_{v,\theta}
=
B_{v,\theta}(E_x,M^*),
$$

因为到达时间为 $\theta$ 的消息都在小于 $\theta$ 的时间发送，已经属于共同式 (21) 使用的 $M_{<\theta}^{\mathrm{send}}$。因此，$B^{(n)}_{v,\theta}$ 就是完整记录中阶段秩不大于 $n$ 的 $(v,\theta)$ 纤维。

### 8.3 输入端口和边的有效下界

在阶段 $n$，给定两个函数：

$$
\sigma_n^{\mathrm{in}}:\mathsf I\to\overline{\mathbb N},
\qquad
\sigma_n^{A}:A\to\overline{\mathbb N}.
$$

称它们相对于固定完整记录 $\mathcal T_x$ 的当前过滤截面 $(E_n,H_n)$ **有效**。把这个关系记为：

$$
\begin{aligned}
&\operatorname{ValidSeal}_{\mathcal T_x}
\left(E_n,H_n;
\sigma_n^{\mathrm{in}},\sigma_n^A\right)
\\
&\quad\Longleftrightarrow
\left\{
\begin{aligned}
\forall e\in E_x\setminus E_n,\qquad
&\operatorname{time}(e)
\ge
\sigma_n^{\mathrm{in}}(\operatorname{inport}(e)),
\\
\forall m\in M^*\setminus H_n,\qquad
&\operatorname{time}(m)
\ge
\sigma_n^{A}(\operatorname{edge}(m)).
\end{aligned}
\right.
\end{aligned}
\tag{33}
$$

式 (33) 将有效性定义为下界、当前子记录与完整记录之间的关系。因为 $(E_n,H_n)$ 由 $(\alpha_E,\alpha_M,n)$ 决定，也可以把左边等价地写成：

$$
\operatorname{ValidSeal}_{\mathcal T_x}
(\alpha_E,\alpha_M,n;
\sigma_n^{\mathrm{in}},\sigma_n^A).
$$

不过式 (33) 的真值只使用当前截面与固定完整记录；两个不同阶段秩若在阶段 $n$ 诱导同一个 $(E_n,H_n)$，就给出相同的有效性判断。后文说“有效下界”时，均指上述关系在当前截面成立。

为了把这个全称命题改写成集合覆盖关系，对 $i\in\mathsf I$、$a\in A$ 与 $b\in\overline{\mathbb N}$ 定义：

$$
E_x(i,<b)
=\{e\in E_x\mid
\operatorname{inport}(e)=i,
\ \operatorname{time}(e)<b\},
$$

$$
M^*(a,<b)
=\{m\in M^*\mid
\operatorname{edge}(m)=a,
\ \operatorname{time}(m)<b\}.
$$

于是式 (33) 等价于：

$$
E_x\bigl(i,<\sigma_n^{\mathrm{in}}(i)\bigr)
\subseteq E_n
\quad(i\in\mathsf I),
$$

$$
M^*\bigl(a,<\sigma_n^A(a)\bigr)
\subseteq H_n
\quad(a\in A).
$$

所以 $\sigma_n^A(a)=b$ 只断言：边 $a$ 上到达时间严格小于 $b$ 的全部实际消息都属于 $H_n$。$|H_n|$ 不出现在条件中；一个较早消息不属于 $H_n$，不能由许多个较晚消息属于 $H_n$ 来补偿。

若 $\sigma_n^A(a)=\infty$，上述包含关系要求边 $a$ 上的全部实际消息都属于 $H_n$。

相对于已经定义的完整记录，可以写出每个通道的最大有效下界：

$$
\widehat\sigma_n^{\mathrm{in}}(i)
=
\min\left(
\{\operatorname{time}(e)\mid
e\in E_x\setminus E_n,\ \operatorname{inport}(e)=i\}
\right),
$$

$$
\widehat\sigma_n^A(a)
=
\min\left(
\{\operatorname{time}(m)\mid
m\in M^*\setminus H_n,\ \operatorname{edge}(m)=a\}
\right).
$$

空集的最小值按第 8.1 节取 $\infty$。任意不大于相应 $\widehat\sigma$ 的数都是有效下界；大于它的数无效。这个公式只刻画“有效”一词，不给出仅由当前阶段数据构造下界的方法。

式 (33) 借助完整结果 $M^*$ 判断一个下界是否为真；它定义下界与记录之间的有效性关系。可用证据例如外部输入源给出的完整性条件，或第 9.6 节由上游完成推出的条件；无论采用什么证据，它都必须推出式 (33) 的全称命题，不能只凭当前集合看起来没有新元素便任意填写一个较大的数。

合法的阶段化暴露链还要求这些下界不减小：

$$
\sigma_n^{\mathrm{in}}(i)
\le\sigma_{n+1}^{\mathrm{in}}(i),
\qquad
\sigma_n^A(a)\le\sigma_{n+1}^A(a).
\tag{34}
$$

### 8.4 节点与区域的封闭前沿

定义节点 $v$ 的封闭前沿：

$$
\lambda_n(v)
=
\min
\left(
\{\sigma_n^A(a)\mid a\in\operatorname{In}(v)\}
\cup
\{\sigma_n^{\mathrm{in}}(i)\mid i\in\operatorname{InPort}(v)\}
\right).
\tag{35}
$$

若节点没有入边也没有输入端口，括号内是空集，按第 8.1 节规定有 $\lambda_n(v)=\infty$。这种节点的所有完整时间纤维本来就为空。

定义区域的封闭前沿：

$$
\lambda_n(\mathcal R_j)
=
\min_{v\in\mathcal R_j}\lambda_n(v).
\tag{36}
$$

### 8.5 节点纤维关闭引理

> [!lemma] 引理 2：节点纤维关闭
> 若 $\lambda_n(v)>\theta$，则：
> $$
> B^{(n)}_{v,\theta}=B_{v,\theta}.
> \tag{37}
> $$

**证明。** 已知左边包含于右边。若右边还有一个左边没有的元素 $z$，则分两种情况。

若 $z$ 是来自端口 $i$ 的外部输入记录，则 $z\in E_x\setminus E_n$，且 $\operatorname{time}(z)=\theta$。由式 (35) 与 $\lambda_n(v)>\theta$ 可得 $\sigma_n^{\mathrm{in}}(i)>\theta$；这与式 (33) 要求 $\theta\ge\sigma_n^{\mathrm{in}}(i)$ 矛盾。

若 $z$ 是沿边 $a$ 到达的内部消息，同理得到 $\sigma_n^A(a)>\theta$，又与式 (33) 矛盾。因此不存在这样的 $z$，两集合相等。$\square$

严格不等式不能换成 $\lambda_n(v)\ge\theta$。下界等于 $\theta$ 时，式 (33) 仍允许某个不属于 $E_n\cup H_n$ 的记录恰好具有时间 $\theta$。

### 8.6 区域候选集合关闭定理

定义阶段 $n$ 的候选集合：

$$
\mathcal C^{(n)}_{j,\theta}
=
\{v\in\mathcal R_j
\mid B^{(n)}_{v,\theta}\ne\varnothing\}.
$$

> [!theorem] 定理 3：完整候选集合不会再增加
> 若：
> $$
> \lambda_n(\mathcal R_j)>\theta,
> $$
> 则：
> $$
> \mathcal C^{(n)}_{j,\theta}
> =
> \mathcal C_{j,\theta}.
> \tag{38}
> $$

**证明。** 由式 (36)，区域中的每个 $v$ 都满足 $\lambda_n(v)>\theta$。引理 2 对每个成员给出：

$$
B^{(n)}_{v,\theta}=B_{v,\theta}.
$$

因此对每个 $v\in\mathcal R_j$：

$$
B^{(n)}_{v,\theta}\ne\varnothing
\Longleftrightarrow
B_{v,\theta}\ne\varnothing.
$$

取所有满足条件的节点，便得到式 (38)。$\square$

定理同时处理“有一个消息的节点”和“完整时间纤维为空的节点”。$B^{(n)}_{c,\theta}=\varnothing$ 并不能证明 $c$ 不在完整候选集合；还需要 $\lambda_n(c)>\theta$。

### 8.7 用第 7 节例子检查严格不等式

设某个阶段满足 $m_0\in H_n$ 且 $m_1\notin H_n$。若边 $e_1$ 的有效下界是：

$$
\sigma_n^A(e_1)=5,
$$

这是可能的，因为 $\operatorname{time}(m_1)=5$。此时：

$$
\lambda_n(\mathcal R_2)\le5,
$$

所以不能对时间 $5$ 使用定理 3；当前候选集合 $\{a\}$ 仍可能增加。

若在阶段 $n'$，两条边上的全部实际消息都已属于 $H_{n'}$，则可以有效地令：

$$
\sigma_{n'}^A(e_0)=\sigma_{n'}^A(e_1)=\infty.
$$

于是 $\lambda_{n'}(\mathcal R_2)=\infty>5$，定理 3 才证明候选集合等于 $\{a,b\}$。

### 8.8 输入完整、节点状态与选择历史就绪是三个命题

定理 3 只证明时间 $\theta$ 的候选节点和每个候选节点的完整纤维已经确定。若共同式 (23) 使用 $q_v^\theta$ 或 $\widetilde q_{v,\theta}$，还必须先知道 $q_v^\theta$。

任取一个节点事件子集：

$$
\mathsf{Done}\subseteq\mathcal E_x^{\mathrm{node}},
$$

对 $v\in V$ 与 $\theta\in\mathbb N$ 定义状态前驱集合：

$$
\operatorname{StatePred}(v,\theta)
=
\{(v,r)\in\mathcal E_x^{\mathrm{node}}\mid r<\theta\}.
$$

定义：节点 $v$ 在时间 $\theta$ 的旧状态关于 $\mathsf{Done}$ **就绪**，当且仅当：

$$
\operatorname{StatePred}(v,\theta)
\subseteq\mathsf{Done}.
$$

$\operatorname{StatePred}(v,\theta)$ 索引的共同式 (25) 按 $r$ 递增组成第 6 节状态序列的完整前缀；上述包含关系成立时，该前缀已经到达唯一的 $q_v^\theta$。

再任取一个区域选择事件子集：

$$
\mathsf{Selected}\subseteq\mathcal E_x^{\mathrm{sel}}.
$$

对区域 $j$ 定义选择历史前驱集合：

$$
\operatorname{HistPred}(j,\theta)
=
\{(j,r)\in\mathcal E_x^{\mathrm{sel}}\mid r<\theta\}.
$$

定义区域 $j$ 在时间 $\theta$ 的旧选择历史关于 $\mathsf{Selected}$ **就绪**，当且仅当：

$$
\operatorname{HistPred}(j,\theta)
\subseteq\mathsf{Selected}.
$$

候选集合为空的时间只应用恒等规则，不产生区域选择事件；因此，上述集合恰好索引所有真正改变或读取历史的较早选择作用。包含关系成立时，这些步骤按时间组成唯一的 $y_j^\theta$。

所以，对区域选择事件 $(j,\theta)\in\mathcal E_x^{\mathrm{sel}}$，一个统一而保守的求值条件是：

1. $\lambda_n(\mathcal R_j)>\theta$；
2. 每个 $v\in\mathcal C_{j,\theta}$ 的旧状态关于当前已完成节点事件集合 $\mathsf{Done}$ 就绪；
3. $\operatorname{HistPred}(j,\theta)\subseteq\mathsf{Selected}$；
4. 每个候选描述量已经按共同式 (23) 求出；
5. $(j,\theta)$ 尚未应用过共同式 (24)。

当 $\tau_j=0$ 时，描述量本身不读取节点状态，可以先求描述量，再等待节点状态与选择历史就绪后选择、采用状态和执行完整函数。这种提前求值不会改变共同式 (21)--(29) 与本篇式 (30) 定义的结果。

## 9. 规范记录的合法阶段化暴露

第 6 节按逻辑时间递增定义唯一结果。本节在同一份规范记录上安排四类作用进入递增子集的阶段。每个截面同时携带已经出现的外部记录、内部消息、作用值与封闭下界，因此构成一族带证书的过滤。附录 S.9 再说明具体求值过程怎样精化到这种数学轨迹。

### 9.1 阶段化暴露轨迹

对四类作用分别取阶段秩函数，并定义：

$$
\begin{aligned}
\alpha_P&:\mathscr V_x^P\to\overline{\mathbb N},
&\mathsf P_n&=\{\xi\in\mathscr V_x^P\mid\alpha_P(\xi)\le n\},\\
\alpha_S&:\mathscr V_x^S\to\overline{\mathbb N},
&\mathsf S_n&=\{\xi\in\mathscr V_x^S\mid\alpha_S(\xi)\le n\},\\
\alpha_U&:\mathscr V_x^U\to\overline{\mathbb N},
&\mathsf U_n&=\{\xi\in\mathscr V_x^U\mid\alpha_U(\xi)\le n\},\\
\alpha_F&:\mathscr V_x^F\to\overline{\mathbb N},
&\mathsf F_n&=\{\xi\in\mathscr V_x^F\mid\alpha_F(\xi)\le n\}.
\end{aligned}
\tag{39}
$$

四个集合分别索引已经确定的准备、选择、状态采用与完整输出作用。阶段秩给出作用进入当前过滤截面的先后；逻辑时间仍由作用自身的最后一个坐标给出。

沿用第 6.4 节的规范调用标签 $\operatorname{Lab}_P,\operatorname{Lab}_S,\operatorname{Lab}_U,\operatorname{Lab}_F$。其中 $P,S$ 的标签同时保存输入和结果，$U,F$ 的标签为结果；各自的结果投影仍是 $\mathcal T_x^{\mathrm{act}}$。

阶段 $n$ 的函数值就是四个标签函数在 $\mathsf P_n,\mathsf S_n,\mathsf U_n,\mathsf F_n$ 上的限制。作用首次进入时增加相应规范标签；第 9.2--9.3 节的条件保证该标签的全部自变量已经属于更早截面。

把一个阶段截面的全部数据打包为：

$$
\begin{aligned}
\Xi_n=\bigl(&E_n,H_n,
\sigma_n^{\mathrm{in}},\sigma_n^A,
\mathsf P_n,\mathsf S_n,\mathsf U_n,\mathsf F_n,\\
&\operatorname{Lab}_P|_{\mathsf P_n},
\operatorname{Lab}_S|_{\mathsf S_n},
\operatorname{Lab}_U|_{\mathsf U_n},
\operatorname{Lab}_F|_{\mathsf F_n}\bigr).
\end{aligned}
$$

第 8 节的记录链、下界函数、式 (39) 的四条作用链及上述标签限制合在一起，称为一条**阶段化暴露轨迹**：

$$
\boldsymbol\Xi=(\Xi_n)_{n\in\mathbb N}.
$$

其中 $\Xi_n$ 是一个过滤截面，$\boldsymbol\Xi$ 是整条带阶段索引的轨迹。

每条实际消息都有唯一的源完整输出作用。定义：

$$
g_F:M^*\to\mathscr V_x^F,
\qquad
g_F(m)=F_{\operatorname{src}(\operatorname{edge}(m)),\operatorname{send}(m)}.
$$

定义源作用已经进入截面的消息集合：

$$
M_n^{\mathrm{src}}
=g_F^{-1}(\mathsf F_n),
\qquad
H_n\subseteq M_n^{\mathrm{src}}
\qquad(n\in\mathbb N).
\tag{40}
$$

每条实际输出记录也有唯一的源完整输出作用。令：

$$
g_Z:Z^*\to\mathscr V_x^F,
\qquad
g_Z(z)=
F_{\varepsilon(\operatorname{outport}(z)),\operatorname{outtime}(z)},
$$

并定义当前已经确定的输出集合：

$$
Z_n^F=g_Z^{-1}(\mathsf F_n).
$$

式 (40) 允许一个 $F$ 标签先进入截面，其内部消息随后进入 $H$；每条消息进入 $H$ 时，其源 $F$ 已经属于同一截面。输出由 $Z_n^F$ 随源 $F$ 一起确定。

定义关系：

$$
\operatorname{LegalExposure}_{\mathcal T_x}(\boldsymbol\Xi),
$$

它成立，当且仅当 $\mathsf P_0=\mathsf S_0=\mathsf U_0=\mathsf F_0=\varnothing$，并且对每个阶段 $n$ 都满足：

1. $\operatorname{ValidSeal}_{\mathcal T_x} (E_n,H_n;\sigma_n^{\mathrm{in}},\sigma_n^A)$；
2. 式 (34) 的封闭下界单调性；
3. 式 (40) 的源事件约束；
4. 第 9.2 节的 $P,S$ 首次进入条件；
5. 第 9.3 节的 $U,F$ 首次进入条件。

称满足这个关系的 $\boldsymbol\Xi$ 为一条**合法阶段化暴露轨迹**。第 9.6 节给出从状态前缀和消息公开推出新边下界的构造。

称合法暴露轨迹**完整**，当且仅当存在 $N\in\mathbb N$ 使：

$$
\begin{aligned}
E_N&=E_x,
&H_N&=M^*,\\
\mathsf P_N&=\mathscr V_x^P,
&\mathsf S_N&=\mathscr V_x^S,\\
\mathsf U_N&=\mathscr V_x^U,
&\mathsf F_N&=\mathscr V_x^F.
\end{aligned}
$$

在第 8.8 节的状态与历史就绪关系中，以下分别取 $\mathsf{Done}=\{(v,\theta)\mid U_{v,\theta}\in\mathsf U_n\}$ 与 $\mathsf{Selected}=\{(j,\theta)\mid S_{j,\theta}\in\mathsf S_n\}$。

### 9.2 合法准备与合法选择

定义阶段 $n$ 到 $n+1$ 的四个增量：

$$
\Delta\mathsf P_n=\mathsf P_{n+1}\setminus\mathsf P_n,
\qquad
\Delta\mathsf S_n=\mathsf S_{n+1}\setminus\mathsf S_n,
$$

$$
\Delta\mathsf U_n=\mathsf U_{n+1}\setminus\mathsf U_n,
\qquad
\Delta\mathsf F_n=\mathsf F_{n+1}\setminus\mathsf F_n.
$$

每个增量的前提均在截面 $\Xi_n$ 上检查。这样，一条作用边的起点与终点至少分属相邻的两个截面。

作用 $P_{v,\theta}$ 可以属于 $\Delta\mathsf P_n$，当且仅当：

1. $\lambda_n(v)>\theta$；
2. 每个更早的实际节点事件 $(v,r)$ 都满足 $U_{v,r}\in\mathsf U_n$。

进入时，以 $B^{(n)}_{v,\theta}$ 和 $q_v^\theta$ 求出 $h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta}$。引理 2 保证这些值等于第 6 节的相应坐标。

作用 $S_{j,\theta}$ 可以属于 $\Delta\mathsf S_n$，当且仅当：

1. $\lambda_n(\mathcal R_j)>\theta$；
2. 每个 $v\in\mathcal C_{j,\theta}$ 都满足 $P_{v,\theta}\in\mathsf P_n$；
3. 每个更早的实际选择事件 $(j,r)$ 都满足 $S_{j,r}\in\mathsf S_n$。

这次选择把完整函数族：

$$
(d_{v,\theta})_{v\in\mathcal C_{j,\theta}}
$$

与旧选择历史 $y_j^\theta$ 一次交给共同式 (24)，由此共同产生激活集合、局部控制族与下一选择历史。

若 $\mathcal C_{j,\theta}=\varnothing$，共同式 (24) 的恒等分支直接传递历史；相应坐标不属于 $\mathscr V_x^S$。

### 9.3 合法状态采用与完整输出

若 $v\in\mathcal C_{j,\theta}$，作用 $U_{v,\theta}$ 可以属于 $\Delta\mathsf U_n$，当且仅当：

1. $P_{v,\theta}\in\mathsf P_n$；
2. $S_{j,\theta}\in\mathsf S_n$；
3. 每个更早的实际节点事件 $(v,r)$ 都满足 $U_{v,r}\in\mathsf U_n$。

进入时按共同式 (25a)、(25) 确定本次计算快照与下一持久状态。不同节点拥有不同的状态坐标，因此同一区域的多个 $U$ 可以在选择以后进入不同阶段；同一节点的 $U$ 按逻辑时间递增。

若 $v\in\mathcal A_{j,\theta}$，作用 $F_{v,\theta}$ 可以属于 $\Delta\mathsf F_n$，当且仅当 $U_{v,\theta}\in\mathsf U_n$。它进入时应用共同式 (26)，并由共同式 (27)--(28) 派生实际消息与输出。派生消息从这一阶段起属于 $M^{\mathrm{src}}$，再依式 (40) 进入某个当前或后续的 $H$ 截面。

### 9.4 作用值、暂存值与规范坐标

固定 $v\in\mathcal C_{j,\theta}$。纤维关闭以后，$h_{v,\theta}$ 已具有唯一值；旧状态确定以后，$\widetilde q_{v,\theta}$ 与三个描述量也具有唯一值。具体求值过程可以暂存这些值。过滤截面只在相应作用满足第 9.2--9.3 节条件时把它们收入规范标签限制。

由此得到一条简单的封闭原则：

- 后续状态只读取已经属于 $\mathsf U_n$ 的前驱状态；
- 选择只读取已经属于 $\mathsf P_n$ 的完整候选描述族；
- 完整输出只读取已经属于 $\mathsf U_n$ 的计算快照；
- 内部消息只从已经属于 $\mathsf F_n$ 的源作用进入 $H_n$。

### 9.5 有效下界约束消息阶段秩

若有效值 $\sigma_n^A(a)=b$，则式 (33) 要求每个满足：

$$
\operatorname{edge}(m)=a,
\qquad
\operatorname{time}(m)<b
$$

的消息都属于 $H_n$，即 $\alpha_M(m)\le n$。所以这样的消息不可能在更晚阶段首次进入 $H$。

阶段秩不必随逻辑到达时间递增；它只受已经给出的有效下界约束。

### 9.6 边下界怎样由上游完成推出

对 $v\in V$ 与 $b\in\mathbb N$ 定义谓词：

$$
\begin{aligned}
\operatorname{DoneTo}_n(v,b)
\Longleftrightarrow {}&
\lambda_n(v)\ge b\\
&{}\land
\{U_{v,r}\mid(v,r)\in\mathcal E_x^{\mathrm{node}},\ r<b\}
\subseteq\mathsf U_n\\
&{}\land
\{F_{v,r}\in\mathscr V_x^F\mid r<b\}
\subseteq\mathsf F_n.
\end{aligned}
\tag{41}
$$

谓词 $\operatorname{DoneTo}_n(v,b)$ 同时覆盖时间小于 $b$ 的输入纤维、状态采用前缀与实际完整输出前缀。

若 $\operatorname{DoneTo}_n(v,b)$ 成立，则该节点时间小于 $b$ 的全部状态采用与实际完整输出作用均已进入截面。对任意 $a\in\operatorname{Out}(v)$，以后由该节点新增的完整输出作用所产生的消息，其到达时间不小于：

$$
b+\delta(a).
$$

定义消息齐备的完成谓词：

$$
\begin{aligned}
\operatorname{PublishedDoneTo}_n(v,b)
\Longleftrightarrow {}&
\operatorname{DoneTo}_n(v,b)\\
&{}\land
\{m\in M^*\mid \operatorname{src}(\operatorname{edge}(m))=v,\quad
\operatorname{send}(m)<b\}\subseteq H_n.
\end{aligned}
$$

若 $\operatorname{PublishedDoneTo}_n(v,b)$ 成立，那么：

$$
\sigma_n^A(a)=b+\delta(a)
\tag{42}
$$

是一个有效下界。

事实上，任取 $m\in M^*(a,<b+\delta(a))$，都有 $\operatorname{send}(m)<b$，所以其源 $F$ 属于 $\mathsf F_n$，即 $m\in M_n^{\mathrm{src}}$。附加条件给出 $m\in H_n$，再用式 (33) 即得结论。

式 (42) 把状态采用前缀、源 $F$ 作用和消息进入 $H$ 的三个条件合成一项边下界证书。

### 9.7 一条顺序参考轨迹

> [!proposition] 命题 4：完整合法顺序参考轨迹存在
> 对任意固定规格与输入 $x$，至少存在一条完整合法阶段化暴露轨迹。

**证明。** 令全部外部记录从阶段 $0$ 起属于 $E_n$。从四个空作用集合与 $H_0=\varnothing$ 开始，依次处理 $\theta=0,1,\ldots,\Theta_{\max}$。对每个时间依次用四次阶段转移加入本时间的全部 $P$、全部 $S$、全部 $U$ 和全部实际 $F$。加入 $F$ 后令 $H_{n+1}=M_{n+1}^{\mathrm{src}}$；其余转移保持同一等式。每个阶段都取第 8.3 节由当前 $E_n,H_n$ 定义的最大有效下界 $\widehat\sigma_n^{\mathrm{in}},\widehat\sigma_n^A$。

在加入时间 $\theta$ 的 $P$ 以前，所有更小逻辑时间的 $U$ 与实际 $F$ 都已进入。若一条尚未属于 $H_n$ 的消息满足 $\operatorname{time}(m)\le\theta$，则正时延给出 $\operatorname{send}(m)<\theta$；其源 $F$ 已经进入，又由 $H_n=M_n^{\mathrm{src}}$ 得到 $m\in H_n$，矛盾。因此每条入边的最大有效下界严格大于 $\theta$；外部记录已经全部属于 $E_n$，所以输入端口下界为 $\infty$。每个待加入的 $P$ 因而具有关闭纤维与完整状态前缀。

随后，本时间的全部 $P$ 为 $S$ 提供完整描述族，本时间的 $S$ 为全部 $U$ 提供选择结果，本时间的 $U$ 为实际 $F$ 提供计算快照。第 9.2--9.3 节的条件逐项成立。$E_n,H_n$ 只增不减，最大有效下界满足式 (34)，而 $H_n=M_n^{\mathrm{src}}$ 满足式 (40)。最后在某个阶段 $N$，四类作用全部进入且 $H_N=M^*$。对所有 $n\ge N$ 保持阶段 $N$ 的截面，便得到定义在整个 $\mathbb N$ 上的完整轨迹。$\square$

命题 4 给出一条基准轨迹；其他合法轨迹可以同时加入任意多个已经满足前提的作用。

### 9.8 完整暴露的终值

> [!theorem] 定理 5：规范记录的完整暴露与次序无关
> 任取两条从相同固定规格与输入 $x$ 开始的完整合法阶段化暴露轨迹。它们可以具有不同阶段秩和中间子集，但在各自完整阶段暴露相同的 $E_x,M^*,Z^*$ 以及全部 $P,S,U,F$ 标签；忽略阶段秩以后，终端所暴露的规范记录都是同一个 $\mathcal T_x$。

**证明。** 完整性给出 $E_N=E_x$、$H_N=M^*$ 以及四类作用集合的完整定义域。第 9.1 节把每个阶段的函数值定义为固定规范标签函数在相应子集上的限制，所以完整定义域上的限制就是标签函数本身，并且 $Z_N^F=Z^*$。空纤维和空候选集合分别由共同式 (25) 与共同式 (24) 的恒等分支补齐状态坐标。阶段秩只改变限制扩大的先后。$\square$

定理 5 给出固定 $\mathcal T_x$ 上的过滤唯一性。附录 S.9 用精化映射把具体求值记录连接到这里的规范标签与阶段截面。

### 9.9 三个派生的节点级公开视图

从四类作用截面可以取出三个较粗的索引集合：

$$
\begin{aligned}
\mathsf{Prepared}_n
&=\{(v,\theta)\in\mathcal E_x^{\mathrm{node}}
\mid P_{v,\theta}\in\mathsf P_n\},\\
\mathsf{Selected}_n
&=\{(j,\theta)\in\mathcal E_x^{\mathrm{sel}}
\mid S_{j,\theta}\in\mathsf S_n\},\\
\mathsf{Completed}_n
&=\{(v,\theta)\mid
(v,\theta)\in\mathcal E_x^{\mathrm{node}},\\
&\qquad U_{v,\theta}\in\mathsf U_n,
(v\notin\mathcal A_{\rho(v),\theta}
\ \lor\ F_{v,\theta}\in\mathsf F_n)\}.
\end{aligned}
$$

$\mathsf{Prepared}_n$ 表示本地准备标签已经进入，$\mathsf{Selected}_n$ 表示一次区域共同选择的全部输出已经进入，$\mathsf{Completed}_n$ 表示节点的状态采用已经进入，并且激活节点的完整输出也已经进入。它们由 $\Xi_n$ 唯一确定，适合陈述节点级的公开进度。

细粒度截面还保留两项派生视图未表达的信息：$U$ 与 $F$ 可以分属不同阶段，且一条已由 $F$ 产生的消息可以在更晚阶段进入 $H$。因此，状态批、完整输出批和消息公开分别直接使用 $\mathsf U_n,\mathsf F_n,H_n$ 计量。

## 10. 一次计算产生的事件 DAG

第 6.4 节已经从完整记录中取出 $P,S,U,F$ 四类作用。本节用有向边记录它们之间的直接函数自变量依赖。所得图刻画一次具体输入实际产生的因果结构；第 8 节的封闭下界则作为作用进入过滤截面的证书。

### 10.1 函数作用事件的集合

固定输入 $x$ 及其完整记录 $\mathcal T_x$，取第 6.4 节的有限不交并 $\mathscr V_x^{\mathrm{ev}}$ 作为顶点集合。

令：

$$
\mathscr A_x^{\mathrm{ev}}
\subseteq
\mathscr V_x^{\mathrm{ev}}
\times
\mathscr V_x^{\mathrm{ev}}
$$

是恰好由第 10.2--10.4 节所列有序对组成的关系；除这些小节列出的有序对以外，不加入其他边。定义事件图：

$$
\mathscr G_x^{\mathrm{ev}}
=
(\mathscr V_x^{\mathrm{ev}},\mathscr A_x^{\mathrm{ev}}).
$$

### 10.2 同一时间内的依赖边

由共同教材 §7.1，实际候选的 $P$ 同时通向区域的 $S$ 和本节点的 $U$，$S$ 也通向 $U$。若该候选激活，三者又都直接通向它的 $F$。例如控制量直接来自 $S$，即使计算快照相同，控制改变也可以改变消息值。

### 10.3 节点状态与选择历史的跨时间依赖

只连接相邻实际事件。节点上从前一次 $U$ 连到下一次 $P$，区域上从前一次 $S$ 连到下一次 $S$。所以两个实际事件之间可以隔着任意多的空时间。第 8.8 节的状态与历史前缀正好为这些边提供已经确定的值。

### 10.4 消息依赖

发送者的 $F$ 连到接收者的 $P$。第 6.5 节证明所有消息都在本切面内到达，故此处每条实际消息都有接收作用。消息的阶段秩在两端作用之外另行记录，用于证明完整纤维何时可以进入准备。

### 10.5 事件图无环

先在 $\mathscr V_x^{\mathrm{ev}}$ 上定义时间函数，使每个形式符号的时间都是其第二个下标：

$$
\operatorname{etime}(P_{v,\theta})
=\operatorname{etime}(U_{v,\theta})
=\operatorname{etime}(S_{j,\theta})
=\operatorname{etime}(F_{v,\theta})
=\theta.
$$

再定义阶段函数：

$$
p(P_{v,\theta})=0,
\qquad
p(S_{j,\theta})=1,
\qquad
p(U_{v,\theta})=2,
\qquad
p(F_{v,\theta})=3.
$$

对每个事件顶点 $\xi\in\mathscr V_x^{\mathrm{ev}}$ 定义秩：

$$
\operatorname{rank}(\xi)
=
(\operatorname{etime}(\xi),p(\xi))
\in\mathbb N\times\{0,1,2,3\}.
\tag{43}
$$

这个秩由事件坐标固定，只用于证明无环；阶段化暴露另由 $\alpha_E,\alpha_M,\alpha_P,\alpha_S,\alpha_U,\alpha_F$ 给出。

共同定理 4 立即给出事件图无环。这里空间图无环用于取得最后切面，函数作用图无环还依赖正时延和作用顺序。它们也都没有要求区域商图无环。

### 10.6 区域商图可以有环

只为研究区域布局，定义关系：

$$
Q_\rho
=
\{(j,j')\in J\times J
\mid j\ne j',
\ \exists a\in A:
\rho(\operatorname{src}(a))=j,
\rho(\operatorname{dst}(a))=j'\}.
\tag{44}
$$

称 $(J,Q_\rho)$ 为区域商图，用于记录区域之间的边关系。

$\mathcal R_j$ 本身只是一个节点子集。如果把 $G$ 中起点和终点都位于 $\mathcal R_j$ 的边取出来，就得到 $G$ 在该子集上的诱导子图；由于 $G$ 已经是 DAG，这个诱导子图自动无环，不需要再加一条“区域诱导子图无环”公理。与此不同，式 (44) 把每个节点子集收缩成一个点，所得区域商图可以有环。

即使固定节点图是路径：

$$
u\longrightarrow v\longrightarrow w,
$$

只要 $u,w\in\mathcal R_0$ 且 $v\in\mathcal R_1$，区域商图就含有：

$$
0\longrightarrow1\longrightarrow0.
$$

这不构成函数作用事件图中的有向环。即使某次计算确实沿这两条空间边依次产生消息，每条消息依赖边也会因 $\delta(a)>0$ 而严格增加逻辑时间。若第一条消息由逻辑时间 $\theta$ 的节点事件产生，那么返回区域 $0$ 时，对应的节点事件与区域选择事件具有某个逻辑时间 $\theta'>\theta$。选择历史只给同一个 $j$ 的选择事件增加跨时间边，不增加式 (44) 的跨区域边。本文因此不要求区域商图无环。

### 10.7 因果链与联合求值

同一节点相邻时间的边

$$
U_{v,\theta}\longrightarrow P_{v,\theta'}
$$

规定后一作用读取前一作用留下的持久状态。对一个递增时间集合 $\Theta=\{\theta_1<\cdots<\theta_k\}$，这组边形成一条状态递归。下面先定义这类递归的一般联合契约。

固定非空状态集合 $\mathsf Q$、驱动集合 $\mathsf Z_1,\ldots,\mathsf Z_k$ 和全函数：

$$
T_i:\mathsf Q\times\mathsf Z_i\longrightarrow\mathsf Q
\qquad(1\le i\le k).
$$

从 $q_0\in\mathsf Q$ 与 $(z_i)_{i=1}^k$ 出发，递归定义 $q_i=T_i(q_{i-1},z_i)$。由此得到参考状态转导：

$$
\begin{aligned}
\operatorname{StatePath}_{\Theta}
&:\mathsf Q\times\prod_{i=1}^{k}\mathsf Z_i
\longrightarrow\mathsf Q^{\{0,\ldots,k\}},\\
\operatorname{StatePath}_{\Theta}
(q_0,(z_i)_{i=1}^{k})
&=(q_i)_{i=0}^{k}.
\end{aligned}
$$

同类型全函数

$$
\mathcal K^{\mathrm{state}}_{\Theta}:
\mathsf Q\times\prod_{i=1}^{k}\mathsf Z_i
\longrightarrow\mathsf Q^{\{0,\ldots,k\}}
$$

满足

$$
\mathcal K^{\mathrm{state}}_{\Theta}
=\operatorname{StatePath}_{\Theta}
$$

时，称为这条递归的**精确因果状态契约**。它从左边界状态和整段已经确定的驱动量返回全部中间状态与右边界状态；等式在整个定义域上成立。

因此，事件 DAG 给出规范上的偏序，联合函数给出这张偏序的一种求值方式。一次具体联合调用经过精化以后可以对应许多个 $P,U$，也可以同时对应其后的 $F$。内部的状态边仍保留在规范记录中，而联合调用在外层只占一个求值块。

哪些作用计入主要成本、哪些递归具有状态块、哪些状态与完整输出可以融合，都由附加的函数类与联合求值契约给出。[[timed-dag-chunk-prefill-learning-note|分块预填充教材]] 在本节事件 DAG 上定义这些契约，并分别计量状态批、完整输出批与自适应阶段。

## 11. 在逻辑时间切面停止与继续

### 11.1 完整记录的左前缀

设 $0\le b\le\Theta_{\max}+1$。由共同推论 2，$\mathcal T_x$ 在 $b$ 的限制为 $\mathcal T_{x,<b}$。它包含按发送时间截取的消息和到 $b$ 为止的节点状态与选择历史。第 9 节的一个阶段可能已求出部分右侧坐标，却缺少左侧 Full，因而不一定是完整前缀。


### 11.2 跨越切面的内部消息

定义：

$$
W_b
=
\{m\in M^*\mid
\operatorname{send}(m)<b
\le\operatorname{time}(m)\}.
\tag{45}
$$

$W_b$ 中的每条消息都已经由某个满足 $\theta<b$ 的完整输出作用事件 $F_{v,\theta}$ 产生，但它到达的完整时间纤维位于切面右侧。丢掉 $W_b$ 会改变未来某些共同式 (21)。

### 11.3 切面状态、未来输入和输出前缀

第 6 节的 $q_v^b$ 正好是节点 $v$ 完成所有满足 $\theta<b$ 的状态采用作用事件 $U_{v,\theta}$ 以后、处理逻辑时间 $b$ 的任何节点事件以前的状态。

同样，$y_j^b$ 是区域 $j$ 完成所有满足 $\theta<b$ 的选择作用事件以后、处理时间 $b$ 的任何区域选择事件以前的历史；候选为空的时间只作恒等传递。

定义未来外部输入记录：

$$
E_{\ge b}
=
\{e\in E_x\mid\operatorname{time}(e)\ge b\},
$$

以及已经产生的外部输出前缀：

$$
Z_{<b}
=
\{z\in Z^*\mid\operatorname{outtime}(z)<b\}.
$$

定义切面上的未来计算状态：

$$
Q_b
=
\left(
b,
(q_v^b)_{v\in V},
(y_j^b)_{j\in J},
W_b
\right).
\tag{46}
$$

$Z_{<b}$ 不影响未来节点计算；若要在恢复后重建完整多端口输出记录，则还要保存 $Z_{<b}$ 或保存“这些输出已被外部可靠接收”的等价证据。


### 11.4 分段继续定理

> [!theorem] 定理 6：规范左前缀上的继续等于一次算完
> 从 $Q_b$ 和 $E_{\ge b}$ 恢复，所得后缀与原记录在 $[b,\Theta_{\max}+1)$ 的所有作用、消息、输出及到终点为止的状态逐坐标相同。

**证明。** 共同定理 5、6 适用于这两个相邻区间。所有早于 $b$ 产生且还能进入右侧纤维的消息恰为式 (45) 的 $W_b$。由定理 1，终点没有在途消息或更晚输入，故区间复合已覆盖整个计算。若 $b$ 就是终点，第二段为空，结论仍成立。$\square$

### 11.5 区间转导与记录粘合

取共同教材 §8.4--8.5 的 $\operatorname{Reach}_a,\operatorname{Adm}_{a,b},\Phi_{a,b}$ 与 $\odot_b$。在本篇，终点以后的区间输入为空，转导仍保留恰当的绝对时间。对给定输入沿 $a\le b\le c$ 分块，返回的区间记录为

$$
\mathcal U_{x,[a,c)}=\mathcal U_{x,[a,b)}\odot_b\mathcal U_{x,[b,c)}.
$$

例如在第 7 节时间 $5$ 之前停下，所有恰在 $5$ 到达的旧消息都属于 $W_5$。它们参与右段的共同选择，只在左段记一次发送。若只检查最终输出而漏掉这组消息，就不能据此断言中间切面相同。

## 12. 从规范记录到联合求值的层次

### 12.1 区域前沿由最慢成员决定

由式 (36)，对每个 $v\in\mathcal R_j$：

$$
\lambda_n(\mathcal R_j)\le\lambda_n(v).
$$

例如成员前沿分别为 $100,96,17$ 时，区域前沿是 $17$。前两个节点已经能够证明更远时间的纤维完整，但整个区域在时间不小于 $17$ 处仍可能新增候选成员。

这个最小值决定整个区域当前可以共同使用的时间范围。

### 12.2 当前已经关闭的区域时间集合

任取 $c_j\in\mathbb N$，并要求 $0\le c_j\le\Theta_{\max}+1$；把它作为本次要研究的时间区间左端点。定义：

$$
\mathcal W_{j,n}
=
\{\theta\in[c_j,\Theta_{\max}+1)
\mid
\theta<\lambda_n(\mathcal R_j),
\ \mathcal C_{j,\theta}\ne\varnothing\}.
\tag{47}
$$

对每个 $\theta\in\mathcal W_{j,n}$，定理 3 已经固定候选集合。这一步只确定了该处理哪些候选。要从 $c_j$ 开始整段求值，还须取得各节点的完整纤维、左边界节点状态和区域选择历史，并满足第 10.7 节的精确因果状态契约。若下一段的纤维先到齐而上一段的末状态还未知，下一段仍须等候。

### 12.3 区域拓扑次序

若式 (44) 的 $(J,Q_\rho)$ 无环，可以选择一个区域全序，使每条商图边的起点排在终点以前；这样的全序称为区域拓扑序。其存在性可对 $|J|$ 归纳证明：有限 DAG 至少有一个无入边顶点；先把该顶点排在最前，删除后对剩余图重复。

区域拓扑序给出跨区域的方向约束。若区域内部也没有消息边，前一区域的完整区间输出就能成为后一区域的全部关闭输入，从而构造整区域时间块；区域内边不能因式 (44) 省略自边而被忽略。一般区域划分可以先保留自边、求区域强连通分量，再沿缩点图处理窗口，分量内部使用安全的因果递归。完整定义、正确性证明及其在严格分层时的自动退化见 [分块教材 §6.5--6.8](timed-dag-chunk-prefill-learning-note.md#65-保留完整区域的静态分量)。

这种静态分析使用拓扑与区域归属，不预知本次选择；整块结论不要求所有路径总时延相同。它与立即消费安全前缀的最大前沿策略具有不同的等待规则，二者均须精化到第 6 节的直接语义和第 10 节事件 DAG。

### 12.4 两种联合求值等式

固定 $k\in\mathbb N_{>0}$。对每个 $\ell\in\{1,\ldots,k\}$，给定集合 $X_\ell,Y_\ell$ 和函数：

$$
f_\ell:X_\ell\to Y_\ell.
$$

再给定两个集合 $W_{\mathrm{in}},W_{\mathrm{out}}$。若要用一个联合函数代替逐项求值，至少要构造三个有明确类型的函数：

$$
\operatorname{Pack}:
\prod_{\ell=1}^{k}X_\ell
\to W_{\mathrm{in}},
$$

$$
\mathcal K:W_{\mathrm{in}}\to W_{\mathrm{out}},
$$

$$
\operatorname{Unpack}:
W_{\mathrm{out}}
\to\prod_{\ell=1}^{k}Y_\ell,
$$

并证明对所有 $(z_\ell)_{\ell=1}^{k}\in\prod_{\ell=1}^{k}X_\ell$：

$$
\operatorname{Unpack}
\left(
\mathcal K(\operatorname{Pack}((z_\ell)_{\ell=1}^{k}))
\right)
=
\left(f_\ell(z_\ell)\right)_{\ell=1}^{k}.
\tag{48}
$$

式 (48) 适合全部输入坐标已经分别确定的逐坐标函数，例如一组 $F$ 作用。状态递归采用第 10.7 节的因果形式。固定非空状态集合 $\mathsf Q$、驱动集合 $(\mathsf Z_\theta)_{\theta\in[b,c)}$ 和全函数：

$$
T_\theta:\mathsf Q\times\mathsf Z_\theta\longrightarrow\mathsf Q
\qquad(b\le\theta<c).
$$

给定左边界状态 $q_b\in\mathsf Q$ 和有序驱动族 $(z_\theta)_{\theta\in[b,c)}\in \prod_{\theta\in[b,c)}\mathsf Z_\theta$，参考递归定义：

$$
q_{\theta+1}=T_\theta(q_\theta,z_\theta),
\qquad b\le\theta<c.
$$

相应的参考转导与精确因果联合函数具有共同类型：

$$
\operatorname{StatePath}_{[b,c)},
\mathcal K^{\mathrm{state}}_{[b,c)}:
\mathsf Q\times\prod_{\theta\in[b,c)}\mathsf Z_\theta
\longrightarrow
\prod_{\theta\in[b,c+1)}\mathsf Q.
$$

精确因果状态契约要求：

$$
\begin{aligned}
&\mathcal K^{\mathrm{state}}_{[b,c)}
(q_b,(z_\theta)_{\theta\in[b,c)})\\
&\qquad=(q_\theta)_{\theta\in[b,c+1)}\\
&\qquad=\operatorname{StatePath}_{[b,c)}
(q_b,(z_\theta)_{\theta\in[b,c)}).
\end{aligned}
$$

中间状态由联合函数内部产生。分块教材的 BatchState 同时保留相应规范作用标签，其状态轨迹投影满足本节等式。定理 3 提供关闭输入域，式 (48) 与上述等式分别给出逐坐标联合求值和因果递归的精确性条件。

### 12.5 五层研究顺序

可以把后续工作分成五层：

1. **语义层**：第 1--6 节定义映射 $x\mapsto\mathcal T_x$；
2. **作用层**：第 6.4 与第 10 节给出 $P/S/U/F$ 和事件 DAG；
3. **过滤层**：第 8--9 节定义合法暴露、关闭条件和派生进度视图；
4. **契约层**：式 (48)、因果状态等式及分块续篇定义精确联合函数；
5. **成本层**：选定计算模型以后研究块数、工作量、跨度和设备测量。

区域划分给出共同选择边界，函数类给出可用的联合契约。[[timed-dag-chunk-prefill-learning-note|分块预填充续篇]] 以本教材的作用 DAG 和过滤为规范基础，构造契约相对的最大前沿递归。

## 13. 定义边界与推广范围

本节按前提说明各项结论的适用范围。

### 13.1 允许固定节点图有环，但仍保持正时延

若删除第 2.2 节“固定图无环”的条件，而仍保持每条边 $\delta(a)>0$，则对任意固定有限时间上界 $B$，按 $\theta=0,\ldots,B$ 的递归仍然唯一，因为当前消息只能影响更大时间。

但一次完整运行可能沿有向环不断产生更大时间的消息，不再具有式 (19) 的全局有限上界。因此要改为研究：给定有限逻辑时间切面，是否能在有限工作后完成该切面。定理 1 的“整个运行有限”部分不能原样保留。

续篇 [[positive-delay-graph-finite-cut-learning-note|《正时延有向图的有限切面语义》]] 以相容的有限切面记录定义这一推广，证明封闭下界、分段继续与切面复合；限制到有限输入的 DAG 时得到本文的完整记录。

### 13.2 正时延前提不能直接删除

正时延保证当前输出只影响更晚时间。作为对照，若某条边满足 $\delta(a)=0$，时间 $\theta$ 的完整输出可能立即改变同一时间的输入纤维。共同式 (29) 失效，事件秩可能从阶段 $3$ 指回同一时间的阶段 $0$。

因此不能只把 $0$ 填入现有 $\delta$ 而继续使用当前递归与证明。

### 13.3 节点内部异步计算

在完整纤维已经确定后，一个节点可以把 $\operatorname{Agg}$、$\operatorname{Upd}$、读取函数和 $\operatorname{Full}$ 分成许多内部步骤。只要存在一个删除这些内部中间量的函数，并且删除后得到的本次快照、下一持久状态、消息和输出仍等于第 4--6 节的函数值，这种分解就没有改变正文语义。

若希望在同一逻辑时间的完整纤维尚未确定前，就根据部分原子发布不可撤销状态或图内消息，则已不再实现本文函数。它需要新的节点语义，并必须重新证明候选集合、消息发射和封闭下界之间的关系。

### 13.4 让完整输出改变后续状态或选择

当前共同式 (14) 只允许选择作用读取旧历史、逻辑时间和当前描述量，共同式 (17a) 的 $\operatorname{Next}$ 也只读取声明的控制与本地状态；二者均在不调用 $\operatorname{Full}$ 的条件下确定。若要让 $y_j^{\theta+1}$ 读取某个 $f^A_{v,\theta}$ 或 $f^O_{v,\theta}$，就必须改变共同式 (14)，并把历史更新从当前选择作用中拆出。

另一种扩展是让完整输出写回仅供该节点未来完整计算读取的私有状态；它也超出了共同式 (12) 的值域与当前状态规则，不能把这种递归藏进一个看似无状态写回的全函数。若该状态还影响后续区域选择，则增加了更强的控制反馈。这两种扩展都需要相应的事件边和节点时间块契约。

事件图随后会出现从 $F_{v,\theta}$ 到后续状态或历史更新作用的边。直接语义仍需重新规定更新发生在哪个逻辑时间；第 10 节的依赖图、第 11 节的分段继续，以及“先确定整个时间块的选择、再批量应用 $\operatorname{Full}$”的求值次序都要重新证明。

### 13.5 允许一个节点属于多个选择域

当前满射 $\rho:V\to J$ 保证每个节点恰属一个区域。若一个节点同时参加多个选择，必须定义多个选择结果发生冲突时怎样决定状态采用与完整输出。把 $\rho$ 换成一般关系而不增加冲突规则，不会得到一个完整函数。

## 14. 主要结论与适用范围

本文正文已经给出：

1. 完整输入下有限且唯一的直接语义（定理 1）；
2. 节点时间纤维的关闭条件（引理 2）；
3. 区域候选集合不会再增加的条件（定理 3）；
4. 至少一条完整合法顺序暴露轨迹存在（命题 4）；
5. 规范记录的完整暴露与阶段次序无关（定理 5）；
6. 规范逻辑时间左前缀上的继续等于一次算完（定理 6）；
7. $P/S/U/F$ 四类作用的合法细粒度过滤，以及由它派生的 Prepared/Selected/Completed 视图；
8. 选择历史的唯一递归、跨时间依赖与切面保存；
9. 每次有限运行的规范值与状态依赖事件图无环；
10. 区域商图允许有环，联合求值按附加契约分析。

这些结论分别依赖固定函数、完整纤维、正时延及所声明的联合契约。具体联合算法的工作量和并行深度需使用额外代数结构；实现的精确性按附录 S 的解码与精化等式验证。

## 15. 建议的学习顺序

第一次读第 1--3 节：

1. 独立写出一个 $B_{v,\theta}(E,M)$，确认它怎样保留消息来源，又怎样按目标与时间取出纤维。

第二次读第 4--7 节：

2. 给定一个区域的旧节点状态、旧选择历史与各节点纤维，依次写出 $C,h,\widetilde q,d,(A,(c_v)_{v\in C},y'),O,q^{\mathrm{cmp}},q^{\mathrm{next}}$。
3. 手算第 7.1--7.5 节，解释为什么 $m_0,m_1$ 的发送时间不同而到达时间相同。
4. 用第 7.6--7.9 节检查三个区别：描述量读取与状态采用、节点状态与选择历史、本次计算快照与下一持久状态。再说明局部控制量为什么必须由选择函数显式传给节点。

第三次读第 8--9 节：

5. 从式 (33)--(36) 独立重证引理 2 与定理 3。
6. 构造一个完整时间纤维为空的节点，说明为什么仍需该节点的前沿越过 $\theta$，才能把它从本次候选中排除。随后区分“已固定的规范结果”和“这份结果的合法暴露次序”。

第四次读第 10--12 节：

7. 为第 7.1--7.5 节列出 $P,S,U,F$ 事件顶点，并检查节点状态边、选择历史边和消息边都增加式 (43)。
8. 选择一个切面 $b$，写出 $W_b$，检查丢掉它会使哪个未来完整时间纤维缺元素。
9. 最后研究式 (47)--(48)，区分输入已经关闭、联合求值保持结果与联合算法高效这三个命题。

## 16. 可选的相关材料

本文的数学定义不依赖下列材料。只有在已经能够独立手算第 7 节后，才建议按目的查阅：

- [[timed-dag-chunk-prefill-learning-note|沿用共同语义与本篇的分块预填充、时间块与严格分层区域]]；
- [[positive-delay-graph-finite-cut-learning-note|从共同语义直接出发的正时延有环图、有限切面与强连通分量]]；
- [[settlegraph-learning-note|单次结算 SettleGraph 入门与向本文的受限嵌入]]。

各教材通过共同局部函数、规范结果和明确的记录限制建立对应；具体实例再给出自己的附加条件。

## 附录 H：HST 的指定反向规则（可选）

正文只定义前向函数值、状态、消息与选择，没有定义训练算法。本附录只解释第 7.8 节向量发送例子的一个常用训练约定；不把它扩张成任意图的训练理论。阅读这里需另熟悉可微标量函数与链式法则，不影响正文的阅读前提。

固定一个已经被选中的节点，令 $h,g\in\mathbb R^n$、$p\in[0,1]$，并给定实常数 $\zeta$。符号 $\operatorname{sg}$ 表示如下附加计算约定：前向把输入原样返回，反向把传给该输入的贡献规定为零。定义：

$$
\eta=1+\zeta(p-\operatorname{sg}(p)),
\qquad
\widehat g=h+\eta(g-h).
$$

前向恒有 $\eta=1$，所以 $\widehat g=g$，与 HARD 完全相同。普通函数 $p\mapsto p-p$ 的导数为零。HST 为该表达式另配一个**替代反向规则**。

具体地，设 $u\in\mathbb R^n$ 是从输出传回的向量，内积定义为 $\langle u,w\rangle=\sum_{k=1}^n u_kw_k$。暂把 $h,g,p$ 视为独立输入，上述约定规定传回三者的贡献为：

$$
\bar h=0,\qquad \bar g=u,\qquad
\bar p=\zeta\langle u,g-h\rangle.
$$

再沿生成 $g$ 与 $p$ 的已声明可微运算传播这些贡献。即使 $g$ 本来由 $h$ 算出，$\bar h=0$ 也只指发送表达式的直接路径，不能删除经 $g$ 返回 $h$ 的贡献。离散选中集合本身不按普通导数求导；是否以及怎样给未被选节点梯度、历史写回是否截断梯度，都必须另行声明。

SOFTP 的前向是 $h+p(g-h)$，已经不同于 HARD/HST；在把三个输入视为独立变量时，它有通常的局部导数，不能与上面的替代规则混用。正文的执行顺序、切面继续或 chunk 前向等价也不自动证明反向等价；要比较训练，须固定同一替代规则、状态展开与梯度截断位置，再比较相应反向计算。

## 附录 S：计算机系统词汇与正文数学对象的对应（可选）

本附录只做翻译，不增加正文定理的前提。系统词的含义依赖所选模型；以下对应只适用于本文已经定义的数学对象。

> [!info]- S.1　semantics、logical time、stage 与 visibility
> **semantics（语义）**对应固定规格下由定理 1 唯一确定的映射 $x\mapsto\mathcal T_x$。两个过程“语义相同”表示它们得到相同的 $\mathcal T_x$，或得到事先明确指定的同一投影。
>
> **logical time（逻辑时间）**对应第 2.1 节的 $\theta\in\mathbb N$；内部消息的逻辑到达时间由共同式 (7) 定义。**machine time / wall clock（机器时间、墙钟时间）**若需记录，要另加坐标 $w\in\mathbb R_{\ge0}$。
>
> 若要区分节点逻辑耗时与边上传递耗时，可以另给 $d_{\mathrm{node}}:V\to\mathbb N$ 与 $d_{\mathrm{edge}}:A\to\mathbb N$，使
> $$
> \delta(a)=d_{\mathrm{node}}(\operatorname{src}(a))+d_{\mathrm{edge}}(a)>0.
> $$
> 正文只使用总和，因此这项分解不改变递归。消息的发送时间仍是源节点事件的逻辑时间；若要另行记录节点完成时间或外部值的逻辑可用时间，还需增加相应坐标或输出端口时延。
>
> **stage（阶段）**对应第 8.1 节的索引 $n$。它给出阶段化暴露轨迹中的次序。
>
> 外部输入记录的 **visibility（可见）**对应 $\alpha_E(e)\le n$，内部消息的 **visibility / publication（可见、公开）**对应 $\alpha_M(m)\le n$。消息还须满足式 (40) 的源 $F$ 作用约束。外部输出记录在阶段 $n$ 已经确定对应 $z\in Z_n^F$。
>
> 本文只有一个全局 $H_n$。若不同消费者可以在不同阶段得到同一消息，可通过增加消费者坐标并定义 $H_{c,n}$ 扩展模型。

> [!info]- S.2　message、port、bucket 与 channel identity
> **message（消息）**的类型是 $m=(\mathrm{msg},\eta,a,y)\in\mathsf{Msg}$；一次输入实际产生的消息构成 $M^*\subseteq\mathsf{Msg}$。payload 只对应 $y$，发送时间 $\eta$ 和边 $a$ 也是消息坐标。
>
> 在完整语义中，**produced / generated（产生）**对应 $m\in M^*$；在阶段 $n$，源事件已经完成对应 $m\in M_n^{\mathrm{src}}$。它仍不推出 $m\in H_n$。
>
> **input/output port（输入、输出端口）**对应 $\mathsf I,\mathsf O$ 与共同式 (2)。端口不向拓扑中增加节点；多个端口可以属于同一节点。
>
> **bucket / input bucket / time bucket（输入桶、时间桶）**严格对应共同式 (8) 的纤维 $B_{v,\theta}(E,M)$。在完整语义里，共同式 (21) 把它实例化为 $B_{v,\theta}$。
>
> **channel identity（通道身份）**对应内部消息保留的边坐标 $a$；外部输入来源对应端口坐标 $i$。$\operatorname{Agg}_v$ 可以区分它们。数组或队列只是这些有限集合的一种编码。

> [!info]- S.3　region、candidate、selector、active 与 Top-K
> **region（区域）**只对应共同式 (6) 的节点子集 $\mathcal R_j$。它不持有普通消息和节点状态；由 $j$ 索引的 selector 另有选择历史 $y_j^\theta$。
>
> **candidate（候选）**在完整记录中对应共同式 (22) 的 $\mathcal C_{j,\theta}$；阶段 $n$ 暂得的候选是第 8.6 节的 $\mathcal C^{(n)}_{j,\theta}$。式 (38) 成立时二者才相等。
>
> **selector（选择器）**对应共同式 (14) 的一步全函数族。一次调用由区域索引 $j$、完整候选集合 $C$、旧选择历史 $y$、逻辑时间 $\theta$ 与带节点坐标的描述量族 $(d_v)_{v\in C}$ 共同确定；其中 $j,C$ 索引所调用的函数族成员，后三项是该成员的普通自变量。
>
> **selector-history（选择历史）**对应 $y_j^\theta\in Y_j$。它可以编码累计激活次数、移动平均、最近激活位置或预算，其内容由 SelStep 的递归定义。若 $Y_j$ 为单点集，就没有有效历史信息。
>
> **local control / gate（局部控制、门控量）**对应 $c_{v,\theta}\in\mathsf C_v$。`Full` 只读取本节点控制量；它不直接读取整个 region 的描述量或控制族。控制可以在 `Next` 或 selector-history 中产生持久影响，但控制量本身不自动成为 continuation 坐标。
>
> **active node / selected node（激活、选中节点）**对应 $v\in\mathcal A_{j,\theta}$。只有这类节点应用共同式 (26)；派生集合 $\mathsf{Selected}_n$ 索引已经进入 $\mathsf S_n$ 的区域选择事件。
>
> **Top-K**只是共同式 (14) 的一种实例。若分数相等，固定平局规则属于函数定义的一部分。
>
> **routing（路由）**可以从实际 active sets 与共同式 (27) 真正产生的边消息导出。selector 不修改固定边集合 $A$。

> [!info]- S.4　content、pre、post、SD、BO 与 expensive compute
> `content` 对应 $\tau_j=0$ 与共同式 (11) 的 $d^0$；`pre` 对应 $\tau_j=-$ 与 $d^-$；`post` 对应 $\tau_j=+$ 与 $d^+$。
>
> `SD`（selected-dispatch）对应 $\kappa_j=0$，即共同式 (16) 中只有 active nodes 采用候选新状态。
>
> `BO`（broadcast-observe）对应 $\kappa_j=1$，即全部 candidates 采用候选新状态，但仍只有 active nodes 执行完整输出函数。
>
> 因此 `content/pre/post` 决定 selector 读取什么；`SD/BO` 决定哪些候选状态用于本次计算。下一持久状态还由 `Next` 单独指定；只有它返回计算快照时，采用与最终保存才是同一状态。
>
> **proposal** 对应候选新状态 $\widetilde q$。**state commit（状态提交）**对应同时给出共同式 (25a) 本次快照与共同式 (25) 下一持久状态的作用 $U_{v,\theta}$；选择作用 $S_{j,\theta}$ 同时确定 active set、局部控制族与下一 selector-history。派生的 $\mathsf{Completed}_n$ 要求 $U$ 已进入，并要求 active 坐标的 $F$ 也已进入。**expensive compute / NodeCompute** 由分块教材的成本标记确定，可以对应 $U$、$F$ 或二者的联合块。

> [!info]- S.5　seal、frontier、watermark、closure 与 ready
> **seal（封闭下界）**对应式 (33) 的 $\sigma$。例如边 seal 为 $b$ 精确表示 $M^*(a,<b)\subseteq H_n$。
>
> 系统中的 seal 控制记录对应 $\sigma_n$ 到 $\sigma_{n+1}$ 的变化；正文只规定该值何时有效，不规定控制记录的编码或证明算法。
>
> **node frontier** 对应式 (35)；**region frontier** 对应式 (36)。区域前沿是成员前沿的最小值。
>
> **closed / closure（关闭）**对应式 (37) 的纤维相等或式 (38) 的候选集合相等。seal 的覆盖命题用于推出相应的集合相等。
>
> **watermark** 若表示“输入确定到哪里”，对应某个 $\sigma$ 或 $\lambda$；若表示“节点完成到哪里”，对应式 (41) 的 $\operatorname{DoneTo}_n(v,b)$。必须注明采用哪一种。
>
> **ready（就绪）**对节点状态对应较早 $U$ 全部属于 $\mathsf U_n$，对选择历史对应较早 $S$ 全部属于 $\mathsf S_n$；区域选择还要满足第 9.2 节的纤维关闭与完整 $P$ 描述族条件。
>
> **barrier（屏障）**是实现等待这些数学条件成立的位置，并不要求所有处理器同时停止。

> [!info]- S.6　identifier、schema 与 semantic coordinate
> **identifier / ID（标识符）**在正文中首先就是集合元素本身，例如 $v\in V$、$a\in A$。若程序需要整数，可为本文任一有限对象集合 $X$ 固定单射 $\operatorname{id}_X:X\to\mathbb N$。单射保证不同对象有不同整数。
>
> **schema（数据形状约定）**对应一个积集合以及各坐标的所属集合。例如 $\mathsf{Msg}$ 规定消息具有标签、发送时间、边和值四个坐标。字段名可以改变；删除边坐标则会改变正文对象。
>
> **semantic coordinate（语义坐标）**是在已经说明对象类型后，用于唯一指出该类型中数学对象的有序组。节点事件的语义坐标是 $(v,\theta)$，区域选择事件的语义坐标是 $(j,\theta)$，函数作用事件还包含 $\mathrm{prep}$、$\mathrm{select}$、$\mathrm{adopt}$ 或 $\mathrm{full}$ 标签；其中 $\mathrm{select}$ 同时产生 active set 与下一选择历史。输出位置的坐标是 $(\theta,o)$。
>
> 若三类事件需要共享一个整数 ID 空间，先取三个两两不同的标签 $\mathrm{node},\mathrm{sel},\mathrm{act}$，并定义有限编码域：
> $$
> \begin{aligned}
> \mathsf{EventRef}_x
> ={}&(\{\mathrm{node}\}\times\mathcal E_x^{\mathrm{node}})\\
> &\cup(\{\mathrm{sel}\}\times\mathcal E_x^{\mathrm{sel}})\\
> &\cup(\{\mathrm{act}\}\times\mathscr V_x^{\mathrm{ev}}).
> \end{aligned}
> $$
> 再固定单射：
> $$
> \operatorname{id}_{\mathrm{event},x}:
> \mathsf{EventRef}_x\to\mathbb N.
> $$
> 外层标签先把不同层次的事件变成不同编码对象，随后单射保证不同编码对象不会共用一个整数。这里 $\mathsf{EventRef}_x$ 只是一项编码域，不把三种事件合并成同一种语义作用。这项编码固定在输入 $x$ 的完整事件集合上；阶段 $n$、线程编号、墙钟时刻和本次分块编号都不在编码函数的输入中，所以改变它们不会改变 ID。若还要求不同输入之间共享稳定整数 ID，可在一个与输入无关的全局坐标域上另行固定编码。

> [!info]- S.7　chunk、prefill、decode、packing 与 fast path
> **input chunk（输入分块）**可以对应 $E_{n+1}\setminus E_n$；同一批进入 $H$ 的消息对应 $H_{n+1}\setminus H_n$。**compute chunk（计算分块）**则是某类事件集合的划分。两者必须区分。
>
> 若 $\mathscr E=\mathscr E_1\cup\cdots\cup\mathscr E_k$ 且各 $\mathscr E_i$ 两两不交，那么 $(\mathscr E_i)$ 是事件集合 $\mathscr E$ 的一种分块；还须说明 $\mathscr E$ 采用节点事件、区域选择事件还是函数作用事件。
>
> **prefill** 通常表示一次联合处理许多已知输入位置；**decode** 通常表示逐个或小批增加输入位置。要声称二者等价，必须比较第 6 节的节点状态、selector-history、内部消息、所有输出端口、候选集合和 active sets，而不只是最后一个张量。
>
> **packing / packed attention** 可以实现式 (48) 的逐坐标联合等式，也可以实现第 10.7、12.4 节的因果状态等式。seal 给出合法输入域，联合等式给出逐坐标精确性。
>
> **fast path** 可以在额外图结构和代数条件成立时使用联合函数；一般路径仍须得到第 6 节的规范记录。若还要比较分阶段进展，则另须投影到第 9 节的合法阶段化暴露轨迹。

> [!info]- S.8　runtime、scheduler、workspace、commit 与 trace
> **compute / evaluate（计算、求值）**在正文中只指取已给全函数的函数值；本文没有定义指令集或成本函数。因此“可求值”不包含时间复杂度结论。
>
> **runtime / executor（运行时、解释器）**通过附录 S.9 的全局精化关系与规范完整记录对应。第 9.1 节的合法轨迹给出精化后记录须满足的条件。
>
> **scheduler（调度器）**在通过精化投影以后，对应选择哪些合格作用进入第 9.2--9.3 节的 $\Delta\mathsf P_n,\Delta\mathsf S_n,\Delta\mathsf U_n,\Delta\mathsf F_n$。投影后的调度只改变阶段秩，保留 $\mathcal T_x$ 的规范值。
>
> **workspace（临时工作区）**可以保存第 9.4 节提前求出的 $h,\widetilde q,d$。临时变量不等于共同式 (25) 确定的下一持久状态。
>
> **event completion（事件完成）**对应第 9.9 节的派生成员关系 $(v,\theta)\in\mathsf{Completed}_n$：$U$ 已进入，且 active 坐标的 $F$ 已进入。**completed to $b$（完成到 $b$）**对应式 (41) 的复合谓词。消息进入 $H_n$ 具有独立的阶段秩 $\alpha_M$。
>
> **atomic commit（原子提交）**在本文中的最小要求是：节点状态后继只能读取共同式 (25) 确定以前的 $q_v^\theta$ 或确定以后的 $q_v^{\theta+1}$；选择历史后继只能读取共同式 (24) 确定以前的 $y_j^\theta$ 或确定以后的 $y_j^{\theta+1}$。二者都不能读取规格未定义的中间状态。这不声称使用某条特定处理器原子指令。
>
> **semantic trace（语义记录）**对应唯一的 $\mathcal T_x$；**staged exposure trace（阶段化暴露轨迹）**对应第 9.1 节的递增子集与标签限制，同一 $x$ 可以有多条。**execution trace（执行记录）**属于实现另行定义的记录集合。普通语义精化只保留规范坐标；若要比较阶段化暴露，还须另给保留阶段秩与递增子集的精化投影。两种投影都在附录 S.9 定义。

> [!info]- S.9a　continuation、checkpoint 与 resume
> **continuation** 对应式 (46) 的 $Q_b$，其中同时含节点状态、selector-history 与跨界消息。只为继续未来计算而保存的 **checkpoint** 可以是 $Q_b$ 的某种可保存编码。
>
> 若保存与读取函数分别为 $\operatorname{save}$ 和 $\operatorname{load}$，无损编码至少要求：
> $$
> \operatorname{load}(\operatorname{save}(Q_b))=Q_b.
> $$
>
> **resume** 对应从相同 $Q_b$ 与 $E_{\ge b}$ 再执行未来递归。定理 6 给出它与一次算完相同的数学目标。$Q_b$ 保存未来递归所需坐标；重建整个语义记录还须保存左前缀 $\mathcal T_{x,<b}$ 或足以重算它的数据。若只要求拼回完整外部输出记录，则至少还须保存 $Z_{<b}$，或保存这些输出已被可靠接收的等价证据。

> [!info]- S.9b　普通语义 refinement
> **refinement（实现精化）**把第 6.4 节的块投影扩展到完整执行记录。先给出调度集合 $\mathsf{Sched}$、程序记录集合 $\mathsf{ImplTrace}$，以及一个包含全部规范记录和可能错误的同形记录的集合 $\mathsf{SemTrace}$。再给出函数：
> $$
> \operatorname{Run}:
> \left(\prod_{i\in\mathsf I}P^{[L_i]}\right)
> \times\mathsf{Sched}
> \to\mathsf{ImplTrace}.
> $$
> 令 $\operatorname{Legal}_{\mathrm{impl}}(x)\subseteq\mathsf{Sched}$ 是实现一侧的容许调度谓词，例如检查类型、因果等待与 seal 证据；它的定义不能预先把“程序记录投影后已经等于规范记录”当作条件。定义相应的程序记录子集：
> $$
> \mathsf{ImplTrace}_{\mathrm{legal}}
> =\{\operatorname{Run}(x,s)\mid
> x\in\prod_{i\in\mathsf I}P^{[L_i]},
> s\in\operatorname{Legal}_{\mathrm{impl}}(x)\}.
> $$
> 实现记录先经固定解码取得数学值记录，再遗忘辅助坐标：
> $$
> \mathsf{ImplTrace}_{\mathrm{legal}}
> \xrightarrow{\operatorname{Decode}}\mathsf{ValueTrace}
> \xrightarrow{\Pi}\mathsf{SemTrace}.
> $$
> $\mathsf{ValueTrace}$ 保存已解码的数学坐标及可选辅助字段，$\mathsf{SemTrace}$ 同时容纳正确与错误的同形记录。Decode 只解释表示，例如按共享底层数组与不可变范围恢复一个确切序列；Pi 只删除线程、墙钟、阶段等辅助坐标，保留全部规范坐标原值。两者均须预先固定，且不得调用参考语义、重执行递归或按输入修补结果。仅保持未来有效读值的有损状态投影须另行定义比较关系。
>
> 对联合块采用同样两步：表示解码到第 6.4 节的数学联合记录，再应用 $\Pi_K$。

> [!info]- S.9c　安全性与可执行性
> 下式是实现的**安全性**目标：
> $$
> \forall x\in\prod_{i\in\mathsf I}P^{[L_i]},\quad
> \forall s\in\operatorname{Legal}_{\mathrm{impl}}(x),
> \qquad
> \Pi(\operatorname{Decode}(\operatorname{Run}(x,s)))=\mathcal T_x.
> $$
> 它单独成立时可能只是因为没有容许调度。还须另列**可执行性**条件：
> $$
> \forall x\in\prod_{i\in\mathsf I}P^{[L_i]},
> \qquad
> \operatorname{Legal}_{\mathrm{impl}}(x)\ne\varnothing.
> $$

> [!info]- S.9d　staged refinement
> $\Pi$ 的值不含第 8--9 节的阶段秩。若还要验证执行记录的分阶段进展，另给一个包含阶段信息的记录集合 $\mathsf{StageTrace}$、投影
> $$
> \Pi_{\mathrm{stage}}:
> \mathsf{ValueTrace}
> \to\mathsf{StageTrace},
> $$
> $\Pi_{\mathrm{stage}}$ 同样必须预先固定；它只比 $\Pi$ 保留更多已有的阶段坐标，不得补写、重算或修正程序记录以制造一条合法轨迹。
>
> 与第 9.1 节的关系记号一致，令：
> $$
> \mathsf{LegalExposure}(x)
> =
> \left\{
> \begin{aligned}
> \boldsymbol\Xi\in\mathsf{StageTrace}\ \bigm| {}&
> \operatorname{LegalExposure}_{\mathcal T_x}(\boldsymbol\Xi),\\
> &\boldsymbol\Xi\text{ 满足第 9.1 节的完整性条件}
> \end{aligned}
> \right\}.
> $$
> 这里直接采用正文定义的合法轨迹关系。要求：
> $$
> \begin{aligned}
> &\forall x\in\prod_{i\in\mathsf I}P^{[L_i]},\quad
> \forall s\in\operatorname{Legal}_{\mathrm{impl}}(x):\\
> &\qquad
> \Pi_{\mathrm{stage}}(\operatorname{Decode}(\operatorname{Run}(x,s)))
> \in\mathsf{LegalExposure}(x).
> \end{aligned}
> $$
> 这个条件保留阶段信息，不能用普通语义投影 $\Pi$ 代替。

> [!info|page]- S.10　SettleGraph 的对应
> SettleGraph 在相同图、端口、原子与局部函数上增加严格区域秩和时间对齐。其 $\theta_{v,t}=Dt+r_v$、$\delta(a)=r_{\operatorname{dst}(a)}-r_{\operatorname{src}(a)}$ 与端口日程一起保证单位置单次处理，完整证明见 [[settlegraph-learning-note#10. 嵌入 TimedDAG|SettleGraph 第 10 节]]。
>
> 位置状态 $q_v^{[t]},y_j^{[t]}$ 对应 $q_v^{Dt},y_j^{Dt}$；位置边界满足 $W_{Dt}=\varnothing$。Full 在两层均返回逐边与逐端口值族。广播由局部函数 $\operatorname{Full}_v=\Delta_v\circ\operatorname{EmitValue}_v$ 指定；共同输入与终端聚合是可选边界实例。
>
> `DATA/CLOSED` 表示一个已确定槽的有值／无值。此前全部相关槽都已确定且有值消息均已纳入，才能推出相应时间前缀的 seal。一个槽的无值结果只覆盖该槽。
>
> 下游采用相同局部名称和四类作用结果，通过固定表示解码核对完整记录。额外的输出读出、数值投影与指定反向规则分别比较。
