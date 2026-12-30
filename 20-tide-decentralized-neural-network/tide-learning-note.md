---
type: mathematical-learning-note
status: active-learning
cssclasses:
  - textbook-math
tags:
  - tide
  - semantics
  - region
  - selector
  - selector-history
  - logical-time
  - mathematics
  - learning-note
---

# Tide 的共同数学语义

**先画一条边。** 圆圈里写节点名，箭头上写走几拍、送什么。左端送入的 $x$ 和右端读出的 $o$ 都是信号。入口节点 $s$ 把 $x$ 原样发给出口节点 $m$。时间 $0$ 送入 $x=\sqrt3$，时间 $2$ 读到 $o=\sqrt3$。进出端口不另占一拍。

![节点 s 用两拍把信号 x 传给节点 m](figures/manual/signal.svg)

**加一条上路。** 我们想把原值和一份加工结果加在一起。让 $s$ 再送一份给新节点 $u$。时间 $1$，$u$ 收到后立即加倍，发往 $m$。

![直达边送 x，上路经 u 发出 2x，两路都在时间 2 到达 m](figures/manual/detour.svg)

直达用两拍，绕行用 $1+1$ 拍。约定 $m$ 把同一拍实际收到的值相加，就有 $o=x+2x=3\sqrt3$。

**再加一条下路。** 新节点 $v$ 可以把信号变号。现在有两种加工方法，只想用一种。让 $s$ 向三条出边各送一份 $x$。一拍后，$u,v$ 各收到一份，原值还在直达边上。图中灰色的两条支路出边都可用，还没决定沿哪一条发送。

![u 和 v 同属一个选择区域，各收到 x](figures/manual/choice.svg)

**先选择，再加工。** 把 $u,v$ 圈在一起，称这个圈为一个**选择区域**。有输入的节点向本区提交一份**报告**。先让每人报告这一拍收到的数之和。区域选报告值较大的节点，同分选 $u$。入口和出口各自单独成区，有输入就入选。

入选也叫**激活**。记两条支路对收到的和 $h$ 所作的加工为 $F_u(h)=2h$ 和 $F_v(h)=-h$。本次两份报告都是 $x$，于是 $u$ 入选并发送 $2x$。$v$ 提交了报告，却不用求 $F_v(x)$。出口仍得到 $3\sqrt3$。

若同分时改选 $v$，出口得到 $x+(-x)=0$。这个零仍是一份输出。若允许空选且本次两人都落选，出口就只收到 $x$。若再让 $s$ 停发直达边，$m$ 什么也收不到，连加法都不会发生。

**让入口先选，能省掉什么？** 在这张图上，$s$ 知道两人会报告同一个数。它可以只给 $u$ 和 $m$ 发送。出口的值不变，还省去了一条消息和 $v$ 的准备。如果 $v$ 需要记住这次收到的值，两种做法就会留下不同的历史。

现在只放大通往两个候选的边。添一个独立的上游节点 $r$，它把 $y$ 送给 $u$，恰好和 $x$ 同时到。规则仍是比较各自收到的和。

![第二个上游 r 给 u 送来 y，比较 x+y 与 x](figures/manual/second-parent.svg)

固定 $s$ 作决定时所见的全部信息，包括 $x$。当 $y>0$ 时要选 $u$，当 $y<0$ 时要选 $v$。$s$ 在两种情形下只能给出同一个决定，因而无法总选对。区域拿到两份报告就能区分。若及时把 $y$ 的符号也交给 $s$，它又能代选。决定能否提前，取决于所需信息何时可见。

为何要考虑多条来路？例如四路数值要合成一个和，可以让出口直接接四路。若一次只从每条路取一个值，每个节点至多接两路，又只沿边传值，就需要中途先合并。可以让这些汇合点每次都加工。若还想在汇合之后限制谁做完整加工，就可以让它们各自报告，在本区共同选择。

**回到原来的四个节点。** 在一拍里，先收齐各自的输入。有输入的节点称为候选。候选做准备，把报告交给区域。区域决定谁入选，还可以给每人一个控制量。每个候选确定本次用什么状态、给下次留什么状态。只有入选者做完整加工。新消息沿边走，最早下一拍才到。

例如区域可以把一个系数 $c_u$ 交给赢家。让上路先乘，出口就收到 $c_uF_u(x)$ 和直达的 $x$。也可以用一条消息把系数和加工结果分成两个字段，交给出口相乘。这两种做法的输出可以相同，出口能单独读到的量却有区别。

| 在哪里看 | 记号 | 在这个例子里做什么 |
|---|---|---|
| 边 | 时延 $\delta$ | 决定哪一拍到达 |
| 候选交给区域 | 报告 $d_u$ | 这里是收到的和 |
| 区域内部 | 评分 $\ell_u$ | 可以直接比较报告，也可先换算成分数 |
| 区域的决定 | 激活集合 $A$ | 这里是 $\{u\}$ |
| 交给 $u$ | 控制 $c_u$ | 这里是赢家拿到的系数 |
| 节点发往出口 | 载荷 | 发送乘积或数对 |
| 出口 | 输出 $o$ | 合并直达值和支路贡献 |

初读时可以先沿这张图走。§2 固定图和时间，§3 找到同刻收到的值。§4—5 从本地准备一直算到发送，§5.6 给出具体函数。§6—8 证明这套计算在任意有限时间内都有唯一结果，并用 §8.6 的例子练习从中途继续。§9 再问哪些计算可以换个次序做。

## 1. 基础记号

### 1.1 自然数、有限集合与半开区间

记 $\mathbb N=\{0,1,\ldots\}$，$\mathbb N_{>0}=\{1,2,\ldots\}$。输入位置和时间都从 $0$ 起。对 $r\le s$ 和 $L\in\mathbb N$，写

$$
[r,s)=\{\theta\in\mathbb N\mid r\le\theta<s\},\qquad [L]=[0,L).
$$

例如 $[0]$ 为空集，$[2,5)$ 含 $2,3,4$。在时间 $5$ 继续时，第一步正好处理尚未进入该区间的时刻 $5$。

$\mathcal P_{\mathrm{fin}}(X)$ 表示 $X$ 的有限子集全体。有限集 $X$ 有 $|X|$ 个元素。用 $Y^E$ 表示所有函数 $E\to Y$ 组成的集合。称 $f:X\to Y$ 是**全函数**，意指对每个 $x\in X$ 都有唯一的 $f(x)\in Y$。这个条件也覆盖运行中不会遇到的输入。它本身不给出求值算法。

$\forall x\in X$ 表示对每个 $x$，$\exists x\in X$ 表示至少有一个这样的 $x$。命题 $P$ 成立时 $\mathbf1[P]=1$，否则为 $0$。对 $D\subseteq Y$，**逆像** $f^{-1}(D)=\{x\in X\mid f(x)\in D\}$ 收集了所有返回值落在 $D$ 里的输入。例如区域 $\rho^{-1}(\{j\})$ 可以有多个节点。

两两不交的集合的并写成 $X_1\sqcup\cdots\sqcup X_k$。若不同集合里可能出现同一个值，就给它配上来源标号，取带标号不交并

$$
\bigsqcup_{i\in I}X_i=\{(i,x)\mid i\in I,\ x\in X_i\}.
$$

### 1.2 带名字的函数坐标

设 $C$ 是有限集合，并且每个 $v\in C$ 都有一个集合 $D_v$。定义：

$$
\prod_{v\in C}D_v
=
\{d\mid d\text{ 是定义在 }C\text{ 上的函数，且 }d(v)\in D_v\}.
$$

因此，$(d_v)_{v\in C}$ 表示由 $v$ 标记的函数坐标族。若 $C=\{a,b\}$，那么 $(d_v)_{v\in C}$ 就是同时规定 $d(a)$ 与 $d(b)$。交换纸面上书写 $a,b$ 的顺序不会改变这个函数。

当 $C=\varnothing$ 时，上式的积集合只含唯一的空函数。本文把这个空函数记为 $()$。

### 1.3 一个表示“不产生值”的符号

固定一个非空集合 $P$，其元素称为**承载值**。本文不限制 $P$ 是实数、向量还是别的集合。

另取一个不属于 $P$ 的符号 $\bot$，定义：

$$
P_\bot=P\cup\{\bot\}.
$$

以后，一个以 $P_\bot$ 为值域的函数在某个坐标上取 $\bot$，只表示“这次在该坐标上不产生承载值”。

## 2. 固定结构：时间、节点图、端口与区域划分

把开篇的 $x$ 遮住。纸上还剩四个节点、五条带时延的边、输入与输出的位置，以及哪些节点一起选择。它们在第一份输入到达以前就要确定。输入改变后，图上仍有五条边，实际发送的消息数却可能不同。

### 2.1 逻辑时间

定义逻辑时间集合：

$$
\mathbb T=\mathbb N.
$$

本文中的 $\theta\in\mathbb T$ 只是一项数学坐标。它可以相加、比较大小，并作为函数的自变量。定义本身没有说 $\theta=5$ 等于五秒，也没有说它是某个程序执行的第五步。

两个对象具有相同逻辑时间，严格地说只表示它们的时间坐标是同一个自然数。

### 2.2 有限有向图与 DAG

给定五元组：

$$
G=(V,A,\operatorname{src},\operatorname{dst},\delta).
\tag{1}
$$

其中：

- $V$ 是有限非空集合，其元素称为节点。
- $A$ 是有限集合，其元素称为有向边。
- $\operatorname{src}:A\to V$ 给出边的起点。
- $\operatorname{dst}:A\to V$ 给出边的终点。
- $\delta:A\to\mathbb N_{>0}$ 给出边的正整数时延。

若起点节点在逻辑时间 $\eta$ 产生一个准备沿边 $a$ 传递的值，则规定该值在逻辑时间 $\eta+\delta(a)$ 到达终点节点。因此，$\delta(a)$ 是这两个逻辑时间坐标之差。本模型不另设节点完成时间。逻辑间隔与机器实际耗时须分别说明。

两条边即使具有相同起点和终点，只要它们是 $A$ 中不同的元素，仍然是两条不同的边。

对 $v\in V$ 定义：

$$
\operatorname{In}(v)
=\{a\in A\mid\operatorname{dst}(a)=v\},
$$

$$
\operatorname{Out}(v)
=\{a\in A\mid\operatorname{src}(a)=v\}.
$$

首尾相接的有限边序列称为**有向游走**。允许停在一个节点的零长度游走。无重复节点的游走称为**路径**。非空游走若回到起点，称为闭游走。内部无重复节点的闭游走称为有向环。任何非空闭游走都含有向环。

式 (1) 称为**正时延消息图**，允许自环。没有有向环的图称为**有向无环图**，简称 DAG。有限 DAG 的每条有向游走都是路径，否则重复节点间的非空闭游走包含环。故其长度至多为 $|V|-1$。

