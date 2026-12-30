---
type: mathematical-learning-note
status: active
cssclasses:
  - textbook-math
tags:
  - tide
  - mathematics
  - constructions
  - semantic-anchor
  - learning-note
---

# 让强度随内容继续传播

在[四节点图](building-a-network-learning-note.md)上，汇合点可以只消费一次系数。现在试着逐段保留强度。若同一时刻三个节点都收到消息，其中只有一个获准发送，另两个节点的本次接收还会影响以后吗？

沿用[共同语义](../tide-learning-note.md)的节点、区域和逻辑时间。这里让全部候选保留本次写入，让获选者把发送强度和内容一起交给下游。下游再用强度决定融合、写入以及下一次发送的范围。这样可以分别追踪一条消息留下的记忆和继续向前传播的影响。

## 1. 消息、输入与候选

### 1.1 图、载荷与候选

图、消息、完整纤维和候选集合沿用[共同教材 §2—5](../tide-learning-note.md#2-固定结构时间节点图端口与区域划分)。以下选用[接收篇 §1.2](../components/reception-learning-note.md#12-把全部输入都看作强度和内容)的全数对输入，所有候选采用更新，正控制者激活，获选者把同一份强度和内容广播到全部输出坐标。这些条件合起来才是本篇讨论的构造。单取一种接收函数时，其他条件仍须自己指定。

固定内容宽度 $d\ge1$，载荷空间取 $P=\mathbb R^{1+d}$，载荷 $(m,z)$ 含强度 $m$ 与内容 $z\in\mathbb R^d$。记 $x_+=\max(x,0)$。接收使用 $m_+$，实际发送的强度非负。缺席记为 $\bot$。数值比较使用

$$
\pi_P(m,z)=(m_+,m_+z),\qquad \pi_P(\bot)=0.
\tag{1}
$$

存在的零强度消息仍产生输入原子；缺席不产生原子。两者的数值投影相同，原始事件记录可以不同。

### 1.2 三个节点连续接收两次

先选一套可以手算的函数。区域只有 $a,b,c$，每个节点有一个输出端口，没有内部边。$a$ 有两个输入端口，$b,c$ 各有一个。内容和持久状态都是标量，初态为零。区域历史只有一个可能值，激活容量为一。时间 $0$ 各输入端口各注入一个原子，$a$ 的两个原子来自不同端口，因而同刻到达符合端口内日程严格递增的要求。

接收时令 $r^{\mathrm{in}}$ 为各强度正部之和，$u$ 为以这些正部加权的内容均值。和为零时取 $u=0$。令 $w=\min(1,r^{\mathrm{in}})$，旧状态 $q$ 更新为 $\widetilde q=q+wu$。每个候选报告 $(\widetilde q,w)$。

| 节点 | 各原子的载荷 | 接收 $(r^{\mathrm{in}},u)$ | 报告 |
|---|---|---|---|
| $a$ | $(0.5,1)$ 和 $(0.5,1)$ | $(1,1)$ | $(1,1)$ |
| $b$ | $(1,-1)$ | $(1,-1)$ | $(-1,1)$ |
| $c$ | $(0,9)$ | $(0,0)$ | $(0,0)$ |

在 $w>0$ 者中选报告第一项最大者，同分按 $a,b,c$ 的次序，若无则不选。赢家的发送控制取自己的 $w$，其余为零。所有候选都保留 $\widetilde q$。赢家向自己的输出端口发送 $(w,\widetilde q+u)$。于是 $a$ 发出 $(1,2)$，另两端口缺席。将同一时刻各输出载荷的强度乘内容求和，读数为 $2$。

时间 $1$ 只在 $a$ 的第一个输入端口和 $b$ 的输入端口各注入一个原子，分别为 $(1,0)$、$(1,3)$。两者的新状态为 $1,2$，故 $b$ 发出 $(1,5)$。若在时间 $0$ 丢掉未获选者的更新，$b$ 会从零开始，此次发出 $(1,6)$。第一次没有发送的两个节点中，$b$ 留下了影响读数的写入，$c$ 只留下了一次接收记录。

用共同语义的记号，这里取 $\kappa_j=1,\tau_j=+$。报告读新状态，Next 保留它，Full 用它和当前内容生成载荷。按下文的记忆接口，可取 $d_s=1$、$p_v(u)=u$、$\operatorname{Mem}_v(q,\theta,u)=(q,0,0,0)$，报告只读取其中第一项及当前强度。这套硬选择在换人处可能不连续。第 6 节将给出整网连续性另需的条件。

### 1.3 共同数值函数

接收与后续模块使用下列归一化及逐分量函数。

固定 $\epsilon>0$，对 $p$ 维向量定义

$$
\mathcal N_p(x)=\frac{x}{\sqrt{\epsilon+\|x\|_2^2/p}},\qquad
\sigma(x)=\frac1{1+e^{-x}},\qquad \operatorname{SiLU}(x)=x\sigma(x).
\tag{2}
$$

向量上的标量函数逐分量作用，$\odot$ 表示逐分量乘法，$[x;y]$ 表示向量拼接。

## 2. 接收聚合

从四节点图到这里，首先改变汇合点的 Agg。直接值写成 $(1,b)$，支路写成 $(c,z)$。使用[接收篇 §2.1](../components/reception-learning-note.md#21-来源分类与聚合)的来源残差聚合，先令残差尺度 $\alpha_{\mathrm{agg}}=0$。所得本地内容是

$$
(r^{\mathrm{in}},u)=\left(1+c,\frac{b+cz}{1+c}\right).
\tag{3}
$$

取 $b=2,c=3/4,z=4$，得到 $(7/4,20/7)$。若要恢复条件增量构造的和，必须再算 $r^{\mathrm{in}}u=5$。本篇接下来分别使用总量和代表内容。若只有支路到达且 $c>0$，代表内容就是 $z$，总量仍为 $c$。没有正强度时两项均为零。

在 §1.2 的第一个节点上，两条消息都来自外部。令它们的来源类别为 $a,b'$，用[接收篇式 (4)](../components/reception-learning-note.md#22-来源函数与参数共享)中的函数逐条加工，得到

$$
r^{\mathrm{in}}=1,\qquad
u=1+\frac{\alpha_{\mathrm{agg}}}{2}
  \bigl(F_{v,a}(1)+F_{v,b'}(1)\bigr).
\tag{4}
$$

只改变来源类别就可能改变这次写入。下文各手算仍取零残差尺度。若希望两条消息在汇聚前彼此影响，可改用[接收篇 §2.3 的同刻自注意力](../components/reception-learning-note.md#23-同刻消息的局部自注意力)。两种函数都交付 $(r^{\mathrm{in}},u)$。接收时比较消息、从过去的 KV 检索、区域内比较候选，三者可见的集合各不相同。

## 3. 状态与记忆描述

### 3.1 接收更新与状态保留

每个节点选择非空状态空间 $S_v$、初态 $q_v^{\mathrm{init}}\in S_v$ 和函数 $\operatorname{Upd}_v:S_v\times\mathbb N\times X_v\to S_v$。给定旧状态 $q$ 和聚合 $h=(r^{\mathrm{in}},u)$，候选状态为

$$
\widetilde q=\operatorname{Upd}_v(q,\theta,h).
\tag{5}
$$

本次选择的激活指示记为 $a\in\{0,1\}$，发送控制记为 $c\in[0,1]$。本构造取 $\kappa_j=1$：全部候选都以 $q^{\mathrm{cmp}}=\widetilde q$ 作为本次计算状态，并保留更新：

$$
\operatorname{Next}_v(q,q^{\mathrm{cmp}},\theta,h,a,c)=q^{\mathrm{cmp}}.
\tag{6}
$$

将 Next 的返回值记为下一持久状态 $q^{\mathrm{next}}$。因此记忆写入不等待区域选择，未激活候选也保留自己的更新。Full 的返回值经消息影响以后的作用。Next 与区域历史不读取或重算本次 Full。

### 3.2 从状态取得记忆描述

节点可以结合本次接收与自身记忆参与区域分工。Agg 已将当前原子集合 $B_{v,\theta}$ 变为 $(r^{\mathrm{in}},u)$，节点状态 $q$ 保存历次接收形成的信息。本节规定当前内容特征与记忆描述的接口，使不同状态形式都能为 Describe 提供构造节点描述所需的信息。

固定正整数描述宽度 $d_s$。记忆模块提供当前内容特征函数 $p_v:\mathbb R^d\to\mathbb R^{d_s}$，从聚合内容 $u$ 提取特征。模块另提供两个向量 $M_{v,\mathrm{short}},M_{v,\mathrm{long}}\in\mathbb R^{d_s}$ 和两个非负统计量 $W_{v,\mathrm{short}},W_{v,\mathrm{long}}$，组成记忆描述函数

$$
\operatorname{Mem}_v(q,\theta,u)
 =(M_{v,\mathrm{short}},M_{v,\mathrm{long}},W_{v,\mathrm{short}},W_{v,\mathrm{long}}),
\tag{7}
$$

$p_v(u)$ 与两个记忆向量具有相同宽度，便于构造当前内容与记忆的交互。Mem 从指定状态取得信息，也可以使用当前 $u$ 查询该状态；用于读取的状态由下一节的描述模式指定。两个向量承载记忆内容，统计量可表达不同时间尺度下的接收积累；short、long 是两个通道的名称，各模块定义其数值含义。

本文规定这些函数的输入与返回形状。第 5 节列出的记忆教材给出具体函数，内部状态可以保存序列、矩阵或其他对象。后续 Describe 使用 $p_v(u)$、Mem 的返回值以及当前接收，构造区域所需的节点描述；具体字段由区域评分与发送分配的需求决定，可以承载相关性评分，也可以承载调节发送总量或阈值的证据。

### 3.3 节点描述与状态快照

Describe 将当前接收与记忆信息组合为传给区域的节点描述。为每个节点指定描述空间 $D_v$，以所选记忆描述函数和当前特征函数为部件，记这组描述函数为

$$
\operatorname{Describe}_v[\operatorname{Mem}_v,p_v]:
 S_v\times\mathbb N\times X_v\longrightarrow D_v.
$$

方括号中是组成模型时选定的函数，圆括号中是一次求值的输入。这里对状态的访问全部经过 $\operatorname{Mem}_v$。同一时刻、同一接收下，记忆描述相同就应给出相同的报告。给定 $(q,\theta,h)$，其中 $h=(r^{\mathrm{in}},u)$，Describe 使用 $p_v(u)$、$\operatorname{Mem}_v(q,\theta,u)$ 及当前接收，得到

$$
d_v=\operatorname{Describe}_v[\operatorname{Mem}_v,p_v]
 (q,\theta,h)\in D_v.
$$

这些信息只来自本节点；区域随后同时使用所有候选的 $d_v$。绑定上述函数后，简记为 $\operatorname{Describe}_v(q,\theta,h)$。

具体的 Describe 与区域选择须配套定义。节点可以先将当前内容与记忆变为局部评分，也可以同时提供区域匹配或区域控制所需的向量。[共同编码](../components/selection/region-scoring-learning-note.md#7-共同编码与候选自注意力)将这些输入编码为有界描述，区域可从每个候选的视角读取其他描述并修正评分。当前特征与记忆描述是构造 $d_v$ 的依据，$D_v$ 规定传给区域的描述结构；区域中间表示不传给 Full。

正典 Read 按描述模式 $\tau_j\in\{0,-,+\}$ 选取状态，再调用已绑定的 Describe：

$$
\begin{aligned}
\operatorname{Read}_v^+(\widetilde q,\theta,h)&=\operatorname{Describe}_v(\widetilde q,\theta,h),\\
\operatorname{Read}_v^-(q,\theta,h)&=\operatorname{Describe}_v(q,\theta,h),\\
\operatorname{Read}_v^0(\theta,h)&=\operatorname{Describe}_v(q_v^{\mathrm{init}},\theta,h).
\end{aligned}
\tag{8}
$$

选择描述模式 $\tau_j=+$ 时，Describe 可看见本次写入；选 $-$ 时，Describe 使用旧记忆并显式接收当前 $u$；选 $0$ 时只使用当前内容与固定初态。三者的 Full 均读取 $\widetilde q$。状态模块必须定义在查询时刻如何读取旧状态，特别是逻辑时间空档内的衰减与过期。

为写出完整过程，将描述模式指定的状态记为

$$
q_v^{\mathrm{read}}=
\begin{cases}
q_v^{\mathrm{init}},&\tau_j=0,\\
q_v,&\tau_j=-,\\
\widetilde q_v,&\tau_j=+.
\end{cases}
$$

因此三种 Read 均可写成 $d_v=\operatorname{Describe}_v(q_v^{\mathrm{read}},\theta,h_v)$。这里 $q_v^{\mathrm{read}}$ 仅表示本次读取的状态；本次完整内容使用 $q_v^{\mathrm{cmp}}=\widetilde q_v$，未来接收使用 $q_v^{\mathrm{next}}=\widetilde q_v$。

### 3.4 哪些历史可以复用

本构造的全部候选先准备接收更新，选后都保留。取 $q=4$，令本次接收使候选新状态为 $7$，并假设 Describe 返回所读状态且初态是零。三个模式依次能报出 $0,4,7$。只要激活，三者都把 $7$ 交给 Full。没有激活时也都留下 $7$。若另一构造只在获选时写入，这个未选候选就可保留 $4$。这一步变更与改用哪种描述读法相互独立。

给两个节点共享读写矩阵，它们仍分别保留自己的历史。把历史集中到一个入口时，要由入口将可见摘要显式发出。即使各节点取相同权重，两者一般也不相等。譬如一条值为 $3$ 的消息只到达甲，初始均为零，累加后两个节点分别为 $3,0$。把相同的公共和交给两者则都会读到 $3$。

### 3.5 换一种部署后须带走哪些定义

| 局部函数 | 从时间 $s$ 到时间 $\theta$ 没有输入 | 改到入口或条件支路时要保留的对象 |
|---|---|---|
| [KV](../components/memory/kv-memory-learning-note.md) | 按原写入时间与窗口判定哪些条目可见 | 键、值、强度、时间、位置函数和统计量 |
| [仿射与 Delta](../components/memory/affine-delta-learning-note.md) | 在下次读取时计算有效矩阵及摘要 | 更新次序、矩阵、摘要、上次写入时刻 |
| [Gated DeltaNet](../components/memory/gated-delta-learning-note.md) | 依各自的衰减率计算有效值，门更新依赖正接收 | 归一化、误差修正、各头状态与短卷积历史 |
| [SSD](../components/memory/ssd-learning-note.md) | 被动遗忘与接收驱动步长分开 | 矩阵、摘要、步长规则和卷积历史 |
| [因果短卷积](../components/memory/causal-convolution-learning-note.md) | 按原始时间槽取值，空档不能挤掉 | 与所属记忆一起保存投影历史和时间 |

空档没有新事件。表中的读取都在下一次实际需要函数值时发生。若从每次接收写入改成只有入选才写入，即使使用同一个矩阵更新式，也改变了写入流。若改为入口写入，入口须有明确定义的输出函数将可见值传给下游。可复用局部部件，原图的传播和整网极限仍按新组合重新证明。

## 4. 分配、完整计算与发送

### 4.1 区域选择

区域历史空间取 $Y_j=\{*\}$，其中 $*$ 是唯一元素；控制空间取 $\mathsf C_v=[0,1]$。给定候选描述 $d_v\in D_v$，所选分配函数确定每个候选的发送强度 $c_v$；激活集合为 $\mathcal A=\{v\in C:c_v>0\}$。区域返回

$$
\operatorname{SelStep}_{j,C}(*,\theta,(d_v)_{v\in C})
 =(\mathcal A,(c_v)_{v\in C},*).
\tag{9}
$$

空候选返回 $(\varnothing,(),*)$。固定整数容量 $1\le K_j\le|\mathcal R_j|$，要求每次返回的激活集合满足 $|\mathcal A|\le K_j$。SelStep 可以先求评分再分配强度，也可以直接从描述确定控制量；具体函数须给出所有候选集合上的返回值。

区域控制可从描述族指定本次发送强度之和，或计算共同阈值，再由评分完成分配。这些中间量属于同一次 SelStep；描述需要提供足够的内容与记忆证据，节点上限、总量范围和激活容量各按所选函数绑定。完整定义见区域教材的[指定总量](../components/selection/region-allocation-learning-note.md#2-指定总量的一次分配)与[区域阈值](../components/selection/region-allocation-learning-note.md#412-区域阈值分配)。

### 4.2 完整内容与广播

完整内容由函数 $G_v:S_v\times\mathbb N\times\mathbb R^d\to\mathbb R^d$ 给出。该函数使用本节点状态和当前聚合内容，返回消息中的 $d$ 维内容。它可以先读取记忆，再作内容变换；它与 Mem 允许共享参数。定义

$$
\begin{aligned}
\operatorname{EmitValue}_v(q^{\mathrm{cmp}},\theta,(r^{\mathrm{in}},u),c)
 &=\begin{cases}(c,G_v(q^{\mathrm{cmp}},\theta,u)),&c>0,\\(0,0),&c=0,\end{cases}\\
\Delta_v(p)&=\big((p)_{a\in\operatorname{Out}(v)},(p)_{o\in\operatorname{OutPort}(v)}\big),\\
\operatorname{Full}_v&=\Delta_v\circ\operatorname{EmitValue}_v.
\end{aligned}
\tag{10}
$$

只有激活节点调用 Full。它返回逐出边与逐输出端口两个值族，每个坐标均为同一载荷。数值贡献为 $(c,cG_v)$，完整内容及其残差都受同一个发送强度控制。广播在每条边复制载荷。

若节点 $v$ 的出度为 $d_v^+$，区域本次发送强度之和为 $S=\sum_vc_v$，内部边上的总强度为 $\sum_vd_v^+c_v$。节点激活数、区域强度和广播工作是三个量。

### 4.3 一次区域作用的完整过程

固定区域 $j$、时间 $\theta$，给定全部输入纤维和各节点旧状态。由第 1 节得到候选集合 $C$。对每个 $v\in C$，先计算

$$
\begin{aligned}
h_v&=\operatorname{Agg}_v(\theta,B_{v,\theta}),\\
\widetilde q_v&=\operatorname{Upd}_v(q_v,\theta,h_v),\\
d_v&=\operatorname{Describe}_v(q_v^{\mathrm{read}},\theta,h_v).
\end{aligned}
$$

$q_v^{\mathrm{read}}$ 按 §3.3 从初态、旧状态或本次新状态中取得。区域收齐这些描述后计算

$$
(\mathcal A,(c_v)_{v\in C},*)
=\operatorname{SelStep}_{j,C}(*,\theta,(d_v)_{v\in C}).
$$

随后全部候选采用并保存更新：

$$
q_v^{\mathrm{cmp}}=\widetilde q_v,\qquad
q_v^{\mathrm{next}}
=\operatorname{Next}_v(q_v,\widetilde q_v,\theta,h_v,
 \mathbf1[v\in\mathcal A],c_v)=\widetilde q_v.
$$

仅对 $v\in\mathcal A$ 求式 (10) 的 Full。每条出边收到 $(c_v,G_v(\widetilde q_v,\theta,u_v))$，并在 $\theta+\delta(a)$ 成为下游输入原子。输出端口在当前时间记录同一载荷。无输入节点保持原状态；候选中未激活的节点保留更新，供未来的 Read 和 Full 使用。

### 4.4 图的输出读出

节点发送产生逐端口记录；图的输出由这些记录上的观察函数取得。

固定有限输出坐标集合 $\Lambda\subseteq\mathbb N\times\mathsf O$，令 $i$ 只遍历 $\Lambda$ 内在完整记录 $Z$ 中实际有值的坐标，记其载荷为 $(m_i,z_i)$。缺席坐标对分子和分母的和都贡献零，与式 (1) 一致。定义

$$
\operatorname{ReadOut}_\Lambda(Z)=
 \frac{\sum_i(m_i)_+z_i}{\max(1,\sum_i(m_i)_+)}.
\tag{11}
$$

空集读出零，单个单位载荷原样读出。读出在图外汇集，不增加图内作用。正强度输出的存在与读出向量非零分别判断，内容可以相消。

### 4.5 一组贯穿例子

沿用 §1.2 时间 $0$ 的三行输入。接收篇式 (3) 取 $\alpha_{\mathrm{agg}}=0$，仍得到 $(1,1),(1,-1),(0,0)$。三个节点均经过 Upd、Read 和 Next。现在允许两个节点同时发送，比较强度怎样影响同一次接收。

先固定共同的记忆与内容计算，给定本次新状态上的 $G_a=2,G_b=-2$。下面比较两种发送绑定；它们都令 $c_a,c_b>0$、$c_c=0$，故只调用 $a,b$ 的 Full。若两条消息同时到达使用 $\alpha_{\mathrm{agg}}=0$ 的同一下游，则

$$
r^{\mathrm{in}}=c_a+c_b,\qquad
u=\frac{2c_a-2c_b}{c_a+c_b}.
$$

| 发送绑定 | 控制 $(c_a,c_b,c_c)$ | $a,b$ 发出的载荷 | 下游 $(r^{\mathrm{in}},u)$ |
|---|---|---|---|
| [指定总量，$B=1.4$](../components/selection/region-allocation-learning-note.md#25-三个候选的一次计算) | $(0.95,0.45,0)$ | $(0.95,2),(0.45,-2)$ | $(1.4,5/7)$ |
| [节点增益与固定阈值，$k=1$](../components/selection/region-allocation-learning-note.md#52-更换阈值与节点增益) | $(0.75,0.25,0)$ | $(0.75,2),(0.25,-2)$ | $(1,1)$ |

若直接读出这两个端口，式 (11) 分别给出 $5/7$ 与 $1$。区域教材推导两行的控制；[KV §5.1](../components/memory/kv-memory-learning-note.md#51-从接收到输出)用同一组接收、记忆和内容参数完成两种绑定。选择其中一行后，沿相应控制继续计算。

## 5. 如何组成一个模型

一份组合依次指定下列对象：

| 对象 | 必须给定的内容 |
|---|---|
| 图与时间 | 节点、区域、边身份及时延、端口、输入日程、输出坐标 |
| 接收 | 内容宽度、来源分类、Agg 候选及其参数；局部自注意力另给内部宽度与头数 |
| 记忆 | 状态、初态、Upd、Mem、当前特征 $p_v$ |
| 完整内容 | 历史读取及随后变换组成的 $G_v$，与记忆模块的参数共享关系 |
| 描述与评分 | 描述模式、Describe 与 SelStep 使用的共同 $D_v$，局部和区域评分 |
| 发送 | 所选分配函数及其参数、正典容量 $K_j$ |
| 延续 | 本文 Next 与广播 Full，状态的时钟、窗口及边界恢复 |

相连节点共用载荷宽度；同一区域的描述须能进入同一个 SelStep。不同状态宽度可先映到共同描述宽度 $d_s$。各记忆教材定义的 KV 与循环模块可在不同区域组合；同一区域异构时还须统一描述和匹配宽度。所有函数对其声明空间都是确定的全函数。

本文规定共同的函数签名与计算顺序。各教材实现这些函数，并按下表使用已给定的接口：

| 教材 | 填入的函数或对象 | 接入共同过程的位置 |
|---|---|---|
| [区域评分与发送分配](../components/selection/region-allocation-learning-note.md) | $D_v$、Describe、SelStep 及其参数 | 使用当前接收、$p_v(u)$ 与 Mem 构造 $d_v$，再从区域描述族得到 $(\mathcal A,(c_v),*)$ |
| [带权 KV](../components/memory/kv-memory-learning-note.md) | $S_v,q_v^{\mathrm{init}}$、Upd、Mem、$p_v,G_v$ | 以带权序列保存接收，实现当前内容特征、记忆描述与完整内容 |
| [基础循环记忆](../components/memory/affine-delta-learning-note.md)、[Gated DeltaNet](../components/memory/gated-delta-learning-note.md)、[SSD](../components/memory/ssd-learning-note.md) | 同上 | 以矩阵及辅助状态保存接收，实现同型的当前内容特征、记忆描述与完整内容 |
| [固定逻辑时间短卷积](../components/memory/causal-convolution-learning-note.md) | Conv、ConvWrite | 作为 Gated DeltaNet 与 SSD 更新、读取中的部件 |

记忆教材给出 Mem 与当前特征 $p_v$，区域教材给出 Describe 如何组合它们；选定后得到 §3.3 的 $\operatorname{Describe}_v[\operatorname{Mem}_v,p_v]$。更换区域评分或发送函数时，Upd 与 $G_v$ 仍按各自定义计算。式 (7) 的两个描述通道是这里复用评分族的接口；采用其他描述形式时须同时指定相容的 Describe 与 SelStep。

三个图层级使用同一组 Agg、Upd、Read、SelStep、Next、Full。正时延图允许反馈。再要求图无环、各输入端口的位置域有限非空、输出端口集合非空，便得到 TimedDAG。进一步满足严格区域分层、秩差时延和端口日程对齐时得到 SettleGraph。[全连接分层](../topologies/fully-connected-layered.md)与 [HB-Lattice](../topologies/hb-lattice.md)分别给出独立的图与时间定义；[完整实例](../README.md#具体拓扑与完整实例)将它们与本构造的局部函数绑定。

## 6. 数值性质的组合

先确定比较什么。若关心消息的原始身份，一条零强度消息已经与缺席不同。若只观察指定的数值投影，仍须检查它会不会触发一次额外写入。比如让唯一一条零强度消息触发一次减半，旧状态非零时下一状态立刻发生变化。下面各项只在已经选定的接收、写入、控制和广播规则及所列条件下使用。

### 6.1 比较对象与局部条件

第 5 节的类型和容量条件使组合成为正典中的合法模型。下面另外给出数值性质的充分条件；每个命题单独使用其前提。

固定有限正时延图、有限切面 $B$、外部输入槽及其原始时间、参数和初态。外部槽按端口与输入序号对齐，内部消息按边与发送时间对齐。缺席槽的 $\pi_P$ 取零；因此消息比较的是式 (1) 的 $(m_+,m_+z)$。

为每个状态模块指定有效状态投影

$$
e_{v,\theta}=\pi_{v,\theta}(q_v).
$$

它在固定比较时刻取值于固定有限维向量空间。例如，带权序列可以按原始写入时间对齐，比较窗口内的加权条目；循环状态可以比较同一时刻的有效矩阵和摘要。精确继续仍保存原始状态。对空档也按同一绝对时刻比较。没有接收时原始状态不变，投影仍可随时间变化，例如一个条目移出窗口。

记忆与内容模块满足以下四项条件：

1. **有界性。** 在固定有限时间内，有界的接收内容和强度产生有界的有效状态、Mem、当前特征与 $G_v$。比较温度族时使用统一的界。
2. **零接收中性。** 插入一次零接收，保持当前及任意相同后续接收下的有效状态和读取结果。没有接收时保存状态保持。
3. **更新连续性。** 旧有效状态收敛，且 $r^{\mathrm{in},(n)}\to r^{\mathrm{in}}$、$u^{(n)}$ 有界。若 $r^{\mathrm{in}}>0$，另要求 $u^{(n)}\to u$。则更新后的有效状态收敛。若极限强度为零，极限取同一时刻未接收时的有效状态。沿无接收的空档推进到任一固定比较时刻也须保持收敛。
4. **读取连续性。** 有效状态与当前内容收敛时，Mem、当前特征与 $G_v$ 收敛。三种 Read 分别使用 §3.3 指定的状态。

接收趋零时，聚合内容 $u$ 可以保持非零，甚至不收敛。因此第三项要求本次状态改变量随接收消失；第四项只在当前内容收敛处使用。各记忆教材定义自己的 $\pi_{v,\theta}$，并在附录中验证这四项条件。

### 6.2 零消息与正温度输入

在描述模式指定的状态上求 Read，再按 §4.3 调用 SelStep，得到由这些状态及聚合输入决定的控制族 $(c_v)_{v\in C}$。为比较不同候选集合，把缺席节点的控制补为零。对这一复合函数分别提出两个条件：

- **零接收条件：** $r_v^{\mathrm{in}}=0$ 时 $c_v=0$；增加或删除这样的候选，不改变其余节点的控制。
- **正温度连续条件：** 有效状态收敛，接收强度收敛，聚合内容有界且在正极限接收处收敛；所用温度各自趋向正值时，补齐后的控制族收敛到极限输入的控制族，且 $r_v^{\mathrm{in},(n)}\to0\Rightarrow c_v^{(n)}\to0$。

**命题 1：零消息删除。** 若记忆满足零接收中性，区域控制满足零接收条件，则增加或删除零强度消息保持消息数值投影、有效状态和 ReadOut。显式计算零控制的 Full 及其零广播，也保持这些数值。

**命题 2：正温度输入连续性。** 若记忆与内容满足 §6.1 的四项条件，区域控制满足上述两个条件，则外部输入的 $\pi_P$ 收敛、内容一致有界、所用温度各自趋向正值时，切面以前的消息投影、有效状态及 ReadOut 收敛到极限输入的运行。

两个命题都比较数值；零原子的存在可以改变原始事件记录。命题 2 的发送步骤使用

$$
c_v^{(n)}\to0,\quad \sup_n\|G_v^{(n)}\|<\infty
\quad\Longrightarrow\quad
\|(c_v^{(n)},c_v^{(n)}G_v^{(n)})\|
\le c_v^{(n)}(1+\|G_v^{(n)}\|)\to0.
$$

当控制的极限为正时，正温度连续条件保证接收极限为正，读取连续性给出内容收敛。两种情形合起来覆盖全部发送坐标。

### 6.3 局部分配极限与整网极限

固定同一外部输入、初态、记忆与内容函数。比较一列区域控制函数与一组极限控制函数；每组函数分别满足第 5 节的类型和容量条件。温度等分配参数允许随序列变化。

**命题 3：局部控制收敛推出整网收敛。** 假设 §6.1 的四项条件成立，各组控制满足零接收条件。在切面以前的每个区域时间槽，若局部输入按 §6.2 的方式趋向极限运行的输入时，控制族也趋向极限函数的控制族，则整网消息投影、有效状态与 ReadOut 收敛到极限运行。

这一前提包含极限运行中没有候选的时间槽：趋于消失的接收必须产生趋零的控制。它还允许零极限接收处的内容只保持有界。固定一个局部输入时的温度极限，需要满足这些随上游变化的输入条件，才能用于整网归纳。

**推论：充分小正温度的精确运行。** 进一步，设一族控制由各区域正温度参数化。在极限运行的每次实际区域选择中，固定该次原始输入后，存在正温度界，使界内的控制精确等于极限控制。则存在共同正界，使全部区域温度位于该界内时，整网在切面以前的实际作用、原始状态、消息、端口记录和继续状态都精确相同。

推论比较同一固定输入、参数与有限时间范围。区域分配教材的[指定总量极限](../components/selection/allocation-analysis-learning-note.md#22-指定总量的零温分配)、[区域阈值配对](../components/selection/allocation-analysis-learning-note.md#24-区域阈值与单位强度硬选择)和[节点增益与固定阈值的硬化](../components/selection/allocation-analysis-learning-note.md#25-节点增益与固定阈值的硬化)分别验证所选函数如何满足本节条件。各自的评分间隔、线性最优性与正则条件由该教材给定；训练过程中参数的变化另行分析。

### 6.4 从局部条件到组合结论

| 要判断的性质 | 记忆与内容需要验证 | 描述与区域选择需要验证 | 结论所在 |
|---|---|---|---|
| 合法的确定计算 | 函数类型与全函数性 | 描述类型、控制范围、激活容量 | 第 5 节与正典递归 |
| 零消息可删除 | 零接收中性 | 零接收条件 | 命题 1 |
| 正温度输入连续 | §6.1 四项条件 | 零接收与正温度连续条件 | 命题 2 |
| 分配极限传递到整网 | 同上，界在比较族上一致 | 在极限运行输入处满足命题 3 的局部条件 | 命题 3 |
| 小正温度即精确相同 | 原始函数固定 | 固定极限运行输入时，控制在小正温度精确相同 | §6.3 推论 |
| 精确分段继续或联合求值 | 保存完整状态、返回完整作用值 | 保留区域选择所需的全部输入和结果 | 第 7 节 |

具体发送规则的适用情况由[分析篇 §3](../components/selection/allocation-analysis-learning-note.md#3-发送规则如何满足架构条件)逐项验证。不同区域可选择不同记忆与发送函数，每个组合结论按本表分别核对。

### 6.5 强度约束、数值极限与实际参与

若 $n$ 个候选的强度都是 $1/n$，总量为 $1$，却有 $n$ 次完整计算。硬选一个候选也能给出相同总量。只限制总和并不限制正坐标的个数。要用区域容量保证至多 $k$ 次 Full，就要证明对每个合法输入，正坐标集合都满足这个界。

若发送满足 $0\le c_v\le\gamma_{\max}w_v$ 且完整内容范数至多 $M$，则 $\|c_vG_v\|\le\gamma_{\max}Mw_v$。固定其他条件，$w_v\to0$ 时两项投影都趋零。反之，只有一个极弱的正候选也把总量归一为一时，令内容恒为一，投影便恒为 $(1,1)$。删除它所得的零投影不同。两种规则的连续性条件不能互借。

即使每个候选分别有界，$n$ 个强度 $1/n$ 的同向单位内容仍可合出单位总贡献。有限图上的连续性不能直接推出随宽度一致的误差界。弱输入的数值影响、零输入的可删除性与计算是否少做，都须分开说明。

## 7. 切面与联合求值

### 7.1 保存什么即可继续

切面 $b$ 表示所有逻辑时间小于 $b$ 的作用已经完成。其继续状态沿用正典：

$$
Q_b=(b,(q_v^b)_v,(y_j^b)_j,W_b),
\tag{12}
$$

其中 $q_v^b$ 是该切面的持久节点状态，$y_j^b=*$，$W_b$ 保存此前发出、在 $b$ 或以后到达的消息。后续仍使用原始逻辑时间、位置函数及同一组参数。

沿用[共同语义第 8 节](../tide-learning-note.md#8-怎样在两个时间之间继续计算)的区间函数 $\Phi_{a,b}$：给定一个可达切面 $Q_a$ 和区间外部输入 $E_{[a,b)}$，它按 §4.3 运行，返回该区间的完整记录 $\mathcal U_{[a,b)}$ 与右切面 $Q_b$。因此

$$
\begin{aligned}
\Phi_{a,b}(Q_a,E_{[a,b)})&=(\mathcal U_{[a,b)},Q_b),\\
\Phi_{b,c}(Q_b,E_{[b,c)})&=(\mathcal U_{[b,c)},Q_c)
\end{aligned}
$$

蕴含

$$
\Phi_{a,c}(Q_a,E_{[a,c)})
=(\mathcal U_{[a,b)}\odot_b\mathcal U_{[b,c)},Q_c).
$$

$\odot_b$ 沿用正典的记录粘合：区间内部的事件与新消息并合，共同边界状态只保留一份，左段的在途消息不重复登记为右段新消息。这就是精确分段继续。其依据是完整切面状态与确定递归，无需第 6 节的连续性假设。

保存原始状态可以直接使用这个等式。若只保存有效状态投影 $\pi_{v,b}(q_v^b)$，须另外证明它足以恢复所要求的后续记录；第 6 节的数值比较本身不提供这一恢复结论。

### 7.2 一次求出多步时必须返回什么

固定区域 $j$ 和区间 $I=[b,c)$，给定左节点状态 $(q_v^b)_{v\in\mathcal R_j}$、区域历史 $*$，以及

$$
(B_{v,\theta})_{v\in\mathcal R_j,\ \theta\in I}.
$$

这里每个纤维都是完整的，包含确定为空的纤维。按时间逐次执行 §4.3 的接收、描述、选择与状态保留，得到区域参考函数 $\operatorname{RefRegionState}_{j,I}$。其返回值包括这些作用的时间标签、全部中间值、控制与激活集合、状态轨迹及右边界状态；正典分别将准备、选择、状态采用标为 P、S、U。

称一个联合函数为 $\operatorname{BatchRegionState}_{j,I}$，要求它在上述全部合法输入上满足

$$
\operatorname{BatchRegionState}_{j,I}
=\operatorname{RefRegionState}_{j,I}.
$$

再固定节点 $v$ 的实际激活时刻集 $\Theta$，给定各时刻的 $(q_{v,\theta}^{\mathrm{cmp}},\theta,h_{v,\theta},c_{v,\theta})$。令 $K^F_{v,\Theta}$ 为这些 Full 作用坐标，$\operatorname{RefBlock}_{K^F_{v,\Theta}}$ 为逐次求 Full 并展开消息、端口记录的函数。完整输出联合函数要求

$$
\operatorname{BatchFull}_{v,\Theta}
=\operatorname{RefBlock}_{K^F_{v,\Theta}}.
$$

两个等式均要求保留全部正式作用值与原始时间。它们分别对应[分块教材](../theory/evaluation/timed-dag-chunk-prefill-learning-note.md)的区域状态契约和完整输出契约。

KV 的条目前缀、循环记忆的仿射复合分别构造这些联合函数。完整内部纤维可能仍需由上游 Full 产生；何时能取得这些输入，由图和因果依赖决定。函数等式保证结果相同，计算量与并行性还需分析具体构造。

## 附录 A：组合定理的证明

### A.1 有限槽与聚合

固定切面以前，每条边的每个发送时间至多有一个消息槽，外部输入槽也有限。把缺席按零投影补齐，得到共同有限比较空间。正时延使时间 $\theta$ 的内部输入只来自更早发送。

[接收篇 §3](../components/reception-learning-note.md#3-归一化的边界与极限)证明了这里采用的两个 Agg 都有零强度中性、有界性和正总强度处的投影连续性。总强度趋零时只需内容有界。有限槽、发送强度至多为 $1$ 及局部有界性，沿时间给出统一的有限时间界。

### A.2 零消息与正温度

**证明命题 1。** 由 A.1，零消息不改变所选 Agg 的返回值。仅由零输入产生的候选因零接收中性保持有效状态，区域的零接收条件使它的控制为零且不改变其他控制。零控制载荷的数值投影为零。沿时间归纳，增删这些原子及其后继零广播保持全部所述数值；原始事件支持可以不同。$\square$

**证明命题 2。** 假设更早消息投影与状态已收敛。A.1 和更新连续性给出本次有效状态收敛；正极限接收处的当前内容也收敛。区域控制条件给出 $c_v\to c_v^*$。若 $c_v^*>0$，接收极限为正，读取连续性给出 $G_v\to G_v^*$；若 $c_v^*=0$，有界性给出 $(c_v,c_vG_v)\to0$。故本次消息投影收敛。Next 保留更新，启动下一时间的归纳；ReadOut 的有限和与正分母保持收敛。$\square$

### A.3 局部极限的传递

**证明命题 3。** 使用 A.2 的同一归纳，以本命题的局部控制收敛假设替换正温度连续条件。空槽和仅有趋零接收的槽由补零控制与零接收条件处理；其余槽由更新、读取和控制收敛处理。固定有限时间内只有有限步，故得到全部消息、有效状态与读出的收敛。$\square$

### A.4 小正温度的精确性

**证明推论。** 极限运行在切面以前的实际区域选择事件集合 $E$ 有限。对每个事件取使控制精确相同的正温度界 $\delta_e$，令 $\tau_*=\min_{e\in E}\delta_e$；$E$ 为空时取任意正界。

沿时间归纳。初态和外部输入相同；若此前原始状态和实际消息相同，则当前纤维、候选、Upd 和 Read 相同。温度界使控制和激活集合相同，Next 与 Full 遂给出相同状态和记录。空槽两边均不产生候选。于是全部正式作用、消息、端口记录以及切面状态相同。$\square$

## 附录 S：名称、配置与计算工作

### S.1 配置对应

配置名标记组成模型时的函数选择。下表说明职责与定义归属；模块的候选取值、默认值和参数生效范围由对应附录给出。

| 配置名 | 数学选择与定义归属 |
|---|---|
| agg_mode | source_residual 取接收篇 §2.1，incoming_self_attention 取接收篇 §2.3。旧绑定未另指定时沿用 source_residual |
| `agg_attention_width`、`agg_attention_heads`、`agg_attention_scale` | 仅用于 `incoming_self_attention`，分别为 $d_A,H_A,\lambda_{\mathrm{SA}}$；$H_A$ 整除 $d_A$，每头宽度为 $d_A/H_A$；一个自注意力块 |
| memory_family | 选择第 5 节所列记忆模块的状态、Upd、Mem、当前特征与内容函数绑定；模块附录给出具体参数 |
| memory_read | 选择该记忆模块的 Mem 读取函数；两个通道的含义由模块定义 |
| read_mode | 本文 §3.3 的正典描述模式 $\tau_j\in\{0,-,+\}$ |
| local_score、region_score、region_key | 选择局部评分、区域评分与 att 所需的记忆 key，见[分析篇附录 S.1](../components/selection/allocation-analysis-learning-note.md#s1-配置名称) |
| descriptor_width、region_attention_heads、region_attention_head_dim、region_ffn_width | encoded 描述及 self_attention 区域块的尺寸，见[分析篇 S.5](../components/selection/allocation-analysis-learning-note.md#s5-编码与区域自注意力)；不改变 Agg 或记忆尺寸 |
| selection_mode | 选择完整发送函数及其描述绑定，见同一配置表 |
| region_control_mode、region_evidence、region_control_width | 选择区域控制、其证据构造及宽度，见同一配置表 |
| send_gain、query_weight、eta、total_fraction 等 | 所选区域函数的组成部件或参数；生效范围见同一配置表 |

其余参数包括宽度、矩阵、偏置、共享关系、窗口、时钟与位置。参数空间和状态空间随这些绑定确定。KV §5.1 的共同绑定为 memory_read=sum、local_score=cat、region_score=ind 和 Read$^+$；发送按例子中的分支选择。函数名称对应数学定义；下游可按配置构造模型，其已支持形状和求值内核由实现声明。

配置改变可以改变参数形状、前向函数和历史状态。形状相同也不自动使旧状态等于新模型从头计算的状态；继续、重算或显式转换各自给出比较关系。

### S.2 工作量

设 $\mathcal E_C,\mathcal E_A,\mathcal E_S$ 分别为候选、激活和区域选择的时间坐标，$\mathcal M$ 为内部消息。按不重复归属的工作代价，有

$$
\mathcal W=\sum_{(v,\theta)\in\mathcal E_C}
 (C^{\mathrm{Agg}}+C^{\mathrm{Upd}}+C^{\mathrm{Read}})_{v,\theta}
 +\sum_{(j,\theta)\in\mathcal E_S}C^{\mathrm{Sel}}_{j,\theta}
 +\sum_{(v,\theta)\in\mathcal E_A}C^{\mathrm{Full}}_{v,\theta}
 +\sum_{m\in\mathcal M}C_m^{\mathrm{msg}}.
$$

共享计算计一次，缓存与读出工作计入对应项。零发送先省去本次 Full 和广播；下游若没有其他输入，还会省去整次准备。局部支持数与端到端工作之间还隔着拓扑、邻域重叠和状态成本。并行跨度另由依赖偏序决定。

区域控制的节点证据构造归入 Read，包括所选拼接投影或分组编码；区域汇集、控制头和分配求解归入 SelStep。固定控制无需计算证据；其余准备、状态更新与 Full 按实际绑定计量。

局部自注意力在每个候选节点的 Agg 中执行。若本次正强度原子数为 $n_+$，四个投影与成对读取的主要工作为 $O(n_+dd_A+n_+^2d_A)$；接收篇式 (4) 的逐条来源变换另计 $O(\sum_{i\in I_+}dp_{a_i})$。显式保存全部读取矩阵需要 $O(H_A n_+^2)$ 个数；分块求值可减少中间存储，仍须恢复同一函数。没有正接收时直接返回零，单消息时只有单条变换。

$n_+$ 是本次实际到达数，不是静态入度或区域节点数。接收自注意力的参数与工作属于准备阶段，不能按 Full 的预算比例直接折减。不同节点、时间纤维可批量求值；无效填充位置按零强度屏蔽，原子顺序不产生位置编码。给定完整驱动后的联合求值及严格区域分层前提继续按第 7 节核对，物理时延与吞吐另行计量。

区域 `self_attention` 在本次候选描述之间计算。若正接收候选数为 $m$、描述宽度为 $d_z$、逐候选隐藏宽度为 $d_{\mathrm{rf}}$，区域块主要工作为 $O(md_z^2+md_zd_{\mathrm{rf}}+m^2d_z)$，计入 $\mathcal E_S$ 的选择工作。节点编码计入各节点准备；这两项均发生在 Full 选择之前。接收 attention 改变节点内容，区域 attention 改变评分，两者的参与集合、参数和工作分别统计。
