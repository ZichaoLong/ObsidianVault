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

# 分配的求解、导数与极限

假设两个候选合计必须发送 $1.4$。若第一项在评分小幅变化时始终达到上限 $1$，第二项只能是 $0.4$。若只要求合计在 $1$ 与 $2$ 之间，同一个解附近的第二项却可能随评分变化。怎样求出解，又怎样知道一个评分还能不能改变它？

沿用[分配篇 §4.1.1](region-allocation-learning-note.md#411-共同优化问题与正则)的可行集与目标函数。先把评分当作给定的数，求出控制及其对各自变量的导数。若评分本身依赖接收或记忆，还要沿[评分篇](region-scoring-learning-note.md)的函数继续求导。

## 1. 求解与导数

### 1.1 一个标量乘子

求解共同函数 Alloc 时，按所选分配规则传入 $\mu,t,\underline S,\overline S$，记 $M=\sum_v\mu_v$。

先处理可行集只有一个点的情形。若 $M=0$ 或 $\overline S=0$，返回零。若 $\underline S=M$，返回 $\mu$。其余情形对实数 $x$、上限 $\mu\in[0,1]$ 和正温度 $\tau$ 定义响应函数。

| 正则 | $g(x,\mu;\tau)$ |
|---|---|
| quad | $\operatorname{clip}(x/\tau,0,\mu)$ |
| bern | $\mu\sigma(x/\tau)$ |
| Shannon | $\min(\mu,e^{x/\tau-1})$ |
| ent，$\alpha>1$ | $\min(\mu,[(\alpha-1)x/\tau+1/\alpha]_+^{1/(\alpha-1)})$ |

定义 $S(\lambda)=\sum_vg(t_v-\lambda,\mu_v;\tau)$，表示给定乘子时的发送总和。令 $\lambda_U,\lambda_L$ 分别为总和上限、下限的非负乘子，$\lambda=\lambda_U-\lambda_L$。最优性条件为

$$
\begin{aligned}
c_v&=g(t_v-\lambda,\mu_v;\tau),\qquad\lambda=\lambda_U-\lambda_L,\\
\lambda_U,\lambda_L&\ge0,\quad
 \lambda_U(S-\overline S)=0,\quad\lambda_L(\underline S-S)=0.
\end{aligned}
\tag{1}
$$

先用 $\lambda=0$；总和过大时求 $S(\lambda)=\overline S$ 的非负根，过小时求 $S(\lambda)=\underline S$ 的非正根。指定总量时两端均为 $B$，求 $S(\lambda)=B$，乘子可取任意符号。响应单调，二分或有区间保护的 Newton 法即可求解。quad 还可排序断点。乘子可能不唯一，发送向量仍唯一。

在分配篇 §2.5，$t=(2,1,100)$、$\mu=(1,1,0)$，二次正则取 $\tau=2$，指定 $B=1.4$。先令 $\lambda=0$，响应为 $(1,0.5,0)$，合计 $1.5$，超过目标。对 $0<\lambda<1$ 有

$$
S(\lambda)=\frac{2-\lambda}{2}+\frac{1-\lambda}{2}=1.5-\lambda.
$$

故 $\lambda=0.1$，得 $c=(0.95,0.45,0)$。前两项都在内部。保持总量，只把第一项评分增加足够小的 $\delta$，乘子增加 $\delta/2$，两项控制分别改变 $\delta/4,-\delta/4$。下节推广这一计算。

指定总量候选的响应输入为 $s_v-\lambda$，乘子用于达到指定的 $B$。区域阈值候选的响应输入为 $s_v-\eta_j-\lambda$，其中 $\eta_j$ 是区域头输出，乘子保证总量约束。两个候选均只求一个标量乘子。

分配篇 §4.1.1—4.1.3 三个候选的 Shannon 在有效节点上全正；bern 在 $0<S<M$ 时各有效分量都严格处于上下限之间，$S=M$ 时全取上限。quad 与 ent 的 $\alpha>1$ 可在正温度达到零和上限。各端点及证明见附录 A.1。

### 1.2 约束分配的反向

固定温度和正则形状。在保持零、内部、上限状态及总和约束松紧不变的光滑分支上，记 $x_v^{\mathrm{resp}}=t_v-\lambda$，并在此处求响应导数 $a_v^{\mathrm{resp}}=\partial g/\partial x$、$e_v^{\mathrm{resp}}=\partial g/\partial\mu$。

| 分支 | $a_v^{\mathrm{resp}}$ | $e_v^{\mathrm{resp}}$ |
|---|---|---|
| quad，$0<c_v<\mu_v$ | $1/\tau$ | $0$ |
| ent，$0<c_v<\mu_v$ | $c_v^{2-\alpha}/\tau$ | $0$ |
| bern，$p_v^{\mathrm{occ}}=c_v/\mu_v$ | $\mu_vp_v^{\mathrm{occ}}(1-p_v^{\mathrm{occ}})/\tau$ | $p_v^{\mathrm{occ}}$ |
| quad／ent，上限饱和 | $0$ | $1$ |
| quad／ent，零饱和 | $0$ | $0$ |

若总和在本分支由一个等式确定，将其值记为 $T$：它可以是起作用的下界、上界，或指定总量 $B$。当 $A_0=\sum_va_v^{\mathrm{resp}}>0$ 时，微分给出

$$
\begin{aligned}
d\lambda&=\frac{\sum_va_v^{\mathrm{resp}}dt_v+\sum_ve_v^{\mathrm{resp}}d\mu_v-dT}{A_0},\\
dc_v&=a_v^{\mathrm{resp}}(dt_v-d\lambda)+e_v^{\mathrm{resp}}d\mu_v.
\end{aligned}
\tag{2}
$$

对标量目标 $\mathcal L$，记 $g_v^{\mathcal L}=\partial\mathcal L/\partial c_v$、$\bar g=\sum_va_v^{\mathrm{resp}}g_v^{\mathcal L}/A_0$，则

$$
\begin{aligned}
\frac{\partial\mathcal L}{\partial t_v}&=a_v^{\mathrm{resp}}(g_v^{\mathcal L}-\bar g),\\
\frac{\partial\mathcal L}{\partial\mu_v}&=e_v^{\mathrm{resp}}(g_v^{\mathcal L}-\bar g),\\
\frac{\partial\mathcal L}{\partial T}&=\bar g.
\end{aligned}
\tag{3}
$$

式 (3) 将 $t,\mu,T$ 当作独立输入求偏导，再沿其定义使用链式法则。指定总量候选取 $T=B$；区域阈值候选的下界 $T=b^{\mathrm{recv}}$ 随接收变化；节点增益与固定阈值分配在 $M>1$ 时，$T=1$ 或 $k$ 为常数。提高一个未饱和评分会在可响应的候选之间重新分配；其负梯度方向比较该候选与加权平均的任务边际影响。总和上下限都松弛时，$\lambda=0$ 固定，直接用 $dc_v=a_v^{\mathrm{resp}}dt_v+e_v^{\mathrm{resp}}d\mu_v$。

对 quad，固定上限并令 $\mathcal I=\{v:0<c_v<\mu_v\}$，记 $I$ 为 $|\mathcal I|$ 维单位矩阵，$\mathbf1$ 为同维的全一向量。在 $\mathcal I\ne\varnothing$ 且约束状态保持的光滑分支上，未饱和分量对其评分的 Jacobian 为

$$
\frac{\partial c_{\mathcal I}}{\partial t_{\mathcal I}}
=\begin{cases}
\displaystyle\frac1\tau\left(I-\frac{\mathbf1\mathbf1^\top}{|\mathcal I|}\right),
 &\text{总和固定在下限或上限},\\
\displaystyle\frac1\tau I,&\text{总和上下限都松弛}.
\end{cases}
$$

例如节点增益与固定阈值分配取 $\mu=(1,1,1),k=3,\tau=1,t=(0.4,0.5,0.6)$ 时，$c=t$ 且 $1<\sum c_v<3$；全部评分同时小幅增加，全部控制量随之增加。

总和固定且只有一个未饱和候选时，评分导数为零；式 (3) 中各可响应候选的任务边际影响相同时，评分梯度也为零。$A_0=0$ 时不得除零，应沿严格饱和分支求导。分支切换处另给单侧或广义导数。

回到[分配篇 §5.2](region-allocation-learning-note.md#52-更换阈值与节点增益)。取二次正则、温度 $0.5$，仅让第二项评分从 $1$ 变成 $1+\delta$，其中 $|\delta|<0.1$。第三项上限是零。比较两个原先都给出 $(1,0.4,0)$ 的函数。

- 指定总量 $1.4$ 时，若第一项饱和，第二项就等于 $0.4$。此时第一项的边际值为 $2-0.5=1.5$，高于第二项的 $1+\delta-0.5\times0.4=0.8+\delta$，故第一项确实保持饱和。第二项对自身评分的导数为零。
- 取固定区域阈值 $0.8$ 时，第一项仍饱和，第二项为 $(1+\delta-0.8)/0.5=0.4+2\delta$。总和严格在 $1$ 与 $2$ 之间，无须再调节。第二项对自身评分的导数为 $2$。

**区域头的反向。** 固定评分和节点上限，在上述非退化等式分支，指定总量满足

$$
\begin{gathered}
\frac{\partial c_v}{\partial B}=\frac{a_v^{\mathrm{resp}}}{A_0},\qquad
\frac{\partial\mathcal L}{\partial B}=\bar g,\\
dB=(1-\xi_j)\,db^{\mathrm{recv}}+\xi_j\,dU+
       (U-b^{\mathrm{recv}})\,d\xi_j.
\end{gathered}
$$

quad 的未饱和节点集 $\mathcal I$ 上，$\partial c_v/\partial B=1/|\mathcal I|$。总量头在 $U=b^{\mathrm{recv}}$ 时无作用；上下文 sigmoid 饱和或任务边际影响相消也可能使反馈很弱。

区域阈值的 $dt_v=ds_v-d\eta_j$。固定其他量，总和被等式固定时，共同平移由 $\lambda$ 抵消，$\partial c/\partial\eta_j=0$；总和上下界均松弛时，

$$
\frac{\partial c_v}{\partial\eta_j}=-a_v^{\mathrm{resp}},\qquad
\frac{\partial\mathcal L}{\partial\eta_j}
 =-\sum_va_v^{\mathrm{resp}}g_v^{\mathcal L}.
$$

分配篇 §5.2 的例子仅列 $a,b$ 两项。在 $\tau=0.5$ 时，指定总量的 $dc/dB=(0,1)$，区域阈值的 $dc/d\eta_j=(0,-2)$。分别固定 $B$ 或 $\eta_j$，两者对评分 $s$ 的 Jacobian 为

$$
\left.\frac{\partial c}{\partial s}\right|_B
 =\begin{pmatrix}0&0\\0&0\end{pmatrix},
\qquad
\left.\frac{\partial c}{\partial s}\right|_{\eta_j}
 =\begin{pmatrix}0&0\\0&2\end{pmatrix}.
$$

这些偏导描述固定分支；完整反向还经过 $b^{\mathrm{recv}},U,\mu^{\max}$、区域摘要、所选证据构造、评分和记忆。截断接收、节点上限及 min 的转折分别声明边界导数。所有分量都固定在边界时，指定总量的独立变化可能立即切换分支，此时不能使用除以 $A_0$ 的公式。

### 1.3 Attention 分配的反向

在[分配公式 5](region-allocation-learning-note.md) 的 $Z>0$ 分支，把评分和基权重看作独立输入，记 $J_p=\operatorname{diag}(p)-pp^\top$，有

$$
\frac{\partial p_v^{\mathrm{sel}}}{\partial s_u}=\frac{p_v^{\mathrm{sel}}}{\tau}(\mathbf1[v=u]-p_u^{\mathrm{sel}}),\qquad
\frac{\partial p_v^{\mathrm{sel}}}{\partial a_u}=\frac{e^{s_u/\tau}}Z(\mathbf1[v=u]-p_v^{\mathrm{sel}}).
\tag{4}
$$

零基权重处第二式表示向正值移动的右导数。各发送规则再使用

$$
\begin{array}{ll}
\text{直接 Attention：}&dc_v=p_v^{\mathrm{sel}}d\mu_v+\mu_vdp_v^{\mathrm{sel}},\\
\text{固定总强度：}&dc_v=dp_v^{\mathrm{sel}},\\
\text{总量缩放 Attention：}&dc_v=p_v^{\mathrm{sel}}dB+Bdp_v^{\mathrm{sel}},\quad B=\min(1,M).
\end{array}
\tag{5}
$$

对直接 Attention 的 $a=\mu$，这给出 $\partial c_v/\partial\mu_u=2p_v^{\mathrm{sel}}\mathbf1[v=u]-c_ve^{s_u/\tau}/Z$；$a=w$ 时固定 $w,s$ 则为 $p_v^{\mathrm{sel}}\mathbf1[v=u]$。评分 Jacobian 分别为 $\operatorname{diag}(\mu)J_p/\tau$、$J_p/\tau$、$BJ_p/\tau$。由 $\|J_p\|_2\le1/2$ 得到相应范数界。固定总强度的评分反向为

$$
\frac{\partial\mathcal L}{\partial s_v}
 =\frac{p_v^{\mathrm{sel}}}{\tau}\left(g_v^{\mathcal L}-\sum_up_u^{\mathrm{sel}}g_u^{\mathcal L}\right).
$$

这些局部公式还须沿评分、基权重与增益的真实依赖回传。全零权重处，固定总强度的 $a=\mu$ 不连续；直接 Attention 与总量缩放 Attention 连续但一般不可微。例如直接 Attention 的 $a=\mu$ 分支沿 $\mu=\varepsilon\delta$ 的方向导数为 $\delta_v^2e^{s_v/\tau}/\sum_u\delta_ue^{s_u/\tau}$，一般不关于方向 $\delta$ 线性。

### 1.4 评分与记忆的依赖

固定 keys，沿区域匹配项有

$$
\nabla_{Q_j^{\mathrm{sel}}}\mathcal L=
 \frac{\alpha_j^{\mathrm{sel}}}{\sqrt{d_{\mathrm{sel}}}}
 \sum_v\frac{\partial\mathcal L}{\partial s_v}K_v^{\mathrm{sel}}.
\tag{6}
$$

完整反向还经过 query 汇集、keys、局部评分、记忆读取、写入与消息。正接收但零发送的候选可以通过 query 或未来记忆获得反馈；未执行的 Full 不提供该步替代分支的内容反馈。

所有正温度族都涉及评分相对温度的尺度。低温未饱和区的斜率可含 $1/\tau$，严格饱和区的直接评分导数可以为零。固定温度时，query/key 范数和匹配尺度的变化仍会改变集中程度。这些是导数性质，训练效果的判断见设计备忘。

### 1.5 角色上下界的求解与导数

分配篇 §4.1.5 的可行集非空、紧且凸，$\tau>0$ 时目标严格凹，故控制唯一。定义

$$
\begin{aligned}
c_v(\lambda)&=\operatorname{clip}((t_v-\lambda)/\tau,\underline c_v,\overline c_v),\\
S(\lambda)&=\sum_vc_v(\lambda).
\end{aligned}
$$

区间模式先算 $S(0)$：在 $[L,U]$ 内取 $\lambda=0$；超过 $U$ 时以 $\lambda\ge0$ 解 $S(\lambda)=U$；低于 $L$ 时以 $\lambda\le0$ 解 $S(\lambda)=L$。指定总量直接解 $S(\lambda)=B$，不限制符号。$S$ 连续单调不增，可按断点 $t_v-\tau\overline c_v,t_v-\tau\underline c_v$ 扫描或二分。乘子可不唯一，但控制唯一；总量等于 $\sum\underline c$ 或 $\sum\overline c$ 时直接返回对应边界族。

令 $F,A_-,A_+$ 分别为严格内部、严格下界、严格上界坐标，先消去固定坐标 $\underline c=\overline c$。在分支不变时，$dc_v=d\underline c_v$ 于 $A_-$，$dc_v=d\overline c_v$ 于 $A_+$；内部坐标满足

$$
dc_v=(dt_v-d\lambda-c_vd\tau)/\tau.
$$

总和约束松弛时 $d\lambda=0$。总和固定在当前 $S_*=L,U$ 或 $B$ 且 $|F|>0$ 时，

$$
\begin{aligned}
d\lambda&=\frac{\sum_F(dt_v-c_vd\tau)}{|F|}\\
&\quad+\frac{\tau}{|F|}
 \left(\sum_{A_-}d\underline c_v+\sum_{A_+}d\overline c_v-dS_*\right).
\end{aligned}
$$

固定通过坐标先取 $dc_h=d\mu_h$，其微分加入上式的边界和。再沿角色边界、$L/U$、评分和区域头使用链式法则；$S_*$ 不是无条件常数。上述公式给出光滑分支的方向微分，可转置实现反向。没有内部坐标的开分支，各控制随对应边界变化；等式总量与边界同时自由扰动时须重新判定分支，不能除零。

clip 断点、总量松紧交界、min/max 并列处可能没有经典导数。参考约定为：先消去固定通过坐标；min/max 并列取书写顺序第一分支；$S(0)$ 恰在区间边界先取松弛分支；clip 恰碰端点取边界分支。若等式分支因此没有内部坐标，返回该面上的边界微分，只对保持该面的扰动有效。这是确定的训练约定，不宣称为所有方向的真实导数；任意方向的精确导数须重新求相应活动约束，前向解不受约定影响。

数值核对见[角色分配程序](../../examples/role_bounded_allocation_checks.py)：独立活动集、旧规则退化、零／缺席、全输入可行性和光滑分支有限差分。

### 1.6 角色 Shannon 的求解与导数

令 $t_v=s_v-\eta$。先消去 $\underline c_v=\overline c_v$ 的固定坐标；其余坐标的响应为

$$
c_v(\lambda)=\operatorname{clip}
\left(\exp((t_v-\lambda)/\tau-1),\underline c_v,\overline c_v\right).
$$

总量的松弛、上下界及指定总量判定沿用 §1.5。全下界、全上界的单点情形直接返回边界；其余情形求连续单调的总和方程。零下界没有有限的零响应断点，但目标总量严格大于下界和时存在有限根。实现可从 $\lambda=0$ 向所需方向扩大区间直至夹住根，再二分；指数先在对数域与正边界比较，避免溢出。

在严格内部坐标上令 $a_v=c_v/\tau>0$，有

$$
dc_v=a_v\bigl(dt_v-d\lambda-(1+\log c_v)d\tau\bigr).
$$

边界坐标仍取对应边界的微分。总和松弛时 $d\lambda=0$；总和等于 $S_*=L,U$ 或 $B$ 时，

$$
d\lambda=
\frac{\displaystyle
\sum_F a_v[dt_v-(1+\log c_v)d\tau]
+\sum_{A_-}d\underline c_v+\sum_{A_+}d\overline c_v-dS_*}
{\displaystyle\sum_F a_v}.
$$

固定坐标的微分加入边界和，最后沿角色边界、接收及控制头回传。无内部坐标时按固定面处理，分支交界按 §1.5 的约定声明反向。上述导数使用原控制 $c$；将可行集平移后，不得把 $-\sum c\log c$ 改成平移变量的熵。独立活动集与有限差分核对见[角色分配程序](../../examples/role_bounded_allocation_checks.py)。

## 2. 温度极限与硬选择

### 2.1 一次约束分配

固定有限候选槽和正则形状。设节点上限、总量上下界收敛，各次共同可行集均非空，$\tau_n\downarrow0$；评分有界，并在 $\mu_v^*>0$ 的坐标收敛到 $t_v^*$。若线性问题

$$
\arg\max_{c\in\mathcal F(\mu^*;\underline S^*,\overline S^*)}t^*\cdot c
\tag{7}
$$

有唯一解，[分配公式 2](region-allocation-learning-note.md) 的解收敛到它。零上限处的评分任取有限值。此命题覆盖三个约束候选，证明见附录 A.1。

### 2.2 指定总量的零温分配

分配篇 §4.4.2 的零温函数求解线性问题 $\max\{s\cdot c:0\le c_v\le\mu_v^{\max},\ \sum c_v=B\}$。

交换较低评分节点的发送与较高评分节点的剩余容量，可知该函数返回的向量最大化线性目标。所有有效评分互异足以保证唯一性；更一般地只需可交换的分配边界有严格评分间隔。全零或全部上限的单点情形不需要评分条件。同分固定序给出了确定函数，但线性问题多解时，正则极限未必选择该序对应的顶点。

例如分配篇 §2.5 的 $B=1.4$、有效节点的单位上限和分离评分，使零温函数返回 $(1,0.4,0)$。这个向量也将成为下述正温度运行的比较目标。

**命题 1。** 固定有限正时延图、参数、初态与有限时间范围，记忆满足带权构造 §6.1 的条件，外部输入有界。若这份零温运行每次区域分配的线性最优解唯一，则区域温度共同趋零时，消息投影、有效状态和读出趋向该运行。全部区域取 quad 或固定 $\alpha>1$ 的 ent 时，还存在使完整运行精确相同的共同正温度界。

**证明。** $b^{\mathrm{recv}},U,B$ 连续依赖接收与区域摘要，弱候选满足 $c_v\le\gamma_{\max}w_v\to0$。§2.1 因而验证带权构造命题 3 的局部条件，得到整网数值收敛。固定零温输入时，线性目标的唯一顶点最优性与正则的有界斜率给出正温度精确性，证明见附录 A.4；有限次作用使用带权构造的精确运行推论。$\square$

该比较允许非单位输入和小数发送。它比较固定参数的函数族；固定正温度使用、训练退火与显式零温求值分别绑定，不将 $\tau=0$ 代入正温度响应公式。

### 2.3 二元上限与硬选择

#### 2.3.1 评分条件

节点增益与固定阈值、区域阈值的硬化都使用二元上限，即每个节点上限为 $0$ 或 $1$。取总量下界为 $\min(1,\sum_v\mu_v)$、上界为整数 $k\ge1$，以下评分条件使式 (7) 的唯一解恰为分配篇 §4.4.1 的排序结果：

- 有效候选至多一个，无评分条件。
- $k=1$ 且至少两个有效候选，最高分唯一。
- $k>1$ 且至少两个有效候选，各有效 $t_v\ne0$；正评分数超过 $k$ 时，第 $k$ 名与下一名严格分离；全负时最高分唯一。

这些条件只要求相关选择边界有间隔。已经选中的两个节点同分可以不影响唯一性。

#### 2.3.2 正温度的精确性

固定二元上限与 §2.3.1 的分离评分，将有效候选的调整后评分从高到低记为 $t_{(1)},t_{(2)},\ldots$。至少有两个有效候选时，quad 达到硬向量的充分条件为：

| 情形 | 温度界 |
|---|---|
| $k=1$，或有效评分全负 | $\tau\le t_{(1)}-t_{(2)}$ |
| $k>1$，正评分数介于 $1$ 与 $k$ | $\tau\le\min_{t_v>0}t_v$ |
| 正评分数超过 $k$ | $\tau\le t_{(k)}-t_{(k+1)}$ |

例如 $t=(4,3,2,1),k=1$ 时，温度界为 $1$；$\tau=2$ 给出 $(0.75,0.25,0,0)$，$\tau=1$ 给出 $(1,0,0,0)$。有效候选至多一个时任意正温度均成立。ent 的固定 $\alpha>1$ 也有这样的充分小正温区间；Shannon 和 bern 在正温度保持全部有效分量为正。附录 A 给出响应阈值及证明。

整网的消息、评分和上限会随温度共同变化。§2.4—2.5 将这些局部结论用于完整运行。

### 2.4 区域阈值与单位强度硬选择

本节比较分配篇 §4.1.2 的区域阈值正温度函数与分配篇 §4.4.3 的配对硬函数；两份运行使用同一 Describe、评分和阈值函数。

**命题 2。** 固定有限正时延图、参数、初态与有限切面。各记忆满足带权构造 §6.1 的四项条件，全部外部输入强度为 $1$。若该配对硬运行每次选择满足 §2.3.1 的评分条件，则区域阈值的正温度运行趋向它。quad 与固定 $\alpha>1$ 的 ent 还有充分小正温度下完整记录精确相同的结论。

**证明。** 硬运行每条实际发送均为 $1$，故 $w,\mu^{\max}$ 二元；有效候选非空时 $b^{\mathrm{recv}}=1$。该次可行集正是 §2.3.1 的二元可行集。接收加权摘要使上下文阈值随有效状态和正接收内容连续，弱候选的贡献消失；$c_v\le\gamma_{\max}w_v$ 保证弱发送趋零。因此 §2.1 验证带权构造命题 3 的局部前提。固定硬运行的输入后，§2.3.2 的正温度界仍适用，再用带权构造的精确运行推论。$\square$

这项结论保留同一阈值函数，运行时的阈值可以随输入和历史变化。一般非二元接收上的排序硬函数未必满足 $b^{\mathrm{recv}}$，其分配极限仍须按式 (7) 判断。

### 2.5 节点增益与固定阈值的硬化

固定有限正时延图、有限切面、参数和初态。各记忆模块满足[架构 §6.1](../../constructions/weighted-propagation-learning-note.md#61-比较对象与局部条件)的四项条件。两份运行使用相同的输入、评分、增益、$k_j,\eta_j$、记忆与内容函数；全部外部输入强度为 $1$。

一份在各区域使用分配篇 §4.1.3 的节点增益与固定阈值分配，正则形状固定，正典容量取 $K_j=|\mathcal R_j|$；另一份使用硬选择，容量取 $K_j=k_j$。

**命题 3。** 若硬运行在切面以前的每次区域选择满足 §2.3.1 的评分条件，则各区域温度共同趋零时，约束运行的消息投影、有效状态与 ReadOut 收敛到硬运行。各区域可使用不同的趋零序列及固定正则形状。

**证明。** 硬运行从单位外部输入开始，每条实际发送的强度仍为 $1$：接收强度是非负整数，$\gamma_v\ge1$ 使 $\mu_v$ 为 $0$ 或 $1$，硬选择的正控制遂为 $1$。

若更早消息与有效状态已收敛，局部更新和读取条件使本次正极限接收处的增益、描述、评分收敛，上限也趋向硬运行的二元上限。趋零接收处有 $c_v\le\mu_v\le\gamma_{\max}(r_v^{\mathrm{in}})_+\to0$，评分仍有界。§2.1 因而给出本次控制收敛，包括硬运行的空槽。这验证了[架构命题 3](../../constructions/weighted-propagation-learning-note.md#63-局部分配极限与整网极限)的前提，得到整网结论。$\square$

软运行中的 $\mu_v$ 可以介于零和一之间；它们随上游一起趋向硬运行的端点。固定某些非二元上限只降低温度时，仍使用 §2.6 的局部反例。

**推论 4。** 在上述条件下，若各区域正则为 quad 或固定 $\alpha>1$ 的 ent，则存在 $\tau_*>0$，使全部区域温度满足 $0<\tau_{\mathrm{sel},j}\le\tau_*$ 时，两份运行在切面以前的全部正式作用、原始状态、消息、端口记录及继续状态精确相同。

**证明。** §2.3.2 在每次固定硬输入上给出正温度界。实际选择事件有限，取这些界的最小值，应用架构 §6.3 的精确性推论。$\square$

此界依赖所固定的输入、参数与时间范围。Shannon 与 bern 一般只有数值收敛；训练改变参数后，评分条件与温度界需重新判断。

### 2.6 条件与反例

使用节点增益与固定阈值分配，固定 $\mu=(0.9,0.8),t=(-2,-1),k=1$ 时，线性问题的唯一解是 $(0.2,0.8)$，硬选择给 $(0,0.8)$。这里的上限始终是这两个介于零和一之间的数。

$\mu=(1,1),t=(1,1),k=1$ 时，quad 在每个正温度给出 $(1/2,1/2)$。若分别送到两个单节点区域且增益为 $1$，下游也保持半强度。单位外部输入仍需评分条件才能推出整网软硬相等的极限。

阈值边界也有影响：$\mu=(1,1),k=2,t^\tau=(1,\tau/2)$ 在 $0<\tau<1$ 时给 quad 解 $(1,1/2)$，端点硬函数为 $(1,0)$。

## 3. 发送规则如何满足架构条件

本章的单位强度硬化结论使用各自前提。两种角色分配均未定义配对硬函数；角色保底下的零温解通常仍含小数控制，不能直接套用 §2 的配对硬选择结论。

### 3.1 零接收与正温度连续性

架构的区域条件针对 Read 与 SelStep 的完整复合。先看原 att 评分：两种 query 汇集权重均随接收趋零；零接收候选对 query 无贡献，正极限接收处的评分连续。评分篇 §6 的两种 key 均为连续函数；有界记忆描述、当前内容和有限参数给出有界评分与增益，内容 key 还有该节的统一范数界。因此两种 key 均可用于下述组合条件。对编码评分与 `self_attention`，评分篇 §7.5 用注意力分母的统一正下界消去弱候选的贡献。这里只要求正极限接收候选的评分收敛。编码证据同样由归一化取得以下范数界。

评分篇 §4 的两种区域证据都是连续函数的复合；归一化给出共同界

$$
\|w_vz_v^{\mathrm{reg}}\|\le w_v\sqrt{d_{\mathrm{reg}}}.
$$

因此零接收节点对区域摘要无贡献；接收趋零时，即使该节点的内容或记忆描述没有极限，其证据贡献仍趋零。在正极限接收节点的输入与记忆描述收敛时，区域摘要连续。两个控制头在固定参数、固定有限区域上连续且有界，节点上限、总量边界及指定总量也连续。固定控制直接满足相同条件。然后核对各发送函数，下表各项分别配合其引用处的条件。

| 发送规则 | 零接收条件 | 正温度连续条件 | 零温比较 |
|---|---|---|---|
| 指定总量分配 | 满足 | 满足 | §2.2：自身的唯一线性最优分配 |
| 区域阈值分配 | 满足 | 满足 | §2.4：单位输入的配对硬选择 |
| 节点增益与固定阈值分配 | 满足 | 满足 | §2.5：单位输入的配对硬选择 |
| 角色上下界二次分配 | 满足 | §3.3：满足 | 未定义配对硬选择 |
| 角色上下界 Shannon 分配 | 满足 | §3.4：满足 | 未定义配对硬选择 |
| 直接 Attention，两种基权重 | 满足 | 满足 | 未纳入 |
| 固定总强度 Attention，$a=\mu$ | 满足 | 一般不满足 | 未纳入 |
| 固定总强度 Attention，$a=1$ | 一般不满足 | 一般不满足 | 未纳入 |
| 总量缩放 Attention | 满足 | 满足 | 未纳入 |
| 按比例分配 | 满足 | 满足 | 未纳入 |
| 硬选择 | 满足 | 一般不满足 | 硬端 |

三个约束候选的连续性由附录 A.1 给出：零接收处节点上限趋零，有界评分的影响消失，剩余控制由共同优化问题的连续性确定。三种连续的无求根规则由附录 A.3 给出；硬选择仅在有效候选中排序。由此可分别使用架构的零消息删除和正温度连续性命题。

固定总强度 $a=\mu$ 在单候选 $\mu=\varepsilon>0$ 时始终发送 $1$，到 $\mu=0$ 时发送 $0$。它允许删除精确零候选，但正接收趋零时不连续。向一个候选加入同分零接收候选，$a=\mu$ 的控制由 $(1)$ 变为 $(1,0)$；$a=1$ 则变为 $(1/2,1/2)$。两种函数仍可按架构第 5、7 节组成模型并精确继续。

### 3.2 弱接收的放大

对满足 $c_v\le\mu_v$ 的规则，由增益定义得到

$$
c_v\le\min(1,\gamma_v(r_v^{\mathrm{in}})_+),
\qquad 1\le\gamma_v\le\gamma_{\max}.
$$

在无其他输入、每步只有一条入边的长度 $L$ 路径上，第 $\ell$ 步增益上界记为 $\Gamma_\ell$，则末端强度不超过

$$
r_0^{\mathrm{in}}\prod_{\ell=1}^L\Gamma_\ell.
$$

固定有限路径允许弱信号放大，同时保持 $r_0^{\mathrm{in}}\to0$ 时末端趋零。单候选、每步增益为 $4$ 且发送达到上限时，$0.01$ 可依次变为 $0.04,0.16,0.64,1$。区域竞争可以使实际发送低于上限。

两个区域控制候选使用 $\mu_v^{\max}\le\gamma_{\max}w_v$，同样满足上述有限路径界；实际发送是否达到上限由指定总量或区域阈值与评分共同决定。

### 3.3 角色边界的零接收与连续性

空候选返回空族；全零接收强制 $\underline c=\overline c=0$，加入零接收候选不改变其余控制。固定有限角色参数和正温度，连续的接收、边界及有效评分给出连续分配。

**证明。** 平移 $x=c-\underline c$ 后，可行集为 $0\le x\le\overline c-\underline c$，总量上下界减去 $\sum\underline c$，目标线性系数变为 $t-\tau\underline c$。因此可用附录 A.1 的恢复列证明。弱接收坐标满足 $c\le\overline c\le\mu\le\gamma_{\max}w\to0$，其对 query／证据的贡献也趋零；有界评分下该坐标对其余控制的影响消失。由带权构造的组合条件得到零消息中性与有限时间连续性。$\square$

### 3.4 角色 Shannon 的连续性与正支持

在分配篇 §4.1.5 的全输入可行条件下，角色 Shannon 对连续的接收、角色边界与有效评分连续，并允许增删零接收候选。

**证明。** 平移 $x=c-\underline c$ 只用于构造可行恢复列；上下限及总量相应平移。按附录 A.1 的方法得到收敛的可行列，再移回 $c$。目标中的 Shannon 熵在 $[0,1]$ 连续且有界；参数收敛时可用最优性不等式取极限，严格凹性确定唯一极限解。弱坐标的控制由 $\overline c\le\gamma_{\max}w$ 趋零，有界评分使其线性目标贡献消失。编码自注意力或原 query／证据的弱候选影响分别由评分篇 §7.5 和本篇 §3.1 保证。$\square$

若 $U>\sum\underline c$，每个正上界坐标均存在使其严格为正的可行向量；可从下界向各上界补量，并在需要时达到 $L$。对这些向量取平均得到所有正上界坐标均正的可行向量。若最优控制有可改变的零坐标，朝该向量作小凸组合，其零端熵增益为正的 $\varepsilon|\log\varepsilon|$ 量级，支配其余有限斜率项，产生矛盾。若 $U=\sum\underline c$，唯一可行控制就是下界。指定总量的证明将 $L=U=B$ 代入即可。此论证解释了角色保底耗尽预算时的例外。

## 附录 A：连续性与极限证明

### A.1 约束解的连续性

固定候选槽和正则形状。设 $\mu^{(n)},\underline S_n,\overline S_n$ 收敛，共同可行集均非空，评分一致有界且在正极限上限处收敛。温度趋向正值时，解趋向相应正温度解；温度趋零且式 (7) 唯一时，解趋向该线性最优解。

**证明。** 可行向量均在紧集 $[0,1]^{|C|}$ 中，任何可行收敛列的极限仍可行。反之，对极限可行向量 $d$，先取 $a_v^{(n)}=\min(d_v,\mu_v^{(n)})$。若其和超过 $\overline S_n$，按同一比例缩至该上界；若随后低于 $\underline S_n$，按剩余容量 $\mu_v^{(n)}-a_v^{(n)}$ 的比例补到下界。可行性保证容量足够；两次修改的总量均趋零，且下界不超过上界。因此得到各次可行的 $d^{(n)}\to d$，也覆盖上下界重合。

取 $L$ 为全部评分绝对值的共同上界。零极限上限坐标的线性目标绝对值受 $L\sum_{\mu_v^*=0}\mu_v^{(n)}$ 控制，趋于零。三种正则在 $0\le c\le\mu\le1$ 上联合连续有界；bern 在 $\mu\to0$ 时由 $0\le\mu h_B(c/\mu)\le\mu\log2$ 得到延拓。将最优性不等式与上述可行恢复列比较并取极限，每个聚点都是极限目标的最优解。正温度由严格凹性给出唯一性；零温度使用假设的唯一性。因此整列收敛。$\square$

同理，固定 $\mu,t$ 时将目标除以趋于无穷的温度，紧性与正则严格凹性给出分配篇 §5.6 的高温结论。

**正支持与端点。** 对分配篇 §4.1.1—4.1.3 的三个候选，有正接收时总量下界为正。若可行集强制总量为 $M$，向量只能为 $\mu$；否则可选一个可行的 $T\in(0,M)$，向量 $\widetilde c=T\mu/M$ 在每个有效坐标都严格处于上下限之间。若最优向量有有效零分量，朝 $\widetilde c$ 作足够小凸组合，Shannon 或 bern 的零端熵增益为正的 $\varepsilon|\log\varepsilon|$ 量级，支配其他有限斜率项。bern 在上限也有同样的向内增益。因此 Shannon 全有效分量为正，bern 在可行集非单点时均严格处于上下限之间。空接收返回零。$\square$

### A.2 二元上限与有限温度

**证明 §2.3.1 的硬向量唯一性。** 零上限坐标固定。无有效候选或只有一个时可行集为单点；$k=1$ 时最高分唯一使单位总量集中于它。$k>1$ 且全负时，总和取下限 $1$，再由最高分唯一决定分配。有正评分时，负分量可移向未满的正分量，或在正分量全满后直接删除，从而严格提高目标。正评分数不超过 $k$ 时它们全部取 $1$；超过 $k$ 时严格截断间隔唯一确定前 $k$ 个。$\square$

**证明 §2.3.2。** 有至少两个有效候选时，按表中的条件分支。quad 中，$k=1$ 或全负时取 $\lambda=t_{(2)}$，选全部正评分时取 $\lambda=0$，选前 $k$ 个正评分时取 $\lambda=t_{(k+1)}$。表中温度界使式 (1) 逐坐标为所需的零或一，并满足乘子符号和互补条件。总和上下限同时取等号时，$\lambda$ 可为任意符号。

ent 的 $\alpha>1$ 在单位上限处，响应为 $1$ 和 $0$ 的条件分别是

$$
t_v-\lambda\ge\tau/\alpha,\qquad
t_v-\lambda\le-\tau/[\alpha(\alpha-1)].
$$

在截断边界取 $\lambda=t_{(k+1)}+\tau/[\alpha(\alpha-1)]$，最高分一项的情形用第二名；间隔足够大时可同时满足两界。全负时还需该乘子为负。选全部正评分时取 $\lambda=0$，分别利用正负评分距零的严格间隔。充分小正温度满足这些有限个条件。严格凹性确定同一解。$\square$

### A.3 无求根规则的零边界

固定候选槽、$\tau_n\to\tau_*>0$。设 $w^{(n)},\mu^{(n)}$ 收敛且满足 $w\le\mu\le\gamma_{\max}w$，评分有界并在正极限接收处收敛。直接 Attention 的两种基权重、总量缩放 Attention、按比例分配均连续，并允许增删零接收坐标。

**证明。** 有正极限接收时，[分配公式 5](region-allocation-learning-note.md) 中相应项收敛到正值，零极限项因有界指数趋零，故分母趋正，份额收敛。全部接收趋零时，直接 Attention 用 $c\le\mu$，总量缩放 Attention 用 $\sum c=\min(1,M)$，均得 $c\to0$。按比例规则在 $M>0$ 直接连续，零处仍有 $c\le\mu$。零接收坐标对各分母、总量和发送均无贡献。$\square$

在有正极限接收的情形，总量缩放 Attention 还有 $c_v\to0$ 对应于 $r_v^{\mathrm{in}}\to0$；这是组合消息连续性所需的单候选结论。固定总强度 $a=\mu$ 允许增删精确零接收坐标：它们对分母与发送均无贡献；但分母趋零时一般不连续。固定总强度 $a=1$ 把真实零接收候选计入分母，增删它们一般改变其他份额。两种比较分别对应带权构造的零接收条件和正温度连续条件，具体反例见 §3.1。

正温度连续性不能直接用于温度同时趋零：例如 $\mu=(1,\varepsilon_\tau)$、$s=(0,1)$、$\varepsilon_\tau=e^{-1/(2\tau)}$，总量缩放 Attention 使第二候选份额趋于 $1$，尽管它的接收权重趋零。对这类分配的整网温度极限需另外给出条件；§2.5 的单位输入软硬结论使用约束分配与[分配篇 §4.4.1 的硬选择](region-allocation-learning-note.md#441-按评分选择节点)。

### A.4 指定总量的正温度精确性

固定本次输入和非空可行多面体 $P=\mathcal F(\mu^{\max};B,B)$。若线性目标有唯一最优解 $c^0$，则它是顶点。单点情形直接成立；否则对其他有限个顶点取

$$
\delta=\min_{v\in\operatorname{Vert}(P),\,v\ne c^0}
 \frac{s\cdot(c^0-v)}{\|c^0-v\|_1}>0.
$$

将任意 $c\in P$ 写成顶点的凸组合，得到 $s\cdot(c^0-c)\ge\delta\|c^0-c\|_1$。

quad 与固定 $\alpha>1$ 的 ent 在 $[0,1]^{|C|}$ 上有有界一阶导数，故存在有限 $L_R>0$，使 $|R(c)-R(c^0)|\le L_R\|c-c^0\|_1$。当 $0<\tau<\delta/L_R$ 时，任意 $c\ne c^0$ 都有严格较小的正则目标，故正温度解精确为 $c^0$。

Shannon 与 bern 在端点的斜率无界，不能使用这个证明。它们在非单点可行集上的正支持也说明，含零分量的线性最优解通常只能在零温极限达到。$\square$

## 附录 S：配置、求解与边界反向

### S.1 配置名称

selection_mode 指定完整发送函数及其求值方式。正温度函数与配对函数分别绑定：

| 函数 | 配置值 | 定义 | 正典容量 $K_j$ |
|---|---|---|---|
| 指定总量分配 | regional_total | 分配篇 §2.2—2.4；其他正则见分配篇 §4.1.1 | $\lvert\mathcal R_j\rvert$ |
| 指定总量的零温分配 | regional_total_zero | 分配篇 §4.4.2 的排序填入 | $\lvert\mathcal R_j\rvert$ |
| 区域阈值分配 | regional_threshold | 分配篇 §4.1.2 | $\lvert\mathcal R_j\rvert$ |
| 区域阈值的配对硬选择 | regional_threshold_hard | 分配篇 §4.4.3，保留区域阈值函数 | $k_j$ |
| 节点增益与固定阈值分配 | constrained | 分配篇 §4.1.3 | $\lvert\mathcal R_j\rvert$ |
| 角色上下界二次分配 | role_bounded_quad | 分配篇 §4.1.5；配置边界见 S.4 | $\lvert\mathcal R_j\rvert$ |
| 角色上下界 Shannon 分配 | role_bounded_shannon | 分配篇 §4.1.6；配置边界见 S.4 | $\lvert\mathcal R_j\rvert$ |
| 节点增益与固定阈值的硬选择 | hard_selection | 分配篇 §4.4.3，保留节点增益与固定阈值 | $k_j$ |
| 直接 Attention | direct_attention | [分配公式 6](region-allocation-learning-note.md) | $\lvert\mathcal R_j\rvert$ |
| 固定总强度 Attention | unit_attention | [分配公式 7](region-allocation-learning-note.md) | $\lvert\mathcal R_j\rvert$ |
| 总量缩放 Attention | pooled_attention | [分配公式 8](region-allocation-learning-note.md) | $\lvert\mathcal R_j\rvert$ |
| 按比例分配 | proportional | [分配公式 9](region-allocation-learning-note.md) | $\lvert\mathcal R_j\rvert$ |

regional_total 与 regional_total_zero 保留同一 Describe、评分和总量头；regional_threshold 与 regional_threshold_hard 保留同一 Describe、评分和阈值头。两组使用分配篇 §2.3、评分篇 §6.3 的区域控制描述。constrained 与 hard_selection 使用分配篇 §4.1.3 的节点增益描述。两种 role_bounded 配置使用分配篇 §4.1.5 的角色描述。选择 encoded 时，上述描述统一按评分篇 §7.4 替换并补全所需字段。下表中“指定总量”“区域阈值”的描述与控制参数同时适用于各自的配对函数；角色候选的固定取值和扩展字段集中于 S.4。

其余配置对应已定义的参数与函数选择：

| 名称 | 取值与含义 |
|---|---|
| local_score | cat、match，[评分公式 1](region-scoring-learning-note.md)、[评分公式 3](region-scoring-learning-note.md)；encoded 见评分篇 §7.1 |
| region_score | cat／match 配 ind、att，沿用各发送规则的描述；encoded 配 ind、self_attention，使用评分篇 §7.4 的编码描述及所需扩展 |
| region_key | att 使用 content_stats／content，分别对应评分篇 §6.2 的记忆与统计 key、内容 key；默认 content_stats |
| send_gain | fixed、context，[分配公式 3](region-allocation-learning-note.md)、[分配公式 4](region-allocation-learning-note.md)，用于节点增益描述；角色候选固定 fixed；区域控制描述不使用 |
| gamma_max | 有限最大倍率；指定总量与区域阈值直接使用 $\mu_v^{\max}=\min(1,\gamma_{\max}w_v)$ |
| query_weight | 节点增益描述的 att mu／received 分别使用 $\mu_v,w_v$，默认 mu；区域控制及角色候选的 att 固定 received |
| allocation_base | direct_attention 使用 mu 或 received，默认 mu；unit_attention 使用 uniform 或 mu，默认 uniform；pooled_attention 固定 mu |
| regularizer、ent_alpha | regional_total、regional_threshold、constrained 的 quad／bern／ent；ent 另指定固定 $\alpha\in[1,2]$ |
| allocation_temperature | 上述三个正温度函数、两种角色分配及 Attention 份额候选的正温度，与正典描述模式 $\tau_j$ 分别命名 |
| k | 三个约束候选、两种角色分配、regional_total_zero、proportional 的总发送强度上限；regional_threshold_hard、hard_selection 的激活数量上限 |
| eta | constrained、两种角色分配、hard_selection 的固定阈值；区域阈值在 fixed 控制时使用 |
| region_control_mode | 指定总量、区域阈值的 fixed／context，分别见分配篇 §2.2、§4.1.2；角色 fraction 模式见 S.4 |
| region_evidence | context 控制下的 cat／grouped，评分篇 §4，默认 cat；encoded 评分另可选 encoded，复用评分篇 §7.4 的编码 |
| region_control_width | $d_{\mathrm{reg}}$，指定总量、区域阈值及角色 fraction/context 的描述证据宽度 |
| total_fraction | 指定总量及角色 fraction 在 fixed 控制时的比例；context 由区域头给出比例 |
| alpha_loc、alpha_sel | att 的局部评分与区域匹配尺度；content key 配非零 alpha_loc 时保留已有局部评分通路 |

分配篇 §4.1.1—4.1.3 的三个正温度约束候选都允许持续稠密和可精确稀疏的正则。`region_control_mode=context` 时，`region_evidence=cat` 给定拼接证据投影；grouped 给定[评分公式 2](region-scoring-learning-note.md) 中 $h=\mathrm{reg}$、$g\in\{\mathrm{cur},\mathrm{mem},\mathrm{stat}\}$ 的编码参数及评分篇 §4 的组合矩阵与偏置，编码使用 $d_r,d_{\mathrm{sel}}$，输出宽度为 $d_{\mathrm{reg}}$。两种构造都另给同型区域头的全部参数。`local_score=match` 与 `region_evidence=grouped` 的编码参数默认独立，共享关系须显式绑定。

fixed 返回零证据，只使用指定的 eta 或 total_fraction，region_evidence 不参与求值。指定总量、区域阈值及各自配对函数均不使用 send_gain 或 allocation_base；指定总量不叠加 eta。除 S.4 的角色指定总量扩展外，其他发送函数不使用 region_evidence。direct_attention、unit_attention、pooled_attention 均不使用 k、eta 或 regularizer。

`region_key` 仅用于 att。`content_stats` 给定 $W_v^{\mathrm{mem}},b_v^{\mathrm{mem}}$；content 给定[评分公式 2](region-scoring-learning-note.md) 中 $h=\mathrm{key}$、$g=\mathrm{mem}$ 的两个矩阵与两个偏置，输入宽度为 $2d_s$，中间宽度为 $d_r$，输出宽度为 $d_{\mathrm{sel}}$。两者均使用相同的当前内容投影与区域 query，描述元组形状保持。key 编码与局部评分、区域证据的参数默认独立；同形共享须显式声明。ind 不读取 `region_key`。

regional_total_zero、regional_threshold_hard、hard_selection 直接计算各自的排序规则，不使用 allocation_temperature、regularizer 或 ent_alpha。配置检查须识别不适用的字段；显式选择配对函数时移除这些求解参数，正温度函数的温度仍要求严格为正。

regional_total_zero 精确保持 $B$，可有小数发送，激活数一般可超过 $k_j$。两种 hard 配置对所有输入均限制至多 $k_j$ 个激活；它们与正温度函数的收敛关系分别使用 §2.4、§2.5 的单位输入及评分条件。配置切换选择了另一份运行函数，各自从初态产生状态；保留旧缓存后切换的结果另行比较。

### S.2 标量求解与隐式反向

按 §1.1 排除全零与全上限情形后，需要求根的目标总和记为 $T$，有 $0<T<M$；它可以来自区间边界或指定总量 $B$。令 $q=T/M\in(0,1)$，对有效候选定义逆响应点 $x_v^{\mathrm{bracket}}$，使 $g(x_v^{\mathrm{bracket}},\mu_v;\tau)=q\mu_v$：

| 正则 | $x_v^{\mathrm{bracket}}$ |
|---|---|
| quad | $\tau q\mu_v$ |
| bern | $\tau\log(q/(1-q))$ |
| Shannon | $\tau[1+\log(q\mu_v)]$ |
| ent，$\alpha>1$ | $\tau[(q\mu_v)^{\alpha-1}-1/\alpha]/(\alpha-1)$ |

令 $\lambda_{\mathrm{lo}}=\min_v(t_v-x_v^{\mathrm{bracket}})$、$\lambda_{\mathrm{hi}}=\max_v(t_v-x_v^{\mathrm{bracket}})$。单调性给出 $S(\lambda_{\mathrm{lo}})\ge T\ge S(\lambda_{\mathrm{hi}})$。二分维持此区间；Newton 候选步为 $\lambda+(S(\lambda)-T)/\sum_va_v^{\mathrm{resp}}$，其中导数在本轮的 $t_v-\lambda$ 处求值，仅在斜率非零且候选步落入保留区间时使用。上下界不同且某一边起作用时可与对应半轴相交；指定总量不限制乘子符号。

每轮工作量为 $O(|C|)$。初始区间宽度 $D$ 到精度 $\varepsilon_\lambda$ 所需轮数为 $O(\max(1,\log_2(D/\varepsilon_\lambda)))$；同宽零区间直接求值。终止同时检查坐标误差、可行性及最优性残差，低温时相同乘子误差可造成更大坐标误差。quad 可排序 $t_v-\tau\mu_v,t_v$ 后扫描断点，工作量 $O(|C|\log|C|)$；ent 的 $\alpha=2$ 先按[分配公式 11](region-allocation-learning-note.md) 移位。

反向使用 §1.2 的最优解映射导数，在求得的最优乘子处取 $x_v^{\mathrm{resp}}=t_v-\lambda$，保存分配、分支及响应统计，工作量 $O(|C|)$。对有限次迭代自动求导定义了另一种反向目标。单点可行集、精确断点、总和约束松紧交界、上下界重合和增益截断均需声明边界约定。若训练温度，在光滑分支上固定 $x,\mu$ 时有 $\partial g/\partial\tau=-a_v^{\mathrm{resp}}x_v^{\mathrm{resp}}/\tau$，再按总和约束修正；两个区域控制头不直接使用温度。可训练 $\alpha$ 的反向须另行定义。

### S.3 稳定求值与支持

[分配公式 5](region-allocation-learning-note.md) 在正基权重上计算 $s_v/\tau+\log a_v$，减去最大值后 softmax；全零权重直接返回零。uniform 的候选掩码按输入存在性确定。总量缩放 Attention 与直接 Attention 按自己的公式外乘，正分量支持按精确数学函数确定。

指数响应先在对数域与上限比较；达到上限时直接返回原上限。sigmoid 采用稳定形式；ent 在 $\alpha$ 接近 $1$ 时使用 log1p／expm1 形式。数学零、浮点下溢零与人为裁剪零分别记录。

Attention 规则的 $Z>0$ 边界按式 (4) 核对右导数。全零分支一般没有通常 Jacobian；实现可声明返回零反向，须与方向导数分别记录。跳过 Full 与求出内容再乘零的边界反向也需按所选目标比较。具体核对项见[实现对应](../../reference/weighted-message-implementation-checks.md)。

### S.4 角色分配的配置与边界

selection_mode=role_bounded_quad／role_bounded_shannon 分别选择分配篇 §4.1.5／分配篇 §4.1.6，allocation_temperature=$\tau>0$，read_mode=+／-／0；local_score 与 region_score 复用分配篇 §3。角色是固定节点配置，描述上下界须等于该角色函数在本次 $\mu$ 的值。

| 字段 | 角色候选的绑定 |
|---|---|
| bound_role | ordinary／pass／floor_cap，分别为普通边界、固定通过、有限保底 |
| beta、alpha | 仅 floor_cap 使用；pass 不读取这两个参数；须满足全输入可行条件 |
| total_mode | 默认 interval；fraction 采用 $B=L+\xi(U-L)$ |
| lower_base | 默认 mu，即 $b=\min(1,\sum\mu)$；received 取 $b=\min(1,\sum w)$ |
| send_gain、eta、query_weight | 固定 send_gain=fixed；原 att 固定 query_weight=received，self_attention 直接使用 $w$，不读取该字段；eta 为固定实数，默认 $0$ |
| total_fraction、region_control_mode | fraction 模式取固定比例，或 context 头计算比例；默认 fixed |
| region_evidence、region_control_width | fraction/context 使用评分篇 §4 或评分篇 §7.4 的证据和宽度，向描述加入该证据向量 |

两个配置名各自确定正则，不使用 ent_alpha 或 regularizer，也没有自动配对的角色硬选择。正典容量始终取全区节点数，$k$ 仍是强度预算。求解及边界反向分别按 §1.5、§1.6，单点／空集等情形优先直接返回。旧默认 lower_base=mu 保留其配置含义；采用 received 时须显式绑定。

### S.5 编码与区域自注意力

`local_score=encoded` 选择评分篇 §7.1，给定 `descriptor_width`=$d_z$ 及节点编码矩阵、偏置、读出向量和标量偏置。`region_score=ind` 直接用该分数；`region_score=self_attention` 另给 `region_attention_heads`=$H_R$、`region_attention_head_dim`=$d_h^R$、`region_ffn_width`=$d_{\mathrm{rf}}$ 及评分篇 §7.2—7.3 的全部区域参数。四个投影分别是一份数学矩阵，分头不新增参数；只有一层区域块，无 dropout 或持久缓存。三种归一化均使用带权构造的固定 $\epsilon$。

这组编码描述不使用旧 att 的 region_key、query_weight、alpha_loc、alpha_sel；旧 cat／match 与 att 的含义保持。region_evidence=encoded 只适用于编码评分和 context 控制，另给证据投影，使用原区域头；fixed 不配置证据或头。描述在所选 Read 快照上计算，全部候选保留 Upd。

返回控制之后，Full 仍只使用带权构造规定的参数。数值实现按完整候选集屏蔽零权重，以稳定 softmax 求读取，不用正 epsilon 替换零。评分网络的通常反向通过全部正接收描述；分配求解器再按对应正则的分支导数回传。区域参数按实际区域或显式共享组计一次，工作量按每次有效候选数计。