辅助关系图 $(W,R)$ 使用有限顶点集合 $W$ 与边关系 $R\subseteq W\times W$。其游走是相邻顶点满足 $(w_{r-1},w_r)\in R$ 的有限顶点列。路径、环和零长度路径采用相同约定。第 7 节的事件图采用这种表示。

### 2.3 多个输入端口与多个输出端口

给定两个有限集合，其中输入端口集合非空。记

$$
\mathsf I=\text{输入端口集合},
\qquad
\mathsf O=\text{输出端口集合},
$$

以及两个函数：

$$
\gamma:\mathsf I\to V,
\qquad
\varepsilon:\mathsf O\to V.
\tag{2}
$$

$\gamma(i)$ 是端口 $i$ 的值进入的节点。$\varepsilon(o)$ 是唯一可以向端口 $o$ 产生值的节点。端口只标记外部输入与输出的位置，不向图中增加节点。

对节点 $v$ 定义：

$$
\operatorname{InPort}(v)
=\{i\in\mathsf I\mid\gamma(i)=v\},
$$

$$
\operatorname{OutPort}(v)
=\{o\in\mathsf O\mid\varepsilon(o)=v\}.
$$

允许多个输入端口进入同一节点，也允许同一节点连接多个输出端口。

对每个 $i\in\mathsf I$，给定输入位置集合 $K_i$，它可以是某个 $[L_i]$，也可以是 $\mathbb N$。位置从 $0$ 开始。一次输入历史是函数族

$$
x=(x_i)_{i\in\mathsf I},
\qquad
x_i:K_i\to P.
\tag{3}
$$

再为每个端口固定严格递增函数：

$$
\iota_i:K_i\to\mathbb N,
\qquad
k<k'\Longrightarrow\iota_i(k)<\iota_i(k').
\tag{4}
$$

输入位置 $(i,k)$ 带有值 $x_i(k)$，并具有逻辑时间 $\iota_i(k)$。严格递增只发生在同一个端口内部。不同端口的位置可以具有相同逻辑时间。

### 2.4 区域是节点集合的划分

给定有限非空集合 $J$ 和满射：

$$
\rho:V\to J.
\tag{5}
$$

这里“满射”明确表示：

$$
\forall j\in J,\quad
\exists v\in V:\rho(v)=j.
$$

对每个 $j\in J$ 定义：

$$
\mathcal R_j=\rho^{-1}(\{j\})
=\{v\in V\mid\rho(v)=j\}.
\tag{6}
$$

由于 $\rho$ 是满射，每个 $\mathcal R_j$ 都非空。并且：

