---
type: mathematical-learning-note
status: active
cssclasses:
  - textbook-math
tags:
  - tide
  - mathematics
  - components
  - semantic-anchor
  - learning-note
---

# 从候选评分到区域分配

给定候选分数、各自允许的上限和总量，就能单独取用 §2.4 的二次分配。若控制量只用来缩放一次增量，见[构造篇 §3.3](../../constructions/building-a-network-learning-note.md#33-想分配一单位强度)。下文还要从实际接收和记忆中算出这些限制，并将分配结果作为继续发送的强度。

每个候选节点掌握自己的当前接收与记忆。节点先向区域提供描述；区域收齐描述后，为每个候选确定发送强度。本章构造[带权构造](../../constructions/weighted-propagation-learning-note.md)中的 Describe 与 SelStep，使这两步组成一次区域计算。

先把候选分数作为给定的数，完成一次发送分配。改变评分的来源和发送规则，同样的接收能得到哪些不同结果？[评分篇](region-scoring-learning-note.md)给出取得分数的具体函数，[分析篇](allocation-analysis-learning-note.md)研究求解、导数与极限。

## 1. 输入与返回

固定区域 $j$ 在逻辑时间 $\theta$ 的一次计算，候选集合为 $C\subseteq\mathcal R_j$。节点 $v$ 的聚合输入为 $h_v=(r_v^{\mathrm{in}},u_v)$，两项分别是接收强度和 $d$ 维内容。消息、候选与基本函数沿用[带权构造](../../constructions/weighted-propagation-learning-note.md)，其中 $\mathcal N$ 为归一化函数，$\sigma$ 为 sigmoid。

节点还可以使用自己的记忆。[架构 §3.2](../../constructions/weighted-propagation-learning-note.md#32-从状态取得记忆描述)规定当前特征 $p_v(u_v)\in\mathbb R^{d_s}$ 和记忆描述函数；$d_s$ 为正整数。描述模式确定本次读取的状态 $q_v^{\mathrm{read}}$，从该状态取得

$$
\operatorname{Mem}_v(q_v^{\mathrm{read}},\theta,u_v)
=(M_{v,\mathrm{short}},M_{v,\mathrm{long}},W_{v,\mathrm{short}},W_{v,\mathrm{long}}).
$$

两个 $M_{v,a}\in\mathbb R^{d_s}$ 提供记忆内容，两个 $W_{v,a}\ge0$ 提供接收积累的统计量，$a\in\{\mathrm{short},\mathrm{long}\}$。$p_v$ 与 Mem 的具体函数由所选记忆模块给定。

Describe 将本节点的信息变为传给区域的描述 $d_v$：

$$
d_v=\operatorname{Describe}_v[\operatorname{Mem}_v,p_v]
 (q_v^{\mathrm{read}},\theta,h_v)\in D_v.
$$

方括号中的函数在组成模型时选定；一次调用使用它们在当前输入上的值。$D_v$ 是传递描述的空间，其字段随具体构造确定。

区域所求的是每个候选的发送强度 $c_v\in[0,1]$。正发送强度表示激活，激活集合为 $\mathcal A=\{v\in C:c_v>0\}$。本章区域历史只有一个值 $*$，完整返回为

$$
\operatorname{SelStep}_{j,C}(*,\theta,(d_v)_{v\in C})
=(\mathcal A,(c_v)_{v\in C},*).
$$

空候选返回 $(\varnothing,(),*)$。按照带权构造，激活节点用 $c_v$ 发送完整内容，全部候选都保留本次接收更新。

## 2. 指定总量的一次分配

先构造一种分配：区域决定本次发送强度之和，再依据评分将它分给节点。节点的接收决定允许的发送上限，当前内容与记忆参与评分和总量的计算。

### 2.1 接收与发送上限

记截断接收量为

$$
w_v=\min(1,(r_v^{\mathrm{in}})_+).
$$

取有限最大倍率 $\gamma_{\max}\ge1$，定义本节点允许的发送上限

$$
\mu_v^{\max}=\min(1,\gamma_{\max}w_v).
$$

因此 $w_v\le\mu_v^{\max}\le\gamma_{\max}w_v$。正接收允许有界放大；接收趋零时，上限也趋零。记忆写入仍由所选 Upd 决定，例如 KV 的写入量取 $w_v$。

取整数 $1\le k\le|\mathcal R_j|$ 作为区域发送总和的上限。以下求和均遍历 $v\in C$，定义

$$
\begin{aligned}
W^{\mathrm{recv}}&=\sum_vw_v,& M^{\max}&=\sum_v\mu_v^{\max},\\
b^{\mathrm{recv}}&=\min(1,W^{\mathrm{recv}}),& U&=\min(k,M^{\max}).
\end{aligned}
$$

本次总量允许在 $[b^{\mathrm{recv}},U]$ 中取值。下限随接收变化；上限同时受 $k$ 和各节点上限之和限制。由 $w_v\le\mu_v^{\max}$ 得 $0\le b^{\mathrm{recv}}\le U$。

### 2.2 由节点特征确定发送总量

用当前内容与记忆决定发送总量在上述区间中的位置。取正整数 $d_{\mathrm{reg}}$，为每个节点选定连续函数 $\Phi_v$，计算

$$
z_v^{\mathrm{reg}}=
 \Phi_v\bigl(h_v,p_v(u_v),\operatorname{Mem}_v(q_v^{\mathrm{read}},\theta,u_v)\bigr)
 \in\mathbb R^{d_{\mathrm{reg}}}.
$$

要求输出满足 $\|z_v^{\mathrm{reg}}\|\le\sqrt{d_{\mathrm{reg}}}$。区域按接收量汇集这些向量，并附上两项总量统计：

$$
\begin{aligned}
\bar z_j^{\mathrm{reg}}&=
 \frac{\sum_vw_vz_v^{\mathrm{reg}}}{\max(1,W^{\mathrm{recv}})},\\
f_j^{\mathrm{reg}}&=
 [\bar z_j^{\mathrm{reg}};\log(1+W^{\mathrm{recv}});\log(1+M^{\max})].
\end{aligned}
$$

再选定连续函数 $H_j:\mathbb R^{d_{\mathrm{reg}}+2}\to\mathbb R$，计算区间内的比例及发送总量：

$$
\xi_j=\sigma(H_j(f_j^{\mathrm{reg}})),\qquad
B=b^{\mathrm{recv}}+\xi_j(U-b^{\mathrm{recv}}).
$$

向量 $z_v^{\mathrm{reg}}$ 称为**区域证据**，函数 $H_j$ 称为**区域头**。上述构造称为**上下文控制**；评分篇 §4—5 给出 $\Phi_v$ 与 $H_j$ 的具体函数。接收加权与证据的有界性使零接收节点对汇集无贡献，趋弱节点的贡献趋零。

也可直接给定比例 $\xi_j\in[0,1]$，仍用同一公式计算 $B$，称为**固定控制**。此时取 $z_v^{\mathrm{reg}}=0$，无需计算 $\Phi_v$ 与 $H_j$。两种控制均满足 $B\in[b^{\mathrm{recv}},U]$；有正接收时 $B>0$，全零接收时 $B=0$。

### 2.3 节点评分与节点描述

总量还需分配到各节点。为每个节点选定局部评分函数 $\operatorname{Score}_v$，计算

$$
s_v^{\mathrm{loc}}=
 \operatorname{Score}_v\bigl(h_v,p_v(u_v),\operatorname{Mem}_v(q_v^{\mathrm{read}},\theta,u_v)\bigr)
 \in\mathbb R.
$$

这里采用独立评分（ind），区域直接令

$$
s_v=s_v^{\mathrm{loc}}.
$$

评分函数的具体构造见评分篇 §1—3。接收量、上限、评分和证据组成传给区域的四元组：

$$
d_v=(w_v,\mu_v^{\max},s_v^{\mathrm{loc}},z_v^{\mathrm{reg}}).
$$

相应描述空间为

$$
\begin{aligned}
D_v^{\mathrm{reg,ind}}=\{(w,\mu,s,z):{}&0\le w\le1,\quad
 \mu=\min(1,\gamma_{\max}w),\\
 &s\in\mathbb R,\quad z\in\mathbb R^{d_{\mathrm{reg}}}\}.
\end{aligned}
$$

选定评分与证据函数后，Describe 计算并返回上述四元组。SelStep 收齐描述，从中取出 $w,\mu,z$ 按 §2.1—2.2 计算 $B$，再用评分 $s$ 完成分配。

### 2.4 按评分分配并返回

总量确定后，评分决定如何在节点之间分配。取正温度 $\tau=\tau_{\mathrm{sel}}>0$，先使用二次正则（quad）：

$$
\begin{aligned}
c^\tau=\arg\max_c\quad
 &\sum_{v\in C}s_vc_v-\frac\tau2\sum_{v\in C}c_v^2,\\
\text{满足}\quad
 &0\le c_v\le\mu_v^{\max}\quad(v\in C),\qquad
 \sum_{v\in C}c_v=B.
\end{aligned}
$$

可行集非空、紧且凸，目标严格凹，故有唯一分配。总量固定时，线性项偏向较高评分；二次项抑制集中。在同一组上限与总量下，温度调节两项的相对作用。$\tau_{\mathrm{sel}}$ 与指定读取状态的正典描述模式 $\tau_j$ 分别命名。

令 $\mathcal A=\{v\in C:c_v^\tau>0\}$，返回 $(\mathcal A,(c_v^\tau)_{v\in C},*)$，便完成本次 SelStep。空候选的 $B=0$，分配为空族；只有零接收候选时，各控制均为零。

这里 $k$ 限制发送总和，激活数量是正控制的个数。总和为 $1$ 的 $(0.6,0.4)$ 仍激活两个节点。因此本函数取正典容量 $K_j=|\mathcal R_j|$，允许所有候选激活。

若 $b^{\mathrm{recv}}=U$，区域头没有调节总量的空间；若 $B=M^{\max}$，所有节点都必须达到上限。前者仍可能有评分决定的分配，后者的可行集为单点。

### 2.5 三个候选的一次计算

沿用[架构 §4.5](../../constructions/weighted-propagation-learning-note.md#45-一组贯穿例子)的三个候选 $a,b,c$，聚合分别为 $(1,1),(1,-1),(0,0)$。取 $\gamma_{\max}=2$、$d_{\mathrm{reg}}=1$，使用独立评分与上下文控制。局部评分函数分别恒为 $2,1,100$；选定的证据函数在本次输入上给出 $(-1/2,-1/2,0)$，具体参数见[评分篇 §4.2](region-scoring-learning-note.md#42-所选证据)。因此

$$
(w_v)_v=(\mu_v^{\max})_v=(1,1,0),\qquad
(s_v^{\mathrm{loc}})_v=(s_v)_v=(2,1,100).
$$

Describe 返回 $d_a=(1,1,2,-1/2)$、$d_b=(1,1,1,-1/2)$、$d_c=(0,0,100,0)$。区域取 $k=2$、$K_j=3$，从描述族计算

$$
\begin{aligned}
W^{\mathrm{recv}}&=M^{\max}=2,\qquad b^{\mathrm{recv}}=1,\quad U=2,\\
\bar z_j^{\mathrm{reg}}&=-1/2,\qquad
f_j^{\mathrm{reg}}=[-1/2;\log3;\log3].
\end{aligned}
$$

区域头取 $H_j(f)=2\log(3/2)f_1$，其中 $f_1$ 是输入向量的第一分量；评分篇 §5 给出它的网络参数。于是

$$
H_j(f_j^{\mathrm{reg}})=\log(2/3),\qquad \xi_j=0.4,\qquad
B=1+0.4(2-1)=1.4.
$$

取 $\tau=2$。第三项的上限为零；前两项满足 $c_a+c_b=1.4$。内部最优性给出 $2-2c_a=1-2c_b$，于是

$$
\begin{gathered}
(c_a,c_b,c_c)=(0.95,0.45,0),\\
\operatorname{SelStep}_{j,C}(*,\theta,(d_v)_v)
=(\{a,b\},(0.95,0.45,0),*).
\end{gathered}
$$

两个正控制进入共同 Full；三个候选均按 Next 保留接收更新。高分的零接收节点 $c$ 对发送无影响。[KV §5.1](../memory/kv-memory-learning-note.md#51-从接收到输出)用这组控制继续计算记忆、完整内容与端口读出。

固定接收、评分、区域头及温度 $\tau=2$，改变节点证据，得到

| $(z_a^{\mathrm{reg}},z_b^{\mathrm{reg}})$ | $\bar z_j^{\mathrm{reg}}$ | $\xi_j$ | $B$ | 控制 $(c_a,c_b,c_c)$ |
|---|---|---|---|---|
| $(-1/2,-1/2)$ | $-1/2$ | $0.4$ | $1.4$ | $(0.95,0.45,0)$ |
| $(0,0)$ | $0$ | $0.5$ | $1.5$ | $(1,0.5,0)$ |
| $(1/2,1/2)$ | $1/2$ | $0.6$ | $1.6$ | $(1,0.6,0)$ |

表中证据通过区域头改变总量；评分决定该总量在节点之间的分配。保持第一行的证据，将温度降到 $0.5$，控制变为 $(1,0.4,0)$，总量仍是 $1.4$。若把 $k$ 改为 $1$，则 $b^{\mathrm{recv}}=U=1$，总量头失去调节空间，评分仍可改变节点之间的分配。

## 3. 怎样取得本次评分

在上例，区域收到的三个分数已经给定。若每个节点独立打分，改变另一节点的描述不会改变本节点的原始分数，却可能改变共同分配后的强度。若先由全体候选构造查询，或每个候选都读取其他候选，原始分数也可以随另一节点改变。两者在同一个 SelStep 内完成，均不读取本次 Full。

例如保持 §2.5 的上限、总量和温度。独立评分给出 $(2,1,100)$。假设改用区域评分，在这组描述上第二项增加 $2$，得到 $(2,3,100)$。这时 $2-2c_a=3-2c_b$，配合 $c_a+c_b=1.4$ 得到 $(0.45,0.95,0)$。若内容仍为 $2,-2$，下游加权均值从 $5/7$ 变成 $-5/7$。这里给定的是评分函数的输出，不能从分配规则推出第二项应当增加。

[评分篇](region-scoring-learning-note.md)依次实现本地评分、区域证据、区域头、公共查询和候选间自注意力。固定其中一套描述和评分函数，以下继续考察如何将评分变为控制。[评分篇 §7.4](region-scoring-learning-note.md#74-描述控制与一次计算)会把另一候选的记忆直接代入评分，算出份额怎样变化。

## 4. 发送规则的其他选择

已有构造从描述得到评分、节点上限与区域总量，再产生发送强度。下面保持第 1 节的返回接口，分别改变优化目标、总量的决定方式或分配公式。

统一记有正接收的候选集与实际发送总量为

$$
C_{\mathrm{eff}}=\{v\in C:w_v>0\},\qquad S=\sum_{v\in C}c_v.
$$

$C_{\mathrm{eff}}$ 称为有效候选集。空候选的控制族一律为空。所有总和按节点分别计一次。

### 4.1 约束分配

#### 4.1.1 共同优化问题与正则

为改变正则或允许总量在区间内变化，定义共同优化问题：给定节点评分 $t$、节点上限 $\mu$ 和总量范围 $[\underline S,\overline S]$，在允许范围内分配发送。这里 $\mu$ 是优化函数的上限参数；指定总量传入 $\mu^{\max}$。假设 $0\le\mu_v\le1$、$0\le\underline S\le\overline S$ 且 $\underline S\le\sum_v\mu_v$，定义

$$
\mathcal F(\mu;\underline S,\overline S)
 =\{c:0\le c_v\le\mu_v,\quad
       \underline S\le\sum_vc_v\le\overline S\}.
\tag{1}
$$

先定义二元熵 $h_B(p)=-p\log p-(1-p)\log(1-p)$、Shannon 熵项 $h_1(c)=-c\log c$，以及 $\alpha>1$ 时的 $h_\alpha(c)=(c-c^\alpha)/[\alpha(\alpha-1)]$。端点按 $0\log0=0$ 延拓。正则函数 $R$ 取下表中的一种：

| 名称 | 正则 |
|---|---|
| quad | $R=-\tfrac12\sum_vc_v^2$ |
| bern | $R=\sum_{v:\mu_v>0}\mu_v h_B(c_v/\mu_v)$ |
| ent | $R=\sum_vh_\alpha(c_v)$，固定 $\alpha\in[1,2]$ |

零上限的 bern 项取零。给定 $R$ 和正温度 $\tau=\tau_{\mathrm{sel}}$，定义共同分配函数

$$
\operatorname{Alloc}_\tau(t,\mu;\underline S,\overline S)
 =\arg\max_{c\in\mathcal F(\mu;\underline S,\overline S)}
   \{t\cdot c+\tau R(c;\mu)\}.
\tag{2}
$$

可行集非空、紧且凸，目标在可改变的分量上严格凹，故分配唯一。ent 的 $\alpha=1$ 称为约束 Shannon 选择。指定总量对应 $\underline S=\overline S$，仍使用同一个函数。

§2.4 的二次指定总量分配可写为

$$
c^\tau=\operatorname{Alloc}_\tau(s,\mu^{\max};B,B).
$$

选用表中其他正则时，描述、评分、区域头与约束均保持，只改变优化目标中的正则项。这一组函数对应 regional_total。总和固定为 $B$，从全部评分减去共同实数 $\eta$ 只会在目标中增加常数 $-\eta B$，不改变分配。

#### 4.1.2 区域阈值分配

也可以让区域用一个共同阈值调节发送意愿，在允许范围内同时决定总量与分配。沿用 §2.1—2.2 的总量范围与区域输入，以及评分篇 §5 的区域头构造，定义

$$
\eta_j=
\begin{cases}
\text{给定的实数},&\text{固定控制},\\
H_j(f_j^{\mathrm{reg}}),&\text{上下文控制}.
\end{cases}
$$

使用 §2.3 或评分篇 §6.3 的描述及上述阈值，定义

$$
t_v=s_v-\eta_j,\qquad
c^\tau=\operatorname{Alloc}_\tau
 (t,\mu^{\max};b^{\mathrm{recv}},k).
$$

这是配置 regional_threshold 的完整定义。评分和阈值共同决定实际总量，范围为 $[b^{\mathrm{recv}},U]$。固定其他输入时，提高共同阈值使总发送单调不增；在同一可微分支上如何改变各分量见[分析篇 §1.2](allocation-analysis-learning-note.md#12-约束分配的反向)。下界使用截断接收之和，允许放大上限增加而最低发送量保持。

该候选单独绑定所需区域头；它与指定总量共用头的函数形状，分别给定参数。固定阈值直接读取给定实数，证据取零。正温度函数取 $K_j=|\mathcal R_j|$。

#### 4.1.3 节点增益与固定阈值分配

另一种构造让每个节点先根据本地信息调节自身的发送上限，再在区域内按评分分配。节点增益记为 $\gamma_v$，取

$$
1\le\gamma_v\le\gamma_{\max},\qquad
\mu_v=\min(1,\gamma_v(r_v^{\mathrm{in}})_+).
\tag{3}
$$

$w_v$ 描述本次接收，$\mu_v$ 允许有界放大，满足 $w_v\le\mu_v\le\gamma_{\max}w_v$。这里将 $\mu_v$ 用作节点发送上限。

##### 增益函数

固定增益直接给定 $\gamma_v\in[1,\gamma_{\max}]$，或以有限标量参数 $\zeta_v$ 定义 $\gamma_v=1+(\gamma_{\max}-1)\sigma(\zeta_v)$。它在一次调用中不依赖当前内容或记忆。

拼接上下文增益使用评分篇 §1 的拼接特征 $f_v$。取 $W_v^\gamma\in\mathbb R^{d_r\times(d+4d_s+3)}$、$a_v^\gamma,b_v^{\gamma,h}\in\mathbb R^{d_r}$ 和标量 $b_v^\gamma$，定义

$$
\gamma_v=1+(\gamma_{\max}-1)\sigma\bigl(b_v^\gamma+
 (a_v^\gamma)^\top\operatorname{SiLU}(W_v^\gamma f_v+b_v^{\gamma,h})\bigr).
\tag{4}
$$

##### 节点描述与发送分配

选定增益后，用式 (3) 得到 $\mu_v$。评分与增益采用不同参数，可分别选择函数；固定增益无需 $f_v$。取 $\gamma_v=\gamma_{\max}$ 时，$\mu_v$ 与 §2.1 的 $\mu_v^{\max}$ 数值相同。

两种增益均可配 cat、match 或 encoded 局部评分；encoded 使用评分篇 §7.4 的描述。先看 cat／match，采用 ind 或 att 时，分别取

$$
\begin{aligned}
D_v^{\mathrm{ind}}
 &=\{(w,\mu,s):0\le w\le\mu\le1,\ \mu\le\gamma_{\max}w,\ s\in\mathbb R\},\\
D_v^{\mathrm{att}}
 &=\{(w,\mu,x,K,s):(w,\mu,s)\in D_v^{\mathrm{ind}},\
       x,K\in\mathbb R^{d_{\mathrm{sel}}}\}.
\end{aligned}
$$

相应返回为

$$
d_v=
\begin{cases}
(w_v,\mu_v,s_v^{\mathrm{loc}}),&\mathrm{ind},\\
(w_v,\mu_v,x_v^{\mathrm{sel}},K_v^{\mathrm{sel}},s_v^{\mathrm{loc}}),&\mathrm{att}.
\end{cases}
$$

采用 att 时仍用评分篇 §6 的投影、key 和 query 公式，汇集权重可选 $q_v^{\mathrm{wt}}=w_v$ 或 $q_v^{\mathrm{wt}}=\mu_v$。两者均使零接收候选对 query 无影响、弱候选的影响趋零；取 $w_v$ 时，在固定接收和记忆描述的条件下，改变发送增益不改变 query。

记 $M=\sum_{v\in C}\mu_v$。对上述描述取固定阈值 $\eta\in\mathbb R$ 和整数 $1\le k\le|\mathcal R_j|$，令

$$
b=\min(1,M),\qquad t_v=s_v-\eta,\qquad
F(\mu)=\mathcal F(\mu;b,k),\qquad
c^\tau=\operatorname{Alloc}_\tau(t,\mu;b,k).
$$

这是配置 constrained 的完整定义。$M\le1$ 时，下限等于所有节点上限之和，故唯一可行向量为 $c=\mu$；在 $M<1$ 的开区域，评分 Jacobian 为零，对 $\mu$ 的 Jacobian 为单位阵。$k=1$ 时总和恒为 $\min(1,M)$，共同阈值不影响分配。

正温度函数取 $K_j=|\mathcal R_j|$。它使用逐节点增益与固定阈值，区域没有另行计算 $B$ 或 $\eta_j$。

#### 4.1.4 发送总量与激活数量

§4.1.1—4.1.3 的三个正温度候选都在有正接收时产生正总量。指定总量与区域阈值使用 $b^{\mathrm{recv}}$ 为下界，节点增益与固定阈值分配使用 $\min(1,M)$。若 $W^{\mathrm{recv}}\ge1$ 且 $k=1$，两个区域控制候选的总量均固定为 $1$；弱总接收时，$k=1$ 仍可能有 $b^{\mathrm{recv}}<U$。

对这三个正温度函数，$k$ 约束发送总和。每个 $c_v\le1$ 只给出 $\sum c_v\le|\mathcal A|$，不能由总和上限推出正分量个数的上限。例如 $(0.8,0.6,0.4,0.2)$ 的总和为 $2$，激活四个节点。给定正总量 $S$ 和节点上限 $\mu$，还必有

$$
|\mathcal A|\ge\left\lceil S/\max_v\mu_v\right\rceil.
$$

总量下界与较小的节点上限因而可能共同要求很多节点激活。quad 与 ent 的 $\alpha>1$ 可在正温度产生精确零；Shannon 与 bern 在 §4.1.1—4.1.3 三个候选的正接收节点上全正，证明见[分析篇附录 A.1](allocation-analysis-learning-note.md#a1-约束解的连续性)。

#### 4.1.5 带角色上下界的二次分配

本候选给部分节点保留有限发送份额，让其余份额按评分竞争。角色是实例指定的固定节点属性；本节定义角色对应的边界函数，不要求所有节点都有 hub 用途。节点只有实际收到输入才进入本次候选集，角色标签不会自行产生输入。既有分配函数和默认值保持。

##### 角色、描述与总量

沿用带权构造的消息、聚合、Mem、当前特征和 Read。固定区域的一次候选集 $C$、正温度 $\tau$、整数 $1\le k\le|\mathcal R_j|$ 与有限 $\gamma_{\max}\ge1$。按 §4.1.3 的固定增益取得

$$
w_v=\min(1,(r_v^{\mathrm{in}})_+),\qquad
\mu_v=\min(1,\gamma_v(r_v^{\mathrm{in}})_+),\qquad
1\le\gamma_v\le\gamma_{\max}.
$$

先采用评分篇 §1 的 cat 局部评分与 ind 区域评分。给定角色边界函数，Describe 返回

$$
\begin{aligned}
d_v&=(w_v,\mu_v,s_v^{\mathrm{loc}},\underline c_v,\overline c_v),\\
0&\le\underline c_v\le\overline c_v\le\mu_v\le1.
\end{aligned}
$$

这里 $\underline c_v,\overline c_v$ 分别是节点 $v$ 的发送下界与上界。评分使用 Read 指定的状态；上下界由固定角色和本次 $\mu_v$ 决定。普通边界取 $(\underline c_v,\overline c_v)=(0,\mu_v)$；需要保障的节点 $h$ 可选：

$$
\begin{aligned}
\text{固定通过：}\quad&\underline c_h=\overline c_h=\mu_h,\\
\text{有限保底：}\quad&\underline c_h=\beta_h\mu_h,\quad
\overline c_h=\min(\mu_h,\alpha_h k).
\end{aligned}
$$

有限保底的参数满足 $0<\beta_h\le1,\alpha_h>0$。$\alpha_h$ 表示预算份额，$\gamma_h$ 表示接收增益。Hub 可使用这两种待遇，其他角色也可复用。这里“常亮”指正接收时发送强度为正，不是自主心跳。

将所选角色的函数记为 $\underline c_v(\mu),\overline c_v(\mu)$。固定满足下文全输入可行条件的角色参数，定义

$$
\begin{aligned}
D_v^{\mathrm{role,ind}}=\{(w,\mu,s,\underline c,\overline c):{}&
0\le w\le\mu\le1,\\
&\mu\le\gamma_{\max}w,\quad s\in\mathbb R,\\
&\underline c=\underline c_v(\mu),\quad
\overline c=\overline c_v(\mu)\}.
\end{aligned}
$$

Describe 与 SelStep 的每个描述都须属于对应空间；上下界不是可独立任取的字段。这样可行性覆盖整个乘积定义域及每个候选子集，而不只覆盖实际运行产生的描述。

只对实际 $C$ 求和，取 $b=\min(1,\sum_v\mu_v)$，定义

$$
U=\min(k,\sum_v\overline c_v),\qquad
L=\max\left(\sum_v\underline c_v,\min(b,U)\right).
$$

下文条件保证 $\sum\underline c_v\le U$。给定固定阈值 $\eta\in\mathbb R$，令 $t_v=s_v^{\mathrm{loc}}-\eta$，定义

$$
c=\underset{\substack{\underline c_v\le c_v\le\overline c_v\\
L\le\sum_vc_v\le U}}{\arg\max}
\left(\sum_vt_vc_v-\frac{\tau}{2}\sum_vc_v^2\right).
$$

这是 role_bounded_quad 的区间模式。返回激活集 $\mathcal A=\{v:c_v>0\}$ 与控制族，区域历史为单点，正典容量取 $K_j=|\mathcal R_j|$。$k$ 约束发送总和，不限制正分量个数；Full 与 Next 沿用共同定义，全部候选保留接收更新。

例如，一个 hub 与两个普通节点的上限为 $(1,1,1)$，$k=2$，hub 取 $\beta=1/4,\alpha=1/2$。于是 $\underline c=(1/4,0,0),\overline c=(1,1,1)$，$L=1,U=2$。取 $\tau=1,\eta=0,s=(-2,1,0.8)$，解为 $(0.25,0.975,0.775)$。Hub 本次缺席时，只对两个普通候选求解，得到 $(1,0.8)$；不读取缺席 hub 的旧描述，也不为其占预算。

##### 对所有合法输入保证可行

设区域中的固定通过节点集为 $H_f$、有限保底节点集为 $H_b$。一组便于配置的充分条件是

$$
|H_f|+\sum_{h\in H_b}\beta_h\le k,\qquad
\beta_h\le\alpha_h k\quad(h\in H_b).
$$

因为 $0\le\mu_h\le1$，这些条件保证逐节点 $\underline c\le\overline c$，且任意候选子集都有 $\sum\underline c\le k$。再由 $\sum\underline c\le\sum\overline c$ 得 $\sum\underline c\le U$，从而 $L\le U$、可行集非空。更一般的边界函数须另给覆盖所有合法描述的证明。

四 hub 独立成区，取 $k=2,\beta=1/4,\alpha=1/2$ 满足条件。四个固定通过 hub 则要求 $k\ge4$，此时均有 $c_h=\mu_h$，没有分配权衡。单 hub 区取 $k=1$、固定通过，数值上就是 constrained 单候选的 $c_h=\mu_h$。

混合区取 $k=k_D+k_H$ 时，保底仍按该区完整 $k$ 检查。预算留有余量不保证每次普通节点都获份额；若要求普通组最低份额，须另定义组约束。

##### 区域评分与指定总量

采用 att 时，描述空间扩为

$$
\begin{aligned}
D_v^{\mathrm{role,att}}=\{(w,\mu,x,K,s,\underline c,\overline c):{}&
(w,\mu,s,\underline c,\overline c)\in D_v^{\mathrm{role,ind}},\\
&x,K\in\mathbb R^{d_{\mathrm{sel}}}\}.
\end{aligned}
$$

按评分篇 §6 返回对应向量，固定 query_weight=received，用 $w$ 汇集 query，将最终 $s_v$ 代入上述二次目标。普通节点与 hub 的 Mem 可来自不同记忆，只需提供相容描述；完整内容仍通过消息传播。

还可固定 $\xi\in[0,1]$，取 $B=L+\xi(U-L)$，将总量区间替换为 $\sum c_v=B$。若使用上下文头，则向描述空间增加评分篇 §4 的证据向量 $z_v^{\mathrm{reg}}\in\mathbb R^{d_{\mathrm{reg}}}$，按 §2.2 以 $w$ 汇集、统计项使用 $\sum w,\sum\mu$，令 $\xi=\sigma(H_j(f_j^{\mathrm{reg}}))$。也可明确选择原下界 $b=\min(1,\sum w)$；所选描述、总量头和下界须一同记录。$\min(b,U)$ 避免角色封顶令原下界不可达。

接收下界在有正接收时保障正发送，并允许评分决定是否使用更大的发送上限。两种下界均连续，连续性本身不要求取 $\min(1,\sum\mu)$。例如 $w=(0.1,0.2),\mu=(0.2,0.4),k=1$ 时，接收下界给出总量区间 $[0.3,0.6]$；取 $\tau=1,\eta=0,s=(-2,1)$，quad 分配为 $(0,0.4)$。改用 $\mu$ 下界时区间为 $[0.6,0.6]$，唯一分配为 $(0.2,0.4)$。

$b=\min(1,\sum\mu)$ 且全部节点取 $\underline c=0,\overline c=\mu$ 时精确恢复 quad、constrained。接收下界也可能没有调节空间，例如所有上限均等于接收且其和小于 1。二次候选的求解、性质及配置分别见[分析篇 §1.5](allocation-analysis-learning-note.md#15-角色上下界的求解与导数)、分析篇 §3.3、[分析篇附录 S.4](allocation-analysis-learning-note.md#s4-角色分配的配置与边界)；编码评分的描述扩展见评分篇 §7.4。

#### 4.1.6 带角色上下界的 Shannon 分配

保持 §4.1.5 的角色、接收、增益、评分、描述及 $L,U$。取相同正温度，改用 Shannon 正则：

$$
c=\underset{\substack{\underline c_v\le c_v\le\overline c_v\\
L\le\sum_vc_v\le U}}{\arg\max}
\left(\sum_v(s_v-\eta)c_v-\tau\sum_vc_v\log c_v\right).
$$

端点取 $0\log0=0$。此函数命名 role_bounded_shannon；指定总量模式仍将区间替换为 $\sum c=B$。可行性由同一角色条件保证，目标严格凹，故控制唯一。返回 $(\{v:c_v>0\},(c_v),*)$，正典容量为全区节点数；全部候选保留 Upd。

普通边界、received 下界、固定最大增益及固定阈值时，数值上与 regional_threshold 的约束 Shannon 相同。角色函数允许在混合区保留 Hub 份额。quad 与 Shannon 可以固定同样评分、边界和预算比较；区间模式下的实际总量仍可能不同。

普通区域有正接收时，所有正接收候选在正温度下均正发送。一般角色区域须看剩余可行空间：若 $U>\sum\underline c$，所有正上界坐标均正；若 $U=\sum\underline c$，控制只能等于下界，普通坐标可能为零。指定总量用 $B$ 代替此处的 $U$。证明见[分析篇 §3.4](allocation-analysis-learning-note.md#34-角色-shannon-的连续性与正支持)。

### 4.2 通过 Attention 份额分配

这一组规则使用 §4.1.3 的节点增益描述，先用 Attention 计算候选之间的归一化份额，再按各自公式将份额变为发送强度。三种候选共用以下内部计算，无需求解约束乘子。

给定非负基权重 $a_v$ 和正温度，归一化分母 $Z$ 与份额 $p_v^{\mathrm{sel}}$ 定义为

$$
Z=\sum_ua_ue^{s_u/\tau_{\mathrm{sel}}},\qquad
p_v^{\mathrm{sel}}=\begin{cases}a_ve^{s_v/\tau_{\mathrm{sel}}}/Z,&Z>0,\\0,&Z=0.\end{cases}
\tag{5}
$$

记 $p=(p_v^{\mathrm{sel}})_{v\in C}$。有正基权重时，$p$ 的和为 $1$，正分量恰在 $a_v>0$ 的候选上。非空候选集上取全部 $a_v=1$，得到通常的 $\operatorname{softmax}(s/\tau_{\mathrm{sel}})$。$p_v^{\mathrm{sel}}$ 是共同的中间量；各候选最终给出的 $c_v$ 才是 SelStep 的控制。

#### 4.2.1 直接 Attention

取 $a_v=\mu_v$ 或 $a_v=w_v$，定义

$$
c_v=\mu_vp_v^{\mathrm{sel}}.
\tag{6}
$$

两种基权重的支持相同，均激活全部有效候选。有效候选非空时，总和是各节点上限的加权平均：$0<S\le\max_v\mu_v\le1$；无有效候选时 $S=0$。每个节点保留 $c_v\le\mu_v$，区域不施加约束优化中的总量下限。只有一个有效候选时发送 $c_v=\mu_v$。

使用 $\mu$ 时，增益既参与份额又参与幅度；使用 $w$ 时，固定评分和接收后，增益只通过本节点外乘的 $\mu_v$ 生效。再将[评分公式 5](region-scoring-learning-note.md) 的 query 权重取为 $w$，就同时移除了增益经 query 影响其他评分的直接依赖。后续消息和未来记忆仍连接整个网络。

#### 4.2.2 固定总强度 Attention

取 $a_v=1$ 或 $a_v=\mu_v$，定义

$$
c_v=p_v^{\mathrm{sel}}.
\tag{7}
$$

有正基权重时 $S=1$，每节点只受 $c_v\le1$ 限制。$a=1$ 激活全部真实候选，包括只收到零强度消息的候选；$a=\mu$ 激活全部有效候选，全零接收时返回零。两种函数均为固定正温度的稠密设计。

在非空单候选处，任意正接收可触发单位发送；$a=\mu$ 在接收趋零处因而不连续。$a=1$ 还保留零强度候选的参与。写入和发送各按自己的定义进行。

#### 4.2.3 总量缩放 Attention

取 $a_v=\mu_v$，先定总量 $B=\min(1,M)$，再定义

$$
c_v=Bp_v^{\mathrm{sel}}.
\tag{8}
$$

$M>0$ 时全部有效候选激活，总和为 $B$；$M=0$ 时全部为零。这里 $\mu_v$ 决定份额及区域总量，单节点上限为 $1$。例如 $\mu=(0.1,0.1)$、$p=(0.9,0.1)$ 时，$c=(0.18,0.02)$，第一项超过本节点的 $\mu_1$。

全部接收趋零时 $B\to0$，故总发送趋零；低总量时仍可依评分重新分配。固定正温度的完整连续性见[分析篇附录 A.3](allocation-analysis-learning-note.md#a3-无求根规则的零边界)。这个函数的温度趋零行为需另行分析。

### 4.3 按比例分配

沿用 §4.1.3 的节点增益描述，固定整数 $1\le k\le|\mathcal R_j|$，定义

$$
c_v=\begin{cases}\mu_v\min(k,M)/M,&M>0,\\0,&M=0.\end{cases}
\tag{9}
$$

它将总量 $\min(k,M)$ 按各节点 $\mu_v$ 所占的比例分配，属于 $F(\mu)$，在有效候选上全正。评分不参与该函数，因此没有从分配到评分的直接导数。它可以组成完整模型，也可用于研究中的稠密参照。

### 4.4 直接按评分排序的配对函数

下面给出与约束分配使用相同描述和评分的三种排序函数。它们直接计算发送结果，无需温度；与正温度分配的收敛关系由[分析篇第 2 节](allocation-analysis-learning-note.md#2-温度极限与硬选择)的条件确定。

#### 4.4.1 按评分选择节点

区域阈值与节点增益的硬函数共用下面的规则。给定整数 $1\le k\le|\mathcal R_j|$、调整后评分 $t$ 与节点上限 $\mu$，只对正上限候选按 $t_v$ 从高到低排序，同分使用固定节点序。有正评分时取前 $\min(k,\#\{v:\mu_v>0,t_v>0\})$ 个正评分候选；全非正时取最高分的一个；无正上限候选时取空集。将所得集合记为 $\mathcal A$，定义

$$
c_v^{\mathrm{hard}}=\mu_v\mathbf1[v\in\mathcal A].
\tag{10}
$$

这里的 $\mu$ 是规则的上限参数；下文分别传入 $\mu^{\max}$ 或节点增益得到的 $\mu$。两种绑定都使 $k$ 限制激活数量，选中节点发送其对应上限。

#### 4.4.2 指定总量的零温分配

指定总量的**零温分配**（regional_total_zero）保留 Describe、评分、节点上限及产生 $B$ 的区域头，按 $s_v$ 从高到低排列正接收候选 $v_1,\ldots,v_m$，同分按固定节点序，逐个填入允许的发送量：

$$
c_{v_i}^0=\min\left(\mu_{v_i}^{\max},
       \left[B-\sum_{h<i}\mu_{v_h}^{\max}\right]_+\right).
$$

其余节点取零；空候选返回空族。零温函数仍精确发送总量 $B$，至多一个节点严格处于零与自身上限之间。它与正温度函数均取容量 $K_j=|\mathcal R_j|$；一般节点上限较小时，激活数可超过 $k$。分析篇 §2.2 给出两种函数的收敛关系及评分条件。

#### 4.4.3 两种阈值分配的配对硬选择

区域阈值分配的**配对硬选择**（regional_threshold_hard）保留同一 Describe、节点上限、评分和阈值函数，向 §4.4.1 的排序规则传入 $t=s-\eta_j$ 与 $\mu^{\max}$。硬函数取 $K_j=k_j$，正温度函数取 $K_j=|\mathcal R_j|$。一般非二元接收时，硬函数未必满足下界 $b^{\mathrm{recv}}$；两者在单位输入与评分条件下的关系见分析篇 §2.4。

节点增益与固定阈值分配的**配对硬选择**（hard_selection）使用相同的节点增益描述与固定阈值，向 §4.4.1 传入 $t=s-\eta$ 与 $\mu$。硬函数取 $K_j=k_j$，正温度函数取 $K_j=|\mathcal R_j|$。分析篇 §2.5 比较这两份运行，分析篇 §2.6 给出条件不满足时的例子。

## 5. 组合与比较

### 5.1 从所选函数得到完整返回

采用 cat／match 局部评分时，指定总量和区域阈值使用 §2.3 的四元组描述；采用 att 区域评分时，按评分篇 §6.3 扩为六元组。两种角色分配使用 §4.1.5 的角色描述，其他发送规则使用 §4.1.3 的节点增益描述。

采用 encoded 局部评分时，按评分篇 §7.4 改用 $(w_v,\mu_v,s_v^{\mathrm{loc}},z_v^E)$，区域评分选择 ind 或 self_attention。角色上下界与区域证据按所选发送规则追加，指定总量与区域阈值仍要求 $\mu_v=\mu_v^{\max}$。评分、key、证据与增益按[分析篇附录 S.1](allocation-analysis-learning-note.md#s1-配置名称)、S.4—S.5 的兼容关系绑定，字段按相应描述空间组装。

由此确定 $\operatorname{Describe}_v[\operatorname{Mem}_v,p_v]$：一次求值使用 $(q,\theta,h)$，读取本节点记忆并返回所需描述。架构的 Read 将 $q$ 取为描述模式指定的 $q_v^{\mathrm{read}}$。SelStep 收齐描述后使用已绑定的评分与发送函数。

选定发送函数后，令 $\mathcal A=\{v\in C:c_v>0\}$，SelStep 返回 $(\mathcal A,(c_v)_{v\in C},*)$；空候选返回 $(\varnothing,(),*)$。所选正典容量须覆盖该函数可能产生的激活数量：

| 发送规则 | 每节点上限 | 有正发送时的总和 | 激活范围 | 正典容量 $K_j$ |
|---|---|---|---|---|
| 指定总量分配 | $\mu_v^{\max}$ | $B$ | quad／ent 的 $\alpha>1$ 可稀疏；Shannon／bern 全有效 | $\lvert\mathcal R_j\rvert$ |
| 指定总量的零温分配 | $\mu_v^{\max}$ | $B$ | 按评分填满，可有一个未饱和节点 | $\lvert\mathcal R_j\rvert$ |
| 区域阈值分配 | $\mu_v^{\max}$ | $[b^{\mathrm{recv}},U]$ | quad／ent 的 $\alpha>1$ 可稀疏；Shannon／bern 全有效 | $\lvert\mathcal R_j\rvert$ |
| 节点增益与固定阈值，quad／ent，$\alpha>1$ | $\mu_v$ | $[\min(1,M),\min(k,M)]$ | 可以精确稀疏 | $\lvert \mathcal R_j\rvert$ |
| 节点增益与固定阈值，Shannon／bern | $\mu_v$ | 同上 | 全部有效候选 | $\lvert \mathcal R_j\rvert$ |
| 角色上下界二次分配 | $\overline c_v\le\mu_v$ | $[L,U]$ 或 $B$ | 正接收保底节点全正，其余可稀疏 | $\lvert\mathcal R_j\rvert$ |
| 角色上下界 Shannon 分配 | $\overline c_v\le\mu_v$ | $[L,U]$ 或 $B$ | 有剩余可行预算时，正上界坐标全正 | $\lvert\mathcal R_j\rvert$ |
| 直接 Attention，两种基权重 | $\mu_v$ | $(0,\max\mu]$ | 全部有效候选 | $\lvert \mathcal R_j\rvert$ |
| 固定总强度 Attention | $1$ | $1$ | 全部真实或全部有效候选 | $\lvert \mathcal R_j\rvert$ |
| 总量缩放 Attention | $1$ | $\min(1,M)$ | 全部有效候选 | $\lvert \mathcal R_j\rvert$ |
| 按比例分配 | $\mu_v$ | $\min(k,M)$ | 全部有效候选 | $\lvert \mathcal R_j\rvert$ |
| 区域阈值的配对硬选择 | $\mu_v^{\max}$ | $\sum_{v\in\mathcal A}\mu_v^{\max}$ | $1$ 至 $k$ 个有效候选 | $k$ |
| 节点增益与固定阈值的硬选择 | $\mu_v$ | $\sum_{v\in \mathcal A}\mu_v$ | $1$ 至 $k$ 个有效候选 | $k$ |

角色 Shannon 的剩余可行预算条件在区间模式为 $U>\sum_v\underline c_v$，指定总量模式为 $B>\sum_v\underline c_v$；等号成立时只能返回 $c=\underline c$，普通坐标可能为零，见 §4.1.6。

正典 $K_j$ 只声明允许的激活数量，$\mathcal A$ 仍由具体函数返回。训练或推理使用哪一种函数由配置给出。固定正温度的任一种函数均可持续使用。

正控制仍调用共同 Full，全部候选仍按 Next 保留更新。区域头与求解器只产生本次内部量，精确继续无需增加持久状态。

### 5.2 更换阈值与节点增益

保持 §2.5 的接收、评分、上限和 quad，先取温度 $0.5$。指定总量 $B=1.4$ 得到 $(1,0.4,0)$；区域阈值取固定控制 $\eta_j=0.8$，也得到同一向量。前者强制总和为 $1.4$，后者在总量范围 $[1,2]$ 内达到该值。[分析篇 §1.2](allocation-analysis-learning-note.md#12-约束分配的反向)改变第二项的评分，比较两者在同一个解处的导数。

再采用节点增益描述，取固定 $\gamma_v=1$，于是 $\mu=(1,1,0)$。Describe 返回 $d_a=(1,1,2)$、$d_b=(1,1,1)$、$d_c=(0,0,100)$。

节点增益与固定阈值分配取 $k=2,\eta=0.8$、温度 $0.5$，仍给出 $(1,0.4,0)$。这里接收已使节点上限饱和，不同分配在这些参数上数值相同。

节点增益与固定阈值分配再取 $k=1,\eta=0,\tau_{\mathrm{sel}}=2$，总和被约束为 $1$。由 $c_a+c_b=1$ 得

$$
c_a=\tfrac12+\frac{2-1}{2\cdot2}=\tfrac34,\qquad
c_b=\tfrac14,\qquad
\operatorname{SelStep}_{j,C}(*,\theta,(d_v)_v)
=(\{a,b\},(3/4,1/4,0),*).
$$

这组控制对应[架构 §4.5](../../constructions/weighted-propagation-learning-note.md#45-一组贯穿例子)的节点增益与固定阈值一行；[KV §5.1](../memory/kv-memory-learning-note.md#51-从接收到输出)在共同记忆与内容上分别完成本分支和 §2.5 的指定总量分支。保持这个 $k=1$ 的配置，只将温度降到 $0.5$，控制变为 $(1,0,0)$。它与指定 $B=1.4$ 的温度变化使用不同的总量条件。

### 5.3 弱接收的发送范围

取 $w=(0.2,0.2)$、$\gamma_{\max}=2$、$k=1$，得到 $\mu^{\max}=(0.4,0.4)$、$b^{\mathrm{recv}}=0.4$、$U=0.8$。

使用 cat、ind，将评分头的输出权重置零、偏置取 $(1,0)$，故 $s=(1,0)$。区域控制取 fixed，Describe 返回 $(0.2,0.4,1,0)$ 与 $(0.2,0.4,0,0)$，最后一项为所选宽度的零向量。任意相容记忆均可接入。用 quad、$\tau=1$：

| 指定比例 $\xi_j$ | 实际总量 $B$ | 控制 $c$ |
|---|---|---|
| $0$ | $0.4$ | $(0.4,0)$ |
| $1/2$ | $0.6$ | $(0.4,0.2)$ |
| $1$ | $0.8$ | $(0.4,0.4)$ |

在 $0.4<B<0.8$ 内，第一节点已达上限，增加总量全部进入第二节点。即使两个节点上限之和小于 $1$，也不能直接返回全部上限。作为比较，节点增益与固定阈值分配在相同节点上限下的下界为 $0.8$，因而强制 $(0.4,0.4)$。

### 5.4 同一组输入下的稠密规则

取 $\mu=w=(0.2,1)$、相等评分；表中的约束 Shannon 使用节点增益与固定阈值分配，$k=1$：

| 规则 | $c$ |
|---|---|
| 固定总强度，基权重 $1$ | $(1/2,1/2)$ |
| 固定总强度，基权重 $\mu$ | $(1/6,5/6)$ |
| 直接 Attention | $(1/30,5/6)$ |
| 总量缩放 Attention | $(1/6,5/6)$ |
| 约束 Shannon | $(0.2,0.8)$ |

四个候选均有 $\mu=w=0.1$ 且评分相等时，上述规则每节点分别发送 $0.25,0.25,0.025,0.1,0.1$。最后两种的同分前向相同，改变评分后的响应可以不同。

### 5.5 分配与饱和

本节使用节点增益与固定阈值分配。记 $\operatorname{clip}(x,l,h)=\min(h,\max(l,x))$。取 $\mu=(1,1),k=1$，评分差 $\Delta=s_1-s_2$，quad 的解为

$$
c_1=\operatorname{clip}\left(\tfrac12+\tfrac\Delta{2\tau},0,1\right),\qquad c_2=1-c_1,
$$

$|\Delta|<\tau$ 时两者均激活；$\Delta>\tau$ 时分配保持 $(1,0)$，小幅评分变化不再改变控制。分量固定在零或发送上限的范围称为饱和区。

取四个单位上限、$t=(4,3,2,1),k=2$，quad 在温度 $5,2,0.4$ 时分别给出 $(0.8,0.6,0.4,0.2)$、$(1,0.75,0.25,0)$、$(1,1,0,0)$。正温度可以产生真实零分量；其是否节约下游准备取决于图。

### 5.6 与 softmax、sparsemax、entmax 的关系

有效候选非空、各自的 $\mu_v=1$ 且 $k=1$ 时，节点增益与固定阈值分配的可行集 $F(\mu)$ 为概率单纯形 $\{c:c_v\ge0,\sum_vc_v=1\}$。ent 在此集合上的解称为 $\alpha$-entmax；$\alpha=1$ 给出 softmax，$\alpha=2$ 给出称为 sparsemax 的欧氏投影 $\arg\min_{c\in F(\mu)}\|c-s/\tau\|_2^2$，quad 也给出同一投影。最高分唯一时，零温极限只选该候选，称为 Top-1。

上限全为 $1$ 保证上述等式对任意评分成立。对给定评分，更一般的 Shannon 判定是：取 $k=1$，在非空有效候选集上令 $p=\operatorname{softmax}(s/\tau_{\mathrm{sel}})$；若每个 $p_v\le\mu_v$，则 $c=p$。这些不等式蕴含 $M\ge1$，故总和为 $1$，而 $p$ 已在整个概率单纯形上最大化 Shannon 目标。例如 $\mu=(0.6,0.6)$、相等评分给出 $c=(0.5,0.5)$。

固定上限，所有 $p_v<\mu_v$ 时，这一等式在评分的邻域内保持，评分导数就是通常的 softmax 导数。等于某个上限时，前向等值仍成立，边界反向须按分析篇 §1.2 的分支分别判断。

一般总和区间上有

$$
R^{\mathrm{ent}}_{\alpha=2}=R^{\mathrm{quad}}+\tfrac12\sum_vc_v.
\tag{11}
$$

要取得相同分配，取 $\eta_{\mathrm{ent},2}=\eta_{\mathrm{quad}}+\tau/2$；总和固定时无需这项移位。固定评分和上限令温度趋于无穷时，解趋于可行集上正则的唯一最大点，见[分析篇附录 A.1](allocation-analysis-learning-note.md#a1-约束解的连续性)。


求解与导数见[分析篇 §1](allocation-analysis-learning-note.md)，正温度与硬选择何时能够配对见[分析篇 §2](allocation-analysis-learning-note.md#2-温度极限与硬选择)，零接收与连续性逐项核对见[分析篇 §3](allocation-analysis-learning-note.md#3-发送规则如何满足架构条件)。