$$
V=\bigcup_{j\in J}\mathcal R_j,
\qquad
j\ne j'\Longrightarrow
\mathcal R_j\cap\mathcal R_{j'}=\varnothing.
$$

称每个集合 $\mathcal R_j$ 为一个**区域**。式 (5)--(6) 表明每个节点恰好属于一个区域。

区域是共同选择的节点范围。第 4 节为各节点定义状态，第 5.3 节再为各区域的选择定义历史。这是两类分别索引的状态坐标。$J$ 上目前没有定义任何边。区域内部可以共同处理描述，节点之间传值仍须走边。

## 3. 外部输入记录、内部消息与时间纤维

本节先定义哪些记录可以到达一个节点，再用目标节点与逻辑时间从这些记录中取出一个有限子集。

### 3.1 外部输入记录

先取三个两两不同的形式标签 $\mathrm{ext},\mathrm{msg},\mathrm{out}$。它们只用于区分下述三类有序组。

定义所有可能的外部输入记录所成的集合：

$$
\mathsf{Ext}
=
\{(\mathrm{ext},i,k,y)\mid
i\in\mathsf I,\ k\in K_i,\ y\in P\}.
$$

这里 $\mathrm{ext}$ 表示外部输入记录。下面的 $\mathrm{msg}$ 与 $\mathrm{out}$ 分别表示内部消息与输出记录。对 $e=(\mathrm{ext},i,k,y)\in\mathsf{Ext}$ 定义：

$$
\operatorname{inport}(e)=i,
\qquad
\operatorname{position}(e)=k,
$$

$$
\operatorname{target}(e)=\gamma(i),
\qquad
\operatorname{time}(e)=\iota_i(k),
\qquad
\operatorname{value}(e)=y.
$$

坐标 $i$ 与 $k$ 被保留。因此，即使两个端口给出相等的值，它们仍然是两个不同的记录。

### 3.2 内部消息与外部输出记录

定义所有可能的内部消息所成的集合：

$$
\mathsf{Msg}
=
\{(\mathrm{msg},\eta,a,y)\mid
\eta\in\mathbb N,\ a\in A,\ y\in P\}.
$$

对 $m=(\mathrm{msg},\eta,a,y)\in\mathsf{Msg}$ 定义：

$$
\operatorname{send}(m)=\eta,
\qquad
\operatorname{edge}(m)=a,
$$

$$
\operatorname{target}(m)=\operatorname{dst}(a),
\qquad
\operatorname{time}(m)=\eta+\delta(a),
\qquad
\operatorname{value}(m)=y.
\tag{7}
$$

$\eta$ 是源节点处理相应输入并产生该消息时所用的逻辑时间坐标，称为消息的**发送时间**。$\eta+\delta(a)$ 称为**到达时间**。两者都是自然数坐标，并不记录机器执行时刻。

定义所有可能的外部输出记录：

$$
\mathsf{OutRec}
=
\{(\mathrm{out},\theta,o,y)\mid
\theta\in\mathbb N,\ o\in\mathsf O,\ y\in P\}.
$$

对 $z=(\mathrm{out},\theta,o,y)\in\mathsf{OutRec}$ 定义：

$$
\operatorname{outtime}(z)=\theta,
\qquad
\operatorname{outport}(z)=o,
\qquad
\operatorname{outvalue}(z)=y.
$$

外部输出记录不会再次进入节点图，所以不为它定义 $\operatorname{target}$。

### 3.3 到达原子的集合

由于外部输入记录以 $\mathrm{ext}$ 开头，内部消息以 $\mathrm{msg}$ 开头，两个集合不相交。定义：

$$
\mathsf{Atom}=\mathsf{Ext}\cup\mathsf{Msg},
$$

以及节点 $v$ 所能接收的原子集合：

$$
\mathsf{Atom}_v
=
\{z\in\mathsf{Atom}\mid\operatorname{target}(z)=v\}.
$$

函数 $\operatorname{target}$、$\operatorname{time}$ 和 $\operatorname{value}$ 在 $\mathsf{Ext}$ 与 $\mathsf{Msg}$ 上已经分别定义，因此也在它们的不交并 $\mathsf{Atom}$ 上定义。

### 3.4 由节点与时间取出的纤维

任取有限集合 $E\subseteq\mathsf{Ext}$ 和 $M\subseteq\mathsf{Msg}$。对 $v\in V$ 与 $\theta\in\mathbb N$，定义：

$$
B_{v,\theta}(E,M)
=
\{z\in E\cup M
\mid
\operatorname{target}(z)=v,
\ \operatorname{time}(z)=\theta\}.
\tag{8}
$$

令

$$
\pi_{E,M}:E\cup M\to V\times\mathbb N,
\qquad
\pi_{E,M}(z)=(\operatorname{target}(z),\operatorname{time}(z)).
$$

则 $B_{v,\theta}(E,M)=\pi_{E,M}^{-1}(\{(v,\theta)\})$。因此称式 (8) 为节点 $v$ 在时间 $\theta$ 的**时间纤维**。这里取逆像的定义域是已经给定的 $E\cup M$。

时间纤维是式 (8) 定义的有限集合。由集合的定义可立即得到：

- 同一时间纤维中的元素没有先后次序。
- 一条边的身份 $a$ 和一个输入端口的身份 $i$ 没有被删除。
- 一个时间纤维可以包含零个、一个或多个原子。
- 两个原子数值相等，并不推出它们是同一个原子。

例如，若：

$$
e_0=(\mathrm{ext},i_0,0,y),
\qquad
e_1=(\mathrm{ext},i_1,0,y),
$$

其中 $i_0\ne i_1$，且 $\gamma(i_0)=\gamma(i_1)=v$、$\iota_{i_0}(0)=\iota_{i_1}(0)=5$，那么：

$$
B_{v,5}(\{e_0,e_1\},\varnothing)=\{e_0,e_1\}.
$$

这个集合有两个元素，即使两者承载的值都是 $y$。

回到开篇尚未缩放的计算。时间 $0$ 注入 $x=\sqrt3$，选出 $u$。记直达边为 $a$，从 $u$ 到 $m$ 的边为 $a'$。把手算中发出的消息放进 $M$，则

$$
B_{m,2}(E,M)=\{
(\mathrm{msg},0,a,\sqrt3),
(\mathrm{msg},1,a',2\sqrt3)\}.
$$

式 (7) 给出的两个到达时间分别为 $0+2$ 与 $1+1$。若再放入一条来自 $v$、值为零的消息，求和结果仍是 $3\sqrt3$，纤维却有三个元素。

本节尚未定义一次计算实际会产生哪些内部消息。因此，式 (8) 目前是任意 $E,M$ 上的集合构造。第 6 节通过递归定义实际消息集合。到那以后，才会定义一次输入对应的**完整时间纤维**。

## 4. 节点的局部函数

让时间停在开篇的第一拍。$u$ 已经收到 $x$，但还不知道自己会不会入选。它能先把输入合起来，提出记忆更新，再向区域报告一个数。只有入选后才需要算出将要发送的内容。下面把这几步分别写成函数。

### 4.1 状态、本地内容与描述量

对每个 $v\in V$，给定：

- 非空状态集合 $S_v$。
- 初始状态 $q_v^{\mathrm{init}}\in S_v$。
- 非空本地内容集合 $X_v$。
- 非空选择描述量集合 $D_v$。
- 非空局部控制集合 $\mathsf C_v$。

局部控制量是区域选择交给一个候选节点的本次数据，例如一个介于 $0$ 与 $1$ 之间的权重。它不自动成为持久状态。$\mathsf C_v$ 是值的集合，与第 5 节由节点组成的候选集合 $C$ 不同。

给定两个全函数：

$$
\operatorname{Agg}_v:
\mathbb N\times\mathcal P_{\mathrm{fin}}(\mathsf{Atom}_v)
\to X_v,
$$

$$
\operatorname{Upd}_v:
S_v\times\mathbb N\times X_v
\to S_v.
\tag{9}
$$

任取旧状态 $q\in S_v$、时间 $\theta\in\mathbb N$ 和非空有限集合 $B\subseteq\mathsf{Atom}_v$，并假定 $B$ 中每个原子的时间都是 $\theta$。定义：

$$
h=\operatorname{Agg}_v(\theta,B),
\qquad
\widetilde q=\operatorname{Upd}_v(q,\theta,h).
\tag{10}
$$

$h$ 称为本地内容，$\widetilde q$ 称为候选新状态。这里“候选”表示 $\widetilde q$ 只是一个已经定义的函数值。它是否供本次完整计算读取，以及本次结束后保留什么状态，要到第 5 节分别决定。

$\operatorname{Agg}_v$ 的输入是原子集合本身。因此它可以读取外部记录中的端口 $i$，也可以读取内部消息中的边 $a$。若一个具体 $\operatorname{Agg}_v$ 只对所有 $\operatorname{value}(z)$ 求和，就得到忽略来源标签的特例。

### 4.2 三种选择描述量

开篇的报告只看本次输入。若想让 $v$ 报告过去收到的总和，还要指明这个总和是否包括刚收到的 $x$。以下三个函数依次允许只看本次内容、同时看旧状态、同时看候选新状态。

$$
\operatorname{Read}^{0}_v:
\mathbb N\times X_v\to D_v,
$$

$$
\operatorname{Read}^{-}_v:
S_v\times\mathbb N\times X_v\to D_v,
$$

$$
\operatorname{Read}^{+}_v:
S_v\times\mathbb N\times X_v\to D_v.
$$

对式 (10) 中的 $q,h,\widetilde q$，定义：

$$
d^0=\operatorname{Read}^{0}_v(\theta,h),
$$

$$
d^-=\operatorname{Read}^{-}_v(q,\theta,h),
$$

$$
d^+=\operatorname{Read}^{+}_v(\widetilde q,\theta,h).
\tag{11}
$$

三个上标的数学含义如下：

- $0$：不读取状态。
- $-$：读取处理当前非空时间纤维以前的状态 $q$。
- $+$：读取由本次输入算出的候选新状态 $\widetilde q$。

上标 $+$ 不表示 $\widetilde q$ 已经被采用。它只说明描述量函数以 $\widetilde q$ 为自变量。

例如，令 $\widetilde q=q+h$，取 $d^0=h$、$d^-=q$、$d^+=\widetilde q$。当 $q=3,h=-2$ 时，三种描述依次为 $-2,3,1$。若另一位候选者的描述为 $2$，约定只取较大者，就只有第二种读法使本节点胜出。第 5 节将规定这种比较可以使用哪些信息。

### 4.3 节点的完整输出函数

对每个节点给定全函数：

$$
\operatorname{Full}_v:
S_v\times\mathbb N\times X_v\times\mathsf C_v
\to
(P_\bot)^{\operatorname{Out}(v)}
\times
(P_\bot)^{\operatorname{OutPort}(v)}.
\tag{12}
$$

任取 $q^{\mathrm{cmp}}\in S_v$、$\theta\in\mathbb N$、$h\in X_v$ 与 $c\in\mathsf C_v$。其中 $q^{\mathrm{cmp}}$ 表示供本次计算读取的状态，$c$ 是本节点的局部控制量。第 5 节再规定它们如何由选择结果确定。令：

$$
(f^A,f^O)=\operatorname{Full}_v(q^{\mathrm{cmp}},\theta,h,c),
$$

则：

- 对每条 $a\in\operatorname{Out}(v)$，$f^A(a)\in P_\bot$ 决定是否沿边 $a$ 产生一个值。
- 对每个 $o\in\operatorname{OutPort}(v)$，$f^O(o)\in P_\bot$ 决定是否向外部输出端口 $o$ 产生一个值。

不同出边和不同输出端口是函数的不同坐标。因此模型直接支持一个节点向多个内部去向和多个外部去向给出不同的值。

$\operatorname{Full}_v$ 的值只规定各出边与输出端口上的值坐标。第 6 节才用这些坐标构造消息与输出记录。其值域不含下一节点状态，也没有改写节点状态或选择历史的其他作用。

## 5. 区域候选集合、选择函数、选择历史与状态采用

在第一拍，$u,v$ 都收到信号，只有 $u$ 获选。若入口从一开始就不向 $v$ 发送，$u$ 仍可获选。这两次的赢家相同，可用来比较的报告却少了一份。下面依次确定谁能参加、各自能报告什么、区域怎样选择，以及选择以后留下什么。

### 5.1 候选节点集合

先固定 $\theta\in\mathbb N$，并任取：

$$
B=(B_v)_{v\in V}
\in
\prod_{v\in V}\mathcal P_{\mathrm{fin}}(\mathsf{Atom}_v),
$$

其中每个 $B_v$ 的全部元素都具有时间 $\theta$。对区域 $j\in J$ 定义：

$$
C_j(B)
=
\{v\in\mathcal R_j\mid B_v\ne\varnothing\}.
\tag{13}
$$

这个集合以节点为元素。即使 $B_v$ 含有十个原子，节点 $v$ 也只在 $C_j(B)$ 中出现一次。

称 $C_j(B)$ 为区域 $j$ 的**候选集合**，其中的节点称为**候选节点**。第 6 节把 $B_v$ 取为一次完整计算在 $(v,\theta)$ 的纤维，并把所得候选集合记为 $\mathcal C_{j,\theta}$。

### 5.2 选择描述量模式

对每个 $j\in J$ 固定：

$$
\tau_j\in\{0,-,+\}.
$$

若 $v\in\mathcal R_j$，则该区域为节点 $v$ 使用式 (11) 中的 $d^{\tau_j}$。区域中的所有候选节点使用同一种模式，但各节点的读取函数可以不同。

### 5.3 带历史的选择函数

对每个 $j\in J$，给定非空集合 $Y_j$ 和元素：

$$
y_j^{\mathrm{init}}\in Y_j.
$$

$Y_j$ 称为区域 $j$ 的**选择历史状态集合**，$y_j^{\mathrm{init}}$ 是初始选择历史。

对每个 $j\in J$ 固定整数：

$$
1\le K_j\le|\mathcal R_j|.
$$

对每个子集 $C\subseteq\mathcal R_j$，定义允许的选择结果集合：

$$
\mathsf{Allowed}_{j,C}
=
\{A'\subseteq C\mid |A'|\le K_j\}.
$$

再给定全函数族：

$$
\operatorname{SelStep}_{j,C}:
Y_j\times\mathbb N\times\prod_{v\in C}D_v
\to\mathsf{Allowed}_{j,C}\times\prod_{v\in C}\mathsf C_v\times Y_j.
\tag{14}
$$

对空候选集合，规定：

$$
\operatorname{SelStep}_{j,\varnothing}(y,\theta,())
=(\varnothing,(),y).
$$

以下局部公式写 $A$ 表示一次激活集合，带时间下标时写 $\mathcal A_{j,\theta}$。图的边集仍由式 (1) 给出。若某个时间的完整候选集合是 $C$，选择以前的历史是 $y\in Y_j$，候选描述量族是 $(d_v)_{v\in C}$，定义：

$$
(A,(c_v)_{v\in C},y')
=
\operatorname{SelStep}_{j,C}
\left(y,\theta,(d_v)_{v\in C}\right).
\tag{15}
$$

这里 $c_v\in\mathsf C_v$ 只交给节点 $v$，$y'$ 是本次选择以后的历史。三个输出属于同一个确定函数值，因此局部控制和 $y'$ 都可以由旧历史、$C$ 与全部当前描述量共同决定。$y'$ 也可记录 $A$ 或控制量的摘要。本次选择及其历史更新只能用式 (14) 给出的信息，不能调用、重算或读取本次 $\operatorname{Full}_v$ 的结果。非空 $C$ 中未被选中的节点也有 $c_v$，供下文的状态延续函数使用。$C=\varnothing$ 时只有唯一的空控制族。

把每个 $\mathsf C_v$ 取为单点集 $\{*\}$，选择函数就不向节点提供有效控制信息。开篇不缩放时可用这个约定。给赢家系数以后，中间区域改用实数控制。

式 (14) 称为区域的**选择函数**，式 (15) 是它的一次**选择作用**。集合 $A$ 称为**激活集合**，其中的节点称为**激活节点**。由值域定义自动得到：

$$
A\subseteq C,
\qquad
|A|\le K_j.
$$

式 (14) 没有规定必须按最大分数选择。最大值、Top-$K$、固定查表或任何别的确定性规则都可以成为一个具体的 $\operatorname{SelStep}_{j,C}$。若规则可能遇到相等描述量，必须把确定的平局规则写进函数。不得让观察顺序代替函数定义。

若 $Y_j$ 是单点集，就精确退化为不保存历史的选择函数。若取 $Y_j=\mathbb N^{\mathcal R_j}$，其元素可以记录区域内各节点过去被选择的次数。取实数坐标族还可以记录确定性移动平均。即使某些描述量或控制量取值于 $[0,1]$，它们在这里仍是确定的数值。随机选择需要另行给定概率模型，不属于当前规格。

### 5.4 本次计算状态与下一持久状态

对每个区域固定一个二值参数：

$$
\kappa_j\in\{0,1\}.
$$

给定候选集合 $C$ 与激活集合 $A\subseteq C$，定义状态采用集合：

$$
O_j(C,A)
=
\begin{cases}
A,&\kappa_j=0,\\
C,&\kappa_j=1.
\end{cases}
\tag{16}
$$

对候选节点 $v\in C$，旧状态为 $q_v$，本地内容为 $h_v$，候选新状态为 $\widetilde q_v$。先定义**本次计算状态**：

$$
q_v^{\mathrm{cmp}}
=
\begin{cases}
\widetilde q_v,&v\in O_j(C,A),\\
q_v,&v\notin O_j(C,A).
\end{cases}
\tag{17}
$$

称 $q_v^{\mathrm{cmp}}$ 为本次计算的**状态快照**。本次完整输出读取这个值。

再为每个节点给定全函数：

$$
\operatorname{Next}_v:
S_v\times S_v\times\mathbb N\times X_v\times\{0,1\}\times\mathsf C_v
\longrightarrow S_v.
$$

其中两个 $S_v$ 坐标依次是旧状态与本次计算状态。令 $a_v=\mathbf1[v\in A]$，并定义**下一持久状态**：

$$
q_v^{\mathrm{next}}
=\operatorname{Next}_v(q_v,q_v^{\mathrm{cmp}},\theta,h_v,a_v,c_v).
\tag{17a}
$$

只有实际候选节点应用这个函数。没有输入的节点保持原状态。$\operatorname{Next}_v$ 的输入不含完整输出，它的定义和求值也不得调用或重算 $\operatorname{Full}_v$。它可以依据当前控制量更新激活统计，或让本次计算使用已有内容后把下一状态清零。这都不要求等完整输出的值。

默认取

$$
\operatorname{Next}_v(q,q^{\mathrm{cmp}},\theta,h,a,c)=q^{\mathrm{cmp}}.
$$

此时式 (17) 也直接给出下一持久状态。连同单点控制集合，就得到不额外传递控制、也不另行改写下一状态的受限情形。若 $S_v$ 也是单点集，则没有有效节点状态。

因此需要分别回答三个问题：

1. 哪些节点把当前内容更新用于本次计算，由 $O_j(C,A)$ 决定。
2. 哪些节点计算完整输出，由 $A$ 决定。
3. 哪些状态留给未来，由声明的 $\operatorname{Next}_v$ 决定。

状态采用规则 (16)--(17) 与持久状态规则 (17a) 因而需要分别指定。若要让未采用候选新状态的节点仍改写某个历史坐标，应把这条规则明确写在 $\operatorname{Next}_v$ 中。特别地，在 $\kappa_j=0$ 时，未被选中的候选满足 $q^{\mathrm{cmp}}=q$。若要求其全部持久状态保持，还须有 $\operatorname{Next}_v(q,q,\theta,h,0,c)=q$。默认规则满足这个等式。只服务选择函数的历史则可放在 $Y_j$ 中，避免两处持有同一份可变状态。每份持久节点状态仍只由该节点持有，每份选择历史仍只由对应区域的选择函数持有。局部控制传值不建立共享可变状态。

试把一个候选的旧状态取成 $5$，本地内容取成 $-2$，候选更新为相加。取 Read$^0$ 返回内容，Read$^-$ 和 Read$^+$ 返回各自读到的状态。区域只在描述量为正时选中这个唯一候选。令 $\kappa_j=0$，Next 在获选时清零，否则保留快照，Full 发出快照。

| 读取模式 | 描述量 | 获选 | 快照 | 留给下次的值 | 发出 |
|---|---:|---|---:|---:|---|
| $0$ | $-2$ | 否 | $5$ | $5$ | 无 |
| $-$ | $5$ | 是 | $3$ | $0$ | $3$ |
| $+$ | $3$ | 是 | $3$ | $0$ | $3$ |

把本地内容再换成 $-6$，旧状态仍取 $5$。此时更新前读取得到 $5$，获选后发出 $-1$。更新后读取直接得到 $-1$，未获选，旧状态留下。描述时看到了候选更新，仍然可以决定丢弃它。

### 5.5 同一时间内的数学依赖顺序

把开篇两份报告相等的那一拍画出来。图里的 P、S、U、F 是四类函数作用的标签。**横跨两列的 S 属于区域，另外三类作用各属于一个节点。** 这里的字母标出动作，§6.4 再用节点或区域和时间标出每次动作的身份。

![本拍 u 和 v 都准备并确定状态，区域选中 u，只有 u 加工发送](figures/manual/psuf.svg)

- **P，准备。** 候选节点从本拍到达 $B$ 和旧状态 $q$ 算出本地内容 $h$、候选更新 $\widetilde q$ 和报告 $d$。报告就是 §4 的选择描述量。交给区域的是 $d$，其余两项留在本地。
- **S，选择。** 有候选的区域从本区本拍的全部报告和旧选择历史 $y$ 得到激活集合 $A$、每个候选的控制以及新历史 $y'$。候选只需获知自己是否入选和自己的控制。
- **U，确定状态。** 每个候选按本区规则从旧状态与候选更新中选出本次快照，再由 Next 算出下一持久状态。落选者也有这一步。
- **F，完整输出。** 入选者用本地内容、本次快照和自己的控制，逐边、逐端口决定是否给值及给什么值。

对一个非空候选集合，把四类作用的依赖写在一起。

$$
\begin{aligned}
(q,B)&\longrightarrow(h,\widetilde q,d),\\
(y,d)&\longrightarrow(A,(c_v)_{v\in C},y'),\\
(A,q,\widetilde q,h,(c_v)_{v\in C})
&\longrightarrow(q^{\mathrm{cmp}},q^{\mathrm{next}}),\\
(q_v^{\mathrm{cmp}},\theta,h_v,c_v)&\longrightarrow\operatorname{Full}_v
\quad(v\in A).
\end{aligned}
\tag{18}
$$

时间 $\theta$ 在每一行都是已给自变量。式 (18) 给出函数之间的依赖次序。下一持久状态可以先于完整输出求出，因为它不读取完整输出。但本次完整输出始终读取 $q^{\mathrm{cmp}}$，不能因 $q^{\mathrm{next}}$ 已经清零便改读 $q^{\mathrm{next}}$。后续节点事件只读取已确定的 $q^{\mathrm{next}}$。本次完整输出也不参与本次选择历史更新。禁止在 Next 内部重新求本次 Full 来回写结果。三种 Read 只改变描述可见的自变量，均在本次选择以前。即使采用更新前的描述，获选者仍按式 (17) 读取更新后的快照。

### 5.6 将开篇的计算写成局部函数

**从报告得到分数。** 取 $P=\mathbb R$，一个输入端口接 $s$，一个输出端口在 $m$。对任意有限非空序列先取 $\iota(t)=t$。三个区域依次为 $\{s\},\{u,v\},\{m\}$，各取 $K_j=1,\tau_j=0,\kappa_j=1$。所有节点状态与选择历史先取单点，初值、更新和延续都取唯一值。各节点的本地内容和描述均为实数。Agg 对全部承载值求和，空和为零。

先令三种 Read 都返回本地内容 $h$，忽略额外状态。对任意非空候选集取报告最大者，同分按 $s,u,v,m$ 的顺序。空候选按式 (14) 后的规定。先把控制也取单点。Full 在 $s$ 的每条出边复制 $h$，在 $u,v$ 的唯一出边分别发送 $2h,-h$，在 $m$ 的端口返回 $h$。没有出边或端口的坐标族取空函数。这样就完全确定了开篇的同分选择。

若想让正输入走上路、负输入走下路，只改中间区域的比较规则。记 $a_+=\max(a,0)$。区域从各自的报告算出评分

$$
\ell_u=\log(1+(d_u)_+),\qquad
\ell_v=\log(1+(-d_v)_+).
$$

只给实际出现的候选评分。分高者入选，同分仍取 $u$。当 $d_u=d_v=\sqrt3$ 时，评分分别为 $\log(1+\sqrt3),0$，所以仍选 $u$。换成负输入就选 $v$。

还可以把上面两个式子分别交给 $u,v$ 的三种 Read，直接以各自的 $h$ 代入，报告计算出的分数。$s,m$ 改报常数零。区域只需比较报告值。对中间区域的每个候选集合，两种做法交给比较步骤的数逐项相同，因而选择相同。报告记录有别，若以后要比较原始的两个和，应重新检查可见信息。下面先用直接报告分数的做法。

**让落选者也影响系数。** 只改中间区域的控制和支路的 Full。控制空间取 $[0,1]$。收到任意非空候选族 $C$ 的实数报告后仍选一人，记为 $i$，给它

$$
c_i=\frac{\exp(\ell_i)}{\sum_{j\in C}\exp(\ell_j)}.
$$

其余候选取零控制。支路 $i$ 发送 $c_iF_i(h)$。当 $x=\sqrt3$ 时，$c_u=(1+\sqrt3)/(2+\sqrt3)=\sqrt3-1$，所以

$$
o=\sqrt3+(\sqrt3-1)\,2\sqrt3=6-\sqrt3.
$$

两个分数都进入分母，只有一个内容函数实际求值。若改在赢家中归一化，这个系数就恒为一。即使获选者相同，结果也能改变。

**把乘法交给接收端。** 改用带类型标记的不交并 $P=\mathbb R\sqcup(\mathbb R\times\mathbb R)$。实数 $a$ 贡献 $a$，数对 $(w,z)$ 贡献 $wz$。令各节点的 Agg 对所有到达的贡献求和，这样即使两种载荷同时出现也有定义。仍从端口输入实数，$s$ 复制实数，$m$ 输出实数。入选的支路 $i$ 改发 $(c_i,F_i(h))$。注意 $c_i$ 是控制，$w$ 是实际发送的强度字段，本次发送规则才让二者相等。

开篇的上路消息在时间 $1$ 发出，沿 $u\to m$ 在时间 $2$ 到达，载荷为 $(\sqrt3-1,2\sqrt3)$。出口仍得到 $6-\sqrt3$。如果另一次设计要求单独记住强度，应让 Agg 把强度也交给本地更新。只给乘积一般不能反推出强度，例如 $(3/4,4)$ 和 $(1,3)$ 都贡献 $3$。

**让落选者保留一次接收。** 回到开篇的实数图，按收到的和选择，不缩放。在时刻 $0,1$ 连续输入同一个 $x>0$。希望两人同分时轮流加工，且 $v$ 能用上一次收到的值抵消本次变号结果。先试着决定谁记住什么，再看下面的构造。

1. 令区域历史取“尚未选择”、$u$ 或 $v$，从“尚未选择”开始。仍选报告值较大者。同分时，若上次选 $u$ 就选 $v$，其余情形选 $u$。只有一个候选时选它。每次非空选择把赢家记入区域历史。
2. 令 $v$ 的状态 $p\in\mathbb R$ 初值为零，Upd 返回旧值，Read 仍只报 $h$。这样本次快照就是旧 $p$。Next 返回 $h$，Full 沿出边发送 $-h+p$。

第一次两人同分，$u$ 入选，$v$ 落选并留下 $p=x$。第二次仍同分，区域改选 $v$，它发出 $-x+x=0$。出口在时刻 $2,3$ 依次得到 $3x,x$。若只把 $v$ 的 Next 改为入选时返回 $h$、落选时保留旧值，第二次就发出 $-x$，出口得到零。区域记住了上次选谁，节点记住了上次收到什么。二者可以独立改变。

**再跟踪两项相邻输入。** 回到实数图，撤去轮流选择、私有写入和缩放。为练习直接比较，改用分数 $h,-h$，在两条支路收到相同实数时，赢家与本节的对数评分相同，零输入仍选 $u$。取 $x(0)=3,x(1)=-2$。第二种做法只改 $s$，取 $S_s=\mathbb R$、初态零、$\operatorname{Upd}_s(q,\theta,h)=q+h$，Next 返回本次快照，Full 复制快照。

| 入口 | 两次发出的值 | 两次赢家 | 时刻 $2,3$ 的输出 |
|---|---|---|---|
| 原样复制 | $3,-2$ | $u,v$ | $9,0$ |
| 累加后复制 | $3,1$ | $u,u$ | $9,3$ |

时刻 $2$，第一项刚在 $m$ 汇合，第二项正在 $u,v$ 之间选择。入口改变后，两个无记忆支路的行为也变了。若下游各自保存副本，必须给出两份初态、更新与在途消息，才能讨论它们何时相等。

### 5.7 节点为什么可以有不同职责

一个单点状态的节点仍可作很大的函数变换。若规定单成员区域有候选时必选，该区域便不需要学习竞争。容量为一也允许选择空集。将一个节点专用于准备公共表示，另一个专用于条件变换，再用第三个合并，仍只用上述对象。称某节点为入口、记忆节点、专家、Hub 或汇合点，只概括它在给定图中的作用，不增加函数可见的自变量。同一个节点也可以兼有几项作用。

共同选择能限制一个区域内执行 Full 的节点数。它不限制各节点收到多少原子，也不限制每个候选的准备成本。若 $n$ 个互不相干的上游区域各选一个发送者，它们可以恰好使同一下游区域的 $n$ 个节点都成为候选。需要限制下游完整计算时，应检查下游自己的容量。选择器读取整个候选描述族，若用控制量转送信息，这也是一条实际的信息依赖。仅看消息图的度数会漏掉它。

将跨时间保留和使用历史的工作称为**记忆**，把生成或组合承载内容的工作称为**内容变换**，把决定参与、分量或强度的工作称为**活动控制**。这是分析函数用途的一种划分。一次 Read 可以同时使用记忆和专为选择准备的投影。参数可复用，状态仍须有唯一归属。固定参数在一次计算中不可改写，跨节点共享一个固定矩阵不会让两个节点直接读到彼此的状态。

## 6. 从输入历史到有限记录

回到只输入一次 $x=\sqrt3$ 的有系数版本。时刻 $0$ 只有 $s$ 准备、入选并发出三条消息。时刻 $1$ 有两个准备、一次共同选择、两次状态采用，只有 $u$ 执行 Full。时刻 $2$，$m$ 的一次准备收齐两条消息，最终产生一条输出。这样就能数出四次准备、三次 Full、四条内部消息。下面的递归要从端口输入自动得到这份记录，连没有选中 $v$ 的那次状态作用也要保留。

### 6.1 切面与实际输入

取 $b\in\mathbb N$。**切面** $b$ 将时间分为 $[0,b)$ 和以后，处理完左侧时还没有处理时间 $b$。定义

$$
E_x=\{(\mathrm{ext},i,k,x_i(k))\mid i\in\mathsf I,\ k\in K_i\}.
\tag{19}
$$

### 6.2 为什么只需有限输入

$$
E_{x,<b}=\{e\in E_x\mid\operatorname{time}(e)<b\},
\qquad |E_{x,<b}|\le b|\mathsf I|.
\tag{20}
$$

每个端口的时间严格递增，故每个时间至多贡献一次。即使 $E_x$ 无限，左侧也只需用这个有限集合取纤维。

### 6.3 按逻辑时间递归

对每个节点，定义递归开始时的状态：

$$
q_v^{0}=q_v^{\mathrm{init}}.
$$

对每个区域，同时定义递归开始时的选择历史：

$$
y_j^0=y_j^{\mathrm{init}}.
$$

以后，$y_j^\theta$ 表示处理时间 $\theta$ 的区域选择以前的历史。上标表示逻辑时间切面。

令 $M_{<0}^{\mathrm{send}}=\varnothing$。依次对：

$$
\theta\in[0,b)
$$

作下列递归定义：给定更小时间已经产生的消息以及当前状态，由局部函数依次确定时间 $\theta$ 的全部量。正时延保证当前产生的消息只能影响更大时间。第 6.6 节据此证明递归的唯一性。

#### 第一步：定义完整时间纤维与候选集合

假设更小逻辑时间产生的消息集合 $M_{<\theta}^{\mathrm{send}}$ 已经定义。令：

$$
B_{v,\theta}
=
B_{v,\theta}(E_{x,<b},M_{<\theta}^{\mathrm{send}}).
\tag{21}
$$

这里左边的 $B_{v,\theta}$ 是本次输入的一个确定集合。右边是式 (8) 的集合构造。从现在起，左边称为本次计算在 $(v,\theta)$ 的**完整时间纤维**。

对每个 $j\in J$ 定义：

$$
\mathcal C_{j,\theta}
=
\{v\in\mathcal R_j\mid B_{v,\theta}\ne\varnothing\}.
\tag{22}
$$

#### 第二步：为每个候选节点定义本地量

若 $v\in\mathcal C_{j,\theta}$，令它的旧状态为 $q_v^{\theta}$，并定义：

$$
h_{v,\theta}
=\operatorname{Agg}_v(\theta,B_{v,\theta}),
$$

$$
\widetilde q_{v,\theta}
=\operatorname{Upd}_v(q_v^{\theta},\theta,h_{v,\theta}).
$$

再按 $\tau_j$ 取式 (11) 中相应的描述量：

$$
d_{v,\theta}
=
\begin{cases}
\operatorname{Read}^{0}_v(\theta,h_{v,\theta}),&\tau_j=0,\\
\operatorname{Read}^{-}_v(q_v^{\theta},\theta,h_{v,\theta}),&\tau_j=-,\\
\operatorname{Read}^{+}_v(\widetilde q_{v,\theta},\theta,h_{v,\theta}),&\tau_j=+.
\end{cases}
\tag{23}
$$

#### 第三步：每个区域选择一次

定义：

$$
(\mathcal A_{j,\theta},(c_{v,\theta})_{v\in\mathcal C_{j,\theta}},y_j^{\theta+1})
=
\operatorname{SelStep}_{j,\mathcal C_{j,\theta}}
\left(
y_j^\theta,
\theta,
(d_{v,\theta})_{v\in\mathcal C_{j,\theta}}
\right).
\tag{24}
$$

当 $\mathcal C_{j,\theta}=\varnothing$ 时，第 5.3 节的规定给出：

$$
\mathcal A_{j,\theta}=\varnothing,
\qquad
y_j^{\theta+1}=y_j^\theta.
$$

#### 第四步：定义本次计算状态与下一持久状态

对 $v\in\mathcal C_{j,\theta}$，先定义：

$$
q^{\mathrm{cmp}}_{v,\theta}
=
\begin{cases}
\widetilde q_{v,\theta},
&v\in O_j(\mathcal C_{j,\theta},\mathcal A_{j,\theta}),\\
q_v^\theta,&\text{其余候选节点}.
\end{cases}
\tag{25a}
$$

再对所有 $v\in\mathcal R_j$ 定义：

$$
q_v^{\theta+1}
=
\begin{cases}
\operatorname{Next}_v(q_v^\theta,q^{\mathrm{cmp}}_{v,\theta},
\theta,h_{v,\theta},\mathbf1[v\in\mathcal A_{j,\theta}],c_{v,\theta}),
&v\in\mathcal C_{j,\theta},\\
q_v^\theta,&v\notin\mathcal C_{j,\theta}.
\end{cases}
\tag{25}
$$

不属于候选集合的节点没有本次控制量、计算快照或状态延续作用。其持久状态保持不变。

#### 第五步：激活节点产生内部消息与外部输出

对每个 $v\in\mathcal A_{j,\theta}$ 定义：

$$
(f^A_{v,\theta},f^O_{v,\theta})
=
\operatorname{Full}_v
(q^{\mathrm{cmp}}_{v,\theta},\theta,h_{v,\theta},c_{v,\theta}).
\tag{26}
$$

定义时间 $\theta$ 产生的消息集合：

$$
\begin{aligned}
M_\theta
=\{&(\mathrm{msg},\theta,a,y)
\mid
j\in J,\ v\in\mathcal A_{j,\theta},\\
&a\in\operatorname{Out}(v),\\
&f^A_{v,\theta}(a)=y\in P\}.
\end{aligned}
\tag{27}
$$

定义时间 $\theta$ 产生的外部输出记录集合：

$$
\begin{aligned}
Z_\theta
=\{&(\mathrm{out},\theta,o,y)
\mid
j\in J,\ v\in\mathcal A_{j,\theta},\\
&o\in\operatorname{OutPort}(v),\\
&f^O_{v,\theta}(o)=y\in P\}.
\end{aligned}
\tag{28}
$$

最后令：

$$
M_{<\theta+1}^{\mathrm{send}}=M_{<\theta}^{\mathrm{send}}\cup M_\theta.
$$

这就同时完成节点状态与选择历史从时间 $\theta$ 到 $\theta+1$ 的递归。

注意，由式 (7) 和 $\delta(a)>0$，任意 $m\in M_\theta$ 都满足：

$$
\operatorname{time}(m)=\theta+\delta(\operatorname{edge}(m))>\theta.
\tag{29}
$$

所以时间 $\theta$ 才产生的消息不会反过来改变式 (21) 已经定义的当前时间纤维。

### 6.4 节点事件、区域选择事件与四类作用

本节将以下集合中的元素称为事件。一次发生对应其中一个元素。

固定输入 $x$ 以及式 (21)--(29) 的递归结果，定义**节点事件集合**：

$$
\mathcal E_{x,<b}^{\mathrm{node}}
=
\{(v,\theta)\in V\times[0,b)
\mid B_{v,\theta}\ne\varnothing\}.
$$

一个元素：

$$
e=(v,\theta)\in\mathcal E_{x,<b}^{\mathrm{node}}
$$

称为输入 $x$ 的一个**节点事件**。它的节点坐标是 $v$，逻辑时间坐标是 $\theta$。本文直接用二元组 $(v,\theta)$ 表示这个事件，不再另外创造一个具有相同坐标的对象。

节点事件 $(v,\theta)$ 所处理的输入是完整时间纤维 $B_{v,\theta}$。前者是 $V\times\mathbb N$ 中的一个二元组，后者是 $\mathcal P_{\mathrm{fin}}(\mathsf{Atom}_v)$ 中的一个有限集合。因此：

- 一个时间纤维含有多个原子时，仍然只对应一个节点事件。
- $B_{v,\theta}=\varnothing$ 时，$(v,\theta)$ 不属于节点事件集合。
- $(v,\theta)$ 与 $(v',\theta)$ 在 $v\ne v'$ 时是两个不同的节点事件。
- 即使 $v\notin\mathcal A_{\rho(v),\theta}$，只要 $B_{v,\theta}\ne\varnothing$，$(v,\theta)$ 仍然是节点事件。

节点事件的逻辑时间坐标没有定义机器执行时刻或持续长度。$q_v^\theta$ 是处理这个节点事件以前的状态，$q^{\mathrm{cmp}}_{v,\theta}$ 是本次计算快照，$q_v^{\theta+1}$ 是按式 (25) 留给后续节点事件的持久状态。

再定义**区域选择事件集合**：

$$
\mathcal E_{x,<b}^{\mathrm{sel}}
=
\{(j,\theta)\in J\times[0,b)
\mid\mathcal C_{j,\theta}\ne\varnothing\}.
$$

其中的元素 $(j,\theta)$ 称为输入 $x$ 的一个**区域选择事件**。它表示把区域 $j$ 在时间 $\theta$ 的旧选择历史与整个候选描述量族一次交给式 (24)，并共同确定激活集合、局部控制族与下一选择历史。当候选集合为空时，式 (24) 仍规定激活集合为空、选择历史不变，但本文不把这个恒等位置收入 $\mathcal E_{x,<b}^{\mathrm{sel}}$。

由式 (22) 立即得到：

$$
\mathcal C_{j,\theta}
=
\{v\in\mathcal R_j\mid
(v,\theta)\in\mathcal E_{x,<b}^{\mathrm{node}}\}.
$$

所以同一区域、同一逻辑时间的一个或多个节点事件共同对应一个区域选择事件。区域选择事件是否存在由 $\mathcal C_{j,\theta}$ 是否非空决定，不由 $\mathcal A_{j,\theta}$ 是否非空决定。

每个节点事件包含两个必有的函数作用。若节点被激活，还包含一个完整输出作用。每个区域选择事件包含一个选择作用。取四个两两不同的标签

$$
\mathsf{ActKind}
=
\{\mathrm{prep},\mathrm{select},\mathrm{adopt},\mathrm{full}\}.
$$

对 $(v,\theta)\in\mathcal E_{x,<b}^{\mathrm{node}}$ 定义：

$$
P_{v,\theta}=(\mathrm{prep},v,\theta),
\qquad
U_{v,\theta}=(\mathrm{adopt},v,\theta).
$$

$P_{v,\theta}$ 取完整时间纤维和旧持久状态，确定 $h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta}$。$U_{v,\theta}$ 取本次选择结果，确定 $q^{\mathrm{cmp}}_{v,\theta}$ 与 $q_v^{\theta+1}$。对 $(j,\theta)\in\mathcal E_{x,<b}^{\mathrm{sel}}$ 定义：

$$
S_{j,\theta}=(\mathrm{select},j,\theta).
$$

它确定 $\mathcal A_{j,\theta}$、完整局部控制族以及 $y_j^{\theta+1}$。对每个 $v\in\mathcal A_{j,\theta}$ 定义：

$$
F_{v,\theta}=(\mathrm{full},v,\theta),
$$

它确定式 (26) 的完整输出值。相应的四个有限集合记为：

$$
\begin{aligned}
\mathscr V_{x,<b}^P
&=\{P_{v,\theta}\mid(v,\theta)\in\mathcal E_{x,<b}^{\mathrm{node}}\},\\
\mathscr V_{x,<b}^S
&=\{S_{j,\theta}\mid(j,\theta)\in\mathcal E_{x,<b}^{\mathrm{sel}}\},\\
\mathscr V_{x,<b}^U
&=\{U_{v,\theta}\mid(v,\theta)\in\mathcal E_{x,<b}^{\mathrm{node}}\},\\
\mathscr V_{x,<b}^F
&=\{F_{v,\theta}\mid \theta<b,\ v\in\mathcal A_{\rho(v),\theta}\}.
\end{aligned}
$$

令：

$$
\mathscr V_{x,<b}^{\mathrm{ev}}
=
\mathscr V_{x,<b}^P\sqcup\mathscr V_{x,<b}^S
\sqcup\mathscr V_{x,<b}^U\sqcup\mathscr V_{x,<b}^F.
$$

四类作用的首标签互异，所以这里的 $\sqcup$ 符合第 1.1 节的不交性要求。

先固定切面 $b$，只考虑时间小于 $b$ 的作用，下式暂略去切面下标。式 (22)--(26) 已经给每个作用坐标唯一赋值。把下列带标签值族定义为**规范作用记录** $\mathcal T_x^{\mathrm{act}}$：

$$
\begin{aligned}
\mathcal T_x^{\mathrm{act}}(P_{v,\theta})
&=(h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta}),\\
\mathcal T_x^{\mathrm{act}}(S_{j,\theta})
&=(\mathcal A_{j,\theta},
(c_{v,\theta})_{v\in\mathcal C_{j,\theta}},
y_j^{\theta+1}),\\
\mathcal T_x^{\mathrm{act}}(U_{v,\theta})
&=(q^{\mathrm{cmp}}_{v,\theta},q_v^{\theta+1}),\\
\mathcal T_x^{\mathrm{act}}(F_{v,\theta})
&=(f^A_{v,\theta},f^O_{v,\theta}).
\end{aligned}
$$

这些元组是作用的**结果**。调用标签另保留所需输入，用来辨别实际取过的自变量：

$$
\begin{aligned}
\operatorname{Lab}_P(v,\theta)
&=(B_{v,\theta},q_v^\theta,h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta}),\\
\operatorname{Lab}_S(j,\theta)
&=(\mathcal C_{j,\theta},y_j^\theta,(d_{v,\theta})_{v\in\mathcal C_{j,\theta}},
\mathcal A_{j,\theta},(c_{v,\theta})_{v\in\mathcal C_{j,\theta}},y_j^{\theta+1}).
\end{aligned}
$$

投影 $\operatorname{res}_P(B,q,h,\widetilde q,d)=(h,\widetilde q,d)$ 与 $\operatorname{res}_S(C,y,d,A,c,y')=(A,c,y')$ 取得规范结果。$\operatorname{Lab}_U,\operatorname{Lab}_F$ 直接取相应结果。准备时的旧状态 $q$ 仍是 Next 的独立输入，须从状态边界保存，或从完整 $\operatorname{Lab}_P$ 读取。例如，同一时刻、同一纤维下若有两个可达的旧状态，且 Upd 与 Read 均为常函数，两次准备便得到相同三元组。仅凭它无法区分这两个旧状态。

### 6.5 一份记录的坐标

定义：

$$
M_{<b}^{\mathrm{send}}=\bigcup_{\theta<b}M_\theta,
\qquad
Z_{<b}=\bigcup_{\theta<b}Z_\theta.
\tag{30}
$$

注意 $M_{<b}^{\mathrm{send}}$ 按**发送时间**截断。某条消息即使到达时间不小于 $b$，只要由 $\theta<b$ 的事件产生，也已经属于这个集合。

定义切面 $b$ 以下的完整记录：

$$
\begin{aligned}
\mathcal T_{x,<b}
=\bigl(&
(B_{v,\theta})_{v\in V,\,\theta<b},
(\mathcal C_{j,\theta},\mathcal A_{j,\theta})_{j\in J,\,\theta<b},\\
&(h_{v,\theta},\widetilde q_{v,\theta},d_{v,\theta},
c_{v,\theta},q^{\mathrm{cmp}}_{v,\theta})_
{\theta<b,\,v\in\mathcal C_{\rho(v),\theta}},\\
&(q_v^\theta)_{v\in V,\,0\le\theta\le b},
(y_j^\theta)_{j\in J,\,0\le\theta\le b},\\
&(f^A_{v,\theta},f^O_{v,\theta})_
{\theta<b,\,v\in\mathcal A_{\rho(v),\theta}},
M_{<b}^{\mathrm{send}},Z_{<b}
\bigr).
\end{aligned}
\tag{31}
$$

这一定义没有要求 $\mathcal T_{x,<b}$ 以后最终出现一个“最后事件”。其中 $c$ 和 $q^{\mathrm{cmp}}$ 按实际候选事件记录，$q$ 则保存最终持久状态，包括没有事件的空闲时刻。两者不能互相替代。

### 6.6 有限切面的主定理

> [!theorem] 定理 1：每个有限切面的记录存在、有限且唯一
> 固定第 1--5 节的全部集合、函数、参数和式 (3)--(4) 的输入历史。对每个 $b\in\mathbb N$，式 (21)--(31) 唯一确定一个有限记录 $\mathcal T_{x,<b}$。此外：
>
> $$
> \begin{aligned}
> |E_{x,<b}|&\le b|\mathsf I|,\\
> |\mathcal E^{\mathrm{node}}_{x,<b}|&\le b|V|,\\
> |\mathcal E^{\mathrm{sel}}_{x,<b}|&\le b|J|,\\
> |M_{<b}^{\mathrm{send}}|&\le b|A|,\\
> |Z_{<b}|&\le b|\mathsf O|.
> \end{aligned}
> \tag{32}
> $$

**证明。** 对 $\theta\in[0,b)$ 归纳。

在 $\theta=0$，没有发送时间更小的内部消息。式 (21) 的每个纤维由时间为 $0$ 的外部输入唯一确定，而且由式 (20) 为有限集合。第 4--5 节中全函数按式 (22)--(28) 的顺序给出唯一结果。

假设所有发送时间小于 $\theta$ 的消息，以及当前旧状态与旧历史都已唯一确定。式 (29) 表明时间 $\theta$ 的纤维只可能包含外部输入和更早时间产生的消息。这些对象已经确定且只有有限多个。随后只需有限次已给全函数的求值，所以时间 $\theta$ 的全部坐标唯一。

固定 $v,\theta$ 至多有一个节点事件，固定 $j,\theta$ 至多有一个选择事件。固定 $\theta$ 的激活节点在每条出边上至多产生一条消息。因为每条边只有一个源节点，所以固定 $(a,\theta)$ 至多对应一条消息。输出端口同理。结合式 (20)，便得到式 (32)，从而整个记录有限。$\square$

定理 1 中的“有限”首先表示有限集合与有限次抽象函数作用。若要进一步断言某台机器能在有限墙钟时间内算完，还必须假设第 4--5 节的每个全函数都有一个会终止的实现。集合论中的全函数不会自动附送算法与复杂度界。

### 6.7 不同切面彼此相容

若 $0\le c<b$，令 $\operatorname{Res}_c(\mathcal T_{x,<b})$ 表示按式 (31) 限制记录。保留逻辑时间小于 $c$ 的全部纤维、候选集合、激活集合和作用坐标，空纤维和空集合也保留。消息按发送时间小于 $c$ 截取，输出按输出时间小于 $c$ 截取。节点状态和选择历史均保留 $0,\ldots,c$ 的坐标。

> [!corollary] 推论 2：切面限制相容
> 对任意 $0\le c<b$：
> $$
> \operatorname{Res}_c(\mathcal T_{x,<b})
> =\mathcal T_{x,<c}.
> \tag{33}
> $$

**证明。** $c=0$ 时两边只留下初态与初始历史。$c>0$ 时，两边在时间 $0$ 使用相同输入与初态。若在所有更小时间相同，则式 (21)--(28) 的自变量逐项相同。因此对 $\theta<c$ 归纳即可。$\square$

所以一次可能无限延续的计算可以严格定义为相容族：

$$
(\mathcal T_{x,<b})_{b\in\mathbb N}.
$$

这里每个成员都有限。整个族不必在某个有限 $b$ 后保持不变。

> [!theorem] 定理 3：输入前缀不变性
> 固定第 1--5 节除输入载荷函数以外的全部规格，特别是各端口的位置域 $K_i$ 和注入日程 $\iota_i$。若两份输入历史 $x,x'$ 满足 $E_{x,<b}=E_{x',<b}$，则
> $$
> \mathcal T_{x,<b}=\mathcal T_{x',<b}.
> $$

**证明。** 两边初态与初始历史相同。对 $\theta<b$ 归纳。日程相同，因此从两个相等的记录集合中取出恰在 $\theta$ 注入的项，结果仍相同。时间不小于 $b$ 的记录从未进入式 (21) 的当前纤维。由更早时间产生的内部消息又由归纳假设相同。$\square$

由相容性，记 $M^\infty=\bigcup_{b\in\mathbb N}M_{<b}^{\mathrm{send}}$。同一作用出现在两个切面左侧时，其结果相同，故第 6.4 节的作用值无须再以切面为下标。

为什么要固定日程？设只有一条外部记录 $(\mathrm{ext},i,0,3)$，目标为 $s$，没有内部边。一次在时刻 $0$ 注入，另一次在时刻 $1$ 注入。切面 $2$ 左侧的外部记录集合相同，$B_{s,0}$ 却一次非空、一次为空。注入时间由式 (4) 给出，记录本身没有这个坐标。

比较不同长度的输入时，可允许位置域不同。仍要求公共位置的日程相同、其余规格相同，因位置域而改变定义域的函数在公共自变量上相同。若左侧外部记录集合相同，上述逐时刻证明仍适用。特别地，未来长度不能另作选择的输入。

## 7. 函数作用之间的依赖

### 7.1 直接依赖边

本节的事件图采用**边关系**表示：边集是下列笛卡尔积的一个子集：

$$
\mathscr V^{\mathrm{ev}}_{x,<b}
\times\mathscr V^{\mathrm{ev}}_{x,<b}.
$$

与式 (1) 的消息图不同，每条事件边没有另设边标识符。

函数作用事件之间只加入以下直接依赖：

1. 同一时间的函数依赖：

   $$
   P_{v,\theta}\longrightarrow S_{j,\theta}
   \longrightarrow U_{v,\theta},
   \qquad
   P_{v,\theta}\longrightarrow U_{v,\theta},
   $$

   其中 $j=\rho(v)$、$v\in\mathcal C_{j,\theta}$。若 $v$ 激活，再加入：

   $$
   U_{v,\theta}\longrightarrow F_{v,\theta},
   \qquad
   P_{v,\theta}\longrightarrow F_{v,\theta},
   \qquad
   S_{j,\theta}\longrightarrow F_{v,\theta}.
   $$

   其中 $P_{v,\theta}\to U_{v,\theta}$ 记录快照与 Next 对准备调用所保留旧状态、本地内容和候选新状态的读取，$P_{v,\theta}\to F_{v,\theta}$ 记录完整输出读取本地内容，$S_{j,\theta}\to F_{v,\theta}$ 记录完整输出直接读取控制量。

2. 同一节点相邻两个实际节点事件之间的状态边：

   $$
   U_{v,\theta}\longrightarrow P_{v,\theta'}
   \qquad(\theta<\theta');
   $$

3. 同一区域相邻两个实际选择事件之间的历史边：

   $$
   S_{j,\theta}\longrightarrow S_{j,\theta'}
   \qquad(\theta<\theta');
   $$

4. 若 $F_{u,\eta}$ 沿 $a$ 产生一条在切面内到达 $v$ 的消息，则加入：

   $$
   F_{u,\eta}\longrightarrow
   P_{v,\eta+\delta(a)}.
   $$

第 2、3 项中的“相邻”表示两者之间没有同一节点或同一区域的另一个实际事件。即使 $P\to U$、$P\to F$ 与 $S\to F$ 已被同刻路径蕴含，仍因它们表示直接函数自变量而保留。其余间接依赖只由有向路径表示，不重复加入全部远距离边。

事件图只登记实际发生的函数作用。某条入边没有发送消息，图里就没有这条消息带来的依赖边。求值者要断定纤维已经收齐，仍须排除这条边晚些时候补入消息的可能。对给定记录检查函数依赖和在记录尚未求完时确认它的范围，是两个不同的问题。

跨时间状态边仍从 $U$ 出发，因为下一持久状态由 Next 确定。Full 不回写状态或本次选择历史。其结果若影响后续选择，只能先经已声明的正时延消息进入后续纤维。

令：

$$
\mathscr A^{\mathrm{ev}}_{x,<b}
\subseteq
\mathscr V^{\mathrm{ev}}_{x,<b}
\times\mathscr V^{\mathrm{ev}}_{x,<b}
$$

**恰好**由上述四类有序事件对组成，并正式定义有限切面函数作用事件图：

$$
\mathscr G^{\mathrm{ev}}_{x,<b}
=\bigl(\mathscr V^{\mathrm{ev}}_{x,<b},
\mathscr A^{\mathrm{ev}}_{x,<b}\bigr).
$$

“恰好”排除了任何未声明的依赖边。间接依赖只由这张图中的有向路径表示。

### 7.2 事件秩

定义：

$$
\begin{aligned}
\operatorname{rank}(P_{v,\theta})&=(\theta,0),\\
\operatorname{rank}(S_{j,\theta})&=(\theta,1),\\
\operatorname{rank}(U_{v,\theta})&=(\theta,2),\\
\operatorname{rank}(F_{v,\theta})&=(\theta,3),
\end{aligned}
\tag{34}
$$

并在 $\mathbb N\times\{0,1,2,3\}$ 上使用字典序：$(\theta,r)<_{\mathrm{lex}}(\theta',r')$ 当且仅当 $\theta<\theta'$，或 $\theta=\theta'$ 且 $r<r'$。

> [!theorem] 定理 4：有限切面事件图是有限 DAG
> 第 6.4、7.1 节定义的事件图有限，并且每条依赖边都严格增加式 (34) 的秩。因此它不含有向环。

**证明。** 有限性由定理 1 得到。同刻依赖严格增加第二坐标。节点状态边和选择历史边严格增加第一坐标。消息边由 $\delta(a)>0$ 严格增加第一坐标。因此每条边都严格增加字典序。若存在有向环，沿环严格增加秩以后又回到原秩，矛盾。$\square$

所以必须区分：

- **空间有向环**：固定消息图 $G$ 中的有向环。
- **有限切面事件 DAG**：一次输入、一个切面所实例化的有限函数依赖图。

空间图可以含环，有限切面的事件图按逻辑时间与作用次序严格递增。

一张已知事件图只含实际出现的作用。尚未收齐消息时，求值者还要证明本次纤维与共同选择的范围已经完整。否则，后来的一条消息就能改变本次的函数自变量。无环性本身不给出这份证明。

## 8. 怎样在两个时间之间继续计算

### 8.1 跨越切面的在途消息

定义：

$$
W_b
=\{m\in M_{<b}^{\mathrm{send}}
\mid
\operatorname{time}(m)\ge b\}.
\tag{35}
$$

由于 $m\in M_{<b}^{\mathrm{send}}$ 已经蕴含 $\operatorname{send}(m)<b$，式 (35) 等价于：

$$
W_b
=\{m\in M^\infty\mid
\operatorname{send}(m)<b\le\operatorname{time}(m)\}.
$$

边界必须包含等号：恰在时间 $b$ 到达的消息还没有被时间小于 $b$ 的节点事件消费。

当前节点规格还能给出一个与 $b$ 无关的界：

$$
|W_b|\le\sum_{a\in A}\delta(a).
\tag{36}
$$

**证明。** 固定边 $a$。跨越切面的消息发送时间 $\eta$ 必须满足：

$$
\max(0,b-\delta(a))\le\eta<b.
$$

其中至多有 $\delta(a)$ 个自然数。每个 $(a,\eta)$ 至多产生一条消息。再对全部边求和。$\square$

式 (36) 依赖“每个节点事件在每条出边上至多产生一条消息”。若以后允许一次产生任意大小批，这个界必须重证，不能只保留同一个 $W_b$ 名字。

### 8.2 切面状态

定义切面 $b$ 的未来计算状态：

$$
Q_b
=
\left(
b,
(q_v^b)_{v\in V},
(y_j^b)_{j\in J},
W_b
\right).
\tag{37}
$$

完整切面要求左侧所有应有的作用都已完成，所有发送记录都已纳入。四个坐标分别保存：

1. 绝对逻辑时间。
2. 每个节点完成所有逻辑时间 $\theta<b$ 的 Next 后所得持久状态。
3. 每个区域完成所有逻辑时间 $\theta<b$ 的选择作用后所得历史。
4. 已由左侧产生、但将在右侧到达的消息。

### 8.3 从切面状态恢复

固定 $c\ge b$。给定 $Q_b$ 与未来外部记录：

$$
E_{x,[b,c)}
=\{e\in E_x\mid b\le\operatorname{time}(e)<c\}.
$$

从 $q_v^b,y_j^b$ 开始，对 $\theta\in[b,c)$ 把式 (21) 改成：

$$
\begin{aligned}
B^{b\to c}_{v,\theta}
=\{z\in
E_{x,[b,c)}\cup W_b
\cup\bigcup_{\eta\in[b,\theta)}M^{b\to c}_\eta
\mid{}&
\operatorname{target}(z)=v,\\
&\operatorname{time}(z)=\theta\}.
\end{aligned}
\tag{38}
$$

其余步骤按式 (22)--(28) 原样执行。在终点 $c$，对旧在途消息与本段新消息的整个并集按到达时间过滤，定义：

$$
W_c
=
\left\{m\in
W_b\cup\bigcup_{\eta\in[b,c)}M^{b\to c}_\eta
\;\middle|\;
\operatorname{time}(m)\ge c
\right\}.
$$

因此，已经在 $[b,c)$ 到达并被消费的旧 $W_b$ 消息不会继续留在 $W_c$。

当 $c=b$ 时，区间为空。约定不调用任何局部函数，并原样返回 $Q_b$。

> [!theorem] 定理 5：切面状态的充分性
> 固定与定理 3 相同的规格，取 $b\le c$。若两段合法过去在同一个切面 $b$ 上得到相同 $Q_b$，并且在 $[b,c)$ 内得到相同的外部输入记录，则式 (38) 在这段有限区间中产生相同的时间纤维、全部式 (22)--(28) 坐标与下一切面状态。这包括候选集合、控制量、计算快照、持久状态、选择历史、消息和输出。

**证明。** 若 $c=b$，两边都原样返回。否则在时间 $b$，两次恢复具有相同绝对时间、节点状态、选择历史、跨界消息与当前外部输入，所以式 (38) 相同。式 (22)--(28) 都是确定函数，因而本时刻结果相同。对后续时间作归纳即可。$\square$

所以 $Q_b$ 是本文未来语义的一个充分统计量。本文没有声称它是所有等价编码中最小的。若实现中的函数还能读取隐藏日志、墙钟、未登记随机数发生器或共享可变状态，则式 (37) 将不再充分，那些对象必须显式进入状态或切面状态。

### 8.4 区间转导

固定第 1--5 节除输入载荷函数以外的全部规格数据，包括 $(K_i,\iota_i)_{i\in\mathsf I}$。令 $\mathfrak X$ 为所有类型正确的输入历史 $x'=(x'_i:K_i\to P)_{i\in\mathsf I}$。第 6 节的规范递归为每个 $x'\in\mathfrak X$ 和有限切面 $a$ 唯一给出切面状态，以下写成 $Q_a(x')$。定义：

$$
\operatorname{Reach}_a
=\{Q_a(x')\mid x'\in\mathfrak X\},
$$

以及对 $a\le b$ 定义相容、完整的区间输入域：

$$
\operatorname{Adm}_{a,b}
=
\left\{
\bigl(Q_a(x'),E_{x',[a,b)}\bigr)
\;\middle|\;
x'\in\mathfrak X
\right\}.
\tag{39}
$$

因此，“$Q_a$ 可达”现在精确表示 $Q_a\in\operatorname{Reach}_a$。“输入片段与过去相容且完整”精确表示相应二元组属于 $\operatorname{Adm}_{a,b}$。这里的完整性要求包含某个见证输入历史在整个区间中的全部记录。见证 $x'$ 本身不作为求值器可读的额外坐标。

令 $\mathsf{Rec}_{a,b}$ 为所有具有下文所列标签、定义域和值域的区间记录元组所成的环境集合。这个环境集合只给函数一个共同余域，不另外加入“合法”谓词。定义区间转导：

$$
\begin{aligned}
\Phi_{a,b}:
\quad &\operatorname{Adm}_{a,b}
\longrightarrow\mathsf{Rec}_{a,b}\times\operatorname{Reach}_b,\\
\Phi_{a,b}
\bigl(Q_a(x'),E_{x',[a,b)}\bigr)
&=
\bigl(\mathcal U_{x',[a,b)},Q_b(x')\bigr),
\end{aligned}
\tag{40}
$$

其中 $\mathcal U_{x',[a,b)}$ 保存本区间的全部式 (21)--(28) 坐标，包括 $a\le\theta<b$ 的纤维、本地量、候选、激活与作用结果，$a\le\theta\le b$ 的节点状态和历史，以及发送时间位于 $[a,b)$ 的新消息和输出时间位于 $[a,b)$ 的新输出。它不把 $W_a$ 重复登记成“本段新产生的消息”。若两个见证输入历史给出同一个 $(Q_a,E_{[a,b)})$，定理 5 对相同切面状态和相同区间输入的归纳给出相同的 $\mathcal U_{[a,b)}$ 与 $Q_b$，所以式 (40) 定义与见证选择无关的函数。$\Phi_{a,b}$ 的函数值由该二元组确定。

对空区间定义：

$$
\Phi_{a,a}(Q_a,\varnothing)=(\mathcal U_{[a,a)},Q_a)
\qquad(Q_a\in\operatorname{Reach}_a),
$$

其中第一项只含时间 $a$ 的边界状态与历史，是空区间的恒等记录。

若第一段转导的输出切面状态与第二段转导的输入切面状态是同一个完整 $Q_b$，定义 $\mathcal U_{x,[a,b)}\odot_b\mathcal U_{x,[b,c)}$ 为两段区间记录的规范粘合：

- 事件坐标按逻辑时间不交地并合。
- 新消息按发送时间不交地并合。
- 两份边界状态与选择历史在时间 $b$ 的共同坐标上识别一次。
- $W_b$ 只作为第二段的输入边界，不作为本段新生成的记录重复出现。

空区间记录是这个粘合的单位元。

### 8.5 复合定理

> [!theorem|keep] 定理 6：切面复合
> 任取 $a\le b\le c$ 与 $x\in\mathfrak X$，并记 $Q_a=Q_a(x)$、$Q_b=Q_b(x)$、$Q_c=Q_c(x)$。因此下列三个输入对分别属于 $\operatorname{Adm}_{a,b}$、$\operatorname{Adm}_{b,c}$ 与 $\operatorname{Adm}_{a,c}$。若：
> $$
> \begin{aligned}
> \Phi_{a,b}(Q_a,E_{x,[a,b)})
> &=(\mathcal U_{x,[a,b)},Q_b),\\
> \Phi_{b,c}(Q_b,E_{x,[b,c)})
> &=(\mathcal U_{x,[b,c)},Q_c),
> \end{aligned}
> $$
> 则：
> $$
> \Phi_{a,c}(Q_a,E_{x,[a,c)})
> =
> \left(
> \mathcal U_{x,[a,b)}\odot_b\mathcal U_{x,[b,c)},
> Q_c
> \right).
> \tag{41}
> $$

**证明。** 第一段在时间 $b$ 给出的节点状态与选择历史，按定义就是一次执行到达同一切面时的相应坐标。第一段给出的 $W_b$ 恰好包含所有更早产生而将在时间不小于 $b$ 到达的消息。

因此，一次执行的式 (21) 与分段执行的式 (38) 虽取自不同的原始并集，但在时间 $b$ 按目标节点与到达时间过滤后产生相同纤维：第一段的 $W_b$ 恰好保留更早产生且到达时间不小于 $b$ 的消息，到达时间小于 $b$ 的记录则都被过滤掉。假设两者直到 $\theta-1$ 相同，则它们已经新产生的消息相同，时间 $\theta$ 的纤维以及式 (22)--(28) 的全部函数值也相同。对 $\theta\in[b,c)$ 归纳，得到两段未来记录相同。

在切面 $c$，两种执行都对“先前 $W_a$ 与区间 $[a,c)$ 新消息”的整个并集应用 $\operatorname{time}(m)\ge c$ 这一过滤条件，所以最终 $W_c$、节点状态和选择历史也相同。规范粘合的定义随后给出式 (41)。$\square$

令：

$$
Q_0=\left(0,(q_v^{\mathrm{init}})_{v\in V},
(y_j^{\mathrm{init}})_{j\in J},\varnothing\right).
$$

反复应用定理 6，便得到“一次推进到 $c$”与“沿任意完整逻辑时间切面分块推进到 $c$”的精确等价。这个等式给出分块正确性。各块的工作量与并行深度另行分析。

### 8.6 手算一次中断

对 §5.6 最后一张表的累加版本取 $b=2$。此时 $q_s^2=1$，第一项的直达值 $3$ 和经 $u$ 得到的值 $6$ 都在时间 $2$ 到达。第二项在时间 $1$ 发出的三条消息也在途中，其中两条在时间 $2$ 到达 $u,v$，一条在时间 $3$ 到达 $m$。所以 $|W_2|=5$。继续一步，$m$ 输出 $9$，第二项选出 $u$，发出值 $2$。$W_3$ 还含直达值 $1$ 和这个值 $2$。再走一步，得 $3$，在途集合变空。若在切面 $2$ 删除恰在边界到达的消息，两个输出都会改变。

若没有任何输入落在 $[2,3)$，也不能据此把这一步跳过。上例正是在这段没有新注入的时间里，旧消息触发了两个区域的选择。只有确认所有节点纤维都空，才能按恒等规则越过该时刻，仍须保留更晚到达的在途消息。

完整切面只须为将来的计算保留式 (37)。已产生的外部输出另行保存，才能重建全程输出。在某个 Full 尚未完成时停止，尚待使用的控制和快照也须保存，不能把这种中途状态当作完整切面。

## 9. 同一递归的不同结构条件

每次都从四节点图出发，只在时刻 $0$ 注入一份正数 $x$，选中 $u$，不缩放。改变日程时另行注明。

- **提前到达。** 把直达边改成一拍。$m$ 在时刻 $1$ 输出 $x$，在时刻 $2$ 输出 $2x$。若想合并，必须恢复对齐，或告诉节点保存什么、由哪条消息触发下一次处理。没有消息时它不会自行醒来。
- **逐层接长。** 复制一段，给新节点独立名字，让 $m$ 把和沿一拍的边发往新入口，输出端口移到新出口。两段各用两拍，连接用一拍。新入口何时收到消息，现在可以从路径求出。
- **按位置结算。** 在原图上给三组节点取秩 $1,2,3$，在 $4t+1$ 注入。支路在 $4t+2$ 选择，出口在 $4t+3$ 汇合。每条边的时延都等于秩差，各位置互不混合。这个日程与 §5.6 的连续注入不同。
- **让信号返回。** 在原图上添一条 $m\to s$ 的一拍边。令 $m$ 在端口输出的同时沿新边发送相同的值，$s$ 仍将同刻输入求和。只在时刻 $0$ 注入正数 $x$，便在时刻 $2,5,8$ 依次输出 $3x,9x,27x$。取到时刻 $8$ 的输出，只需算到切面 $9$，无需等待回路停止。

这些变化分别引出下列数学问题。

1. 固定空间图无环，输入有限且各端口非空、输出端口集合非空时，沿实际消息逆向追溯可以给出最后到达时间的统一上界。[[timed-dag-region-selector-learning-note|TimedDAG]] 证明此事，并讨论怎样逐步确认哪些值已经齐备。
2. 使同一位置的所有通路按固定时刻会合，区域又严格分层，就能按输入位置重排成一次次结算。[[settlegraph-learning-note|SettleGraph]] 给出充分条件与嵌入。
3. 若要把多个位置联合求值，还需说明哪些输入已知，怎样由局部函数得到整个区间的状态与输出。[[timed-dag-chunk-prefill-learning-note|分块预填充]] 分别研究这两个条件。
4. 空间上允许反馈时，正时延仍保证本文的全部有限切面结论。[[positive-delay-graph-finite-cut-learning-note|PositiveDelayGraph]] 研究在线推进、跨分量选择与反馈造成的自适应轮次。

**按到达时刻重排。** 用 §5.6 的对数评分，不缩放，没有记忆。直达边走一拍。时刻 $0$ 输入 $x>0$，时刻 $1$ 输入 $y<0$。第一项选 $u$，第二项选 $v$。把发往 $m$ 的消息按到达时刻列出，横线表示缺席。

| 来路 | 时刻 $1$ | 时刻 $2$ | 时刻 $3$ |
|---|---:|---:|---:|
| 直达 | $x$ | $y$ | — |
| 支路 | — | $2x$ | $-y$ |
| 输出 | $x$ | $2x+y$ | $-y$ |

逐拍读表，一列就是出口的一次处理。若一开始就知道整个输入，也可以先让 $s$ 给出整行直达值和两项发往各支路的输入。两个时刻的选择互相独立。把入选者的结果按到达时刻放进第二行，再逐列相加，得到相同输出。这里用时间标出谁和谁相遇，并不要求机器一次只算一列。

换成轮流选择时，各拍选择之间会有依赖。仍有一处可以分开。若已知本区整段输入和起始状态，且本区没有内部消息边，P、S、U 可以按时间先求出所有快照、入选结果和控制，因为 Next 与区域历史更新都不读本拍的 F。保留这些量和本地内容，就可以把同一节点入选的各拍放在一起求 F。

[[timed-dag-chunk-prefill-learning-note#6.3 分层推进算法|分块预填充定理 4]] 给出整网保证。起始切面相容，区间内的外部输入已经齐备，每条边都严格通往更高层的区域。若每区有精确的整窗状态算法，每个节点也能精确合批求剩余的 F，等前驱区域处理完整窗后，每个区域至多用一个状态块，每个节点至多再用一批完整输出。证明按区域层次归纳，不要求同一输入的各路对齐。块内可能仍有串行递推。若有反馈环，就不能沿环给区域排出严格递增的层次，须另查可用的分块和依赖。
