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

# 从节点描述到区域评分

把[四节点图上的评分](../../constructions/building-a-network-learning-note.md#32-想根据其他候选改分)换成向量函数。只看当前节点就能完成的部分可以放在 Read 中。要用同伴的输入，就把所需字段放进报告，等 SelStep 收齐后再算。即使各节点只交给区域一个分数，分配得到的控制也可能依赖其他候选。

先分清三种可见范围。独立评分在本地给出最终分数。共同查询先把各人的报告汇成一个查询，再逐人匹配。候选自注意力让每个人使用自己的查询读取全组。后两种也只接触报告，不能直接读取其他节点的状态。

下文具体实现[带权构造 §3.2](../../constructions/weighted-propagation-learning-note.md#32-从状态取得记忆描述)的描述部件。它提供当前内容特征 $p_v(u)$、短长记忆 $M_{v,\mathrm{short}},M_{v,\mathrm{long}}$ 和统计量 $W_{v,\mathrm{short}},W_{v,\mathrm{long}}$。聚合提供强度 $r_v^{\mathrm{in}}$ 与内容 $u_v$，记 $w_v=\min(1,(r_v^{\mathrm{in}})_+)$。候选集合 $C$ 由同刻实际到达确定。只收到入口向量的支路若要用这些公式，须逐项绑定所需输入。每个节点在本次选定的状态和当前 $\theta,u$ 上计算。写单个节点时省略接收及记忆量的下标，矩阵、偏置和尺度均为有限参数。

## 1. 拼接评分

局部评分需要把当前内容、记忆及接收统计变为一个实数。拼接评分（cat）先把这些信息放入同一向量，并加入当前特征与记忆的逐分量乘积：

$$
\begin{aligned}
f_v=\big[&\mathcal N_d(u);\log(1+(r^{\mathrm{in}})_+);M_{\mathrm{short}};M_{\mathrm{long}};
 \log(1+W_{\mathrm{short}});\log(1+W_{\mathrm{long}});\\
 &p_v(u)\odot M_{\mathrm{short}};p_v(u)\odot M_{\mathrm{long}}\big].
\end{aligned}
$$

$f_v$ 的宽度为 $d+4d_s+3$。两个乘积提供当前内容与记忆的交互，其余分量保留内容和接收统计。

取正整数隐藏宽度 $d_r$、$W_v^r\in\mathbb R^{d_r\times(d+4d_s+3)}$、$b_v^r,a_v^{\mathrm{cat}}\in\mathbb R^{d_r}$ 和标量 $b_v$，定义

$$
s_v^{\mathrm{cat}}=b_v+(a_v^{\mathrm{cat}})^\top\operatorname{SiLU}(W_v^r f_v+b_v^r).
\tag{1}
$$

取 $d=d_s=d_r=1$、$\epsilon=1$，$W_v^r$ 只读第一项，系数为一。令 $b_v^r=0$、$a_v^{\mathrm{cat}}=1$，三个节点的 $b_v$ 分别取 $2,1,100$。将三个内容 $1,-1,0$ 代入，得到

$$
\begin{aligned}
s_a^{\mathrm{cat}}&=2+\operatorname{SiLU}(1/\sqrt 2),\\
s_b^{\mathrm{cat}}&=1+\operatorname{SiLU}(-1/\sqrt 2),\\
s_c^{\mathrm{cat}}&=100.
\end{aligned}
$$

把 $a$ 的内容改成零，第一项评分回到 $2$，另外两项不动。若想让三个分数都与内容无关，可以将输出权重 $a_v^{\mathrm{cat}}$ 置零、偏置 $b_v$ 取为 $2,1,100$，就得到分配篇 §2.5 使用的三个常值评分；任意相容记忆均可接入该例。

## 2. 分组匹配评分

分组匹配评分（match）先分别编码当前内容、记忆和统计，再将内容与记忆的匹配加入评分。为此定义三组输入：

$$
\begin{aligned}
z^{\mathrm{cur}}&=\mathcal N_d(u),\\
z^{\mathrm{mem}}&=[M_{\mathrm{short}};M_{\mathrm{long}}],\\
z^{\mathrm{stat}}&=[\log(1+(r^{\mathrm{in}})_+);\log(1+W_{\mathrm{short}});\log(1+W_{\mathrm{long}})].
\end{aligned}
$$

令组别 $g\in\{\mathrm{cur},\mathrm{mem},\mathrm{stat}\}$ 的输入宽度分别为 $d_{\mathrm{cur}}=d$、$d_{\mathrm{mem}}=2d_s$、$d_{\mathrm{stat}}=3$。取正整数匹配宽度 $d_{\mathrm{sel}}$。下面的编码也可用于其他部件，用标记 $h$ 区分各自参数。对实际使用的组别，取$B_v^{h,g}\in\mathbb R^{d_r\times d_g}$、$C_v^{h,g}\in\mathbb R^{d_{\mathrm{sel}}\times d_r}$、$b_v^{h,g}\in\mathbb R^{d_r}$、$a_v^{h,g}\in\mathbb R^{d_{\mathrm{sel}}}$，定义

$$
E_v^{h,g}(z)=\mathcal N_{d_{\mathrm{sel}}}
\left(C_v^{h,g}\operatorname{SiLU}(B_v^{h,g}z+b_v^{h,g})+a_v^{h,g}\right).
\tag{2}
$$

各组输出连续且范数不超过 $\sqrt{d_{\mathrm{sel}}}$。在式 (2) 中取 $h=\mathrm{score}$、$g\in\{\mathrm{cur},\mathrm{mem},\mathrm{stat}\}$。再取隐藏宽度为 $d_r$ 的门控残差参数，以及非负尺度 $\alpha_v^{\mathrm{match}},\alpha_v^{\mathrm{res}}$，定义

$$
\begin{aligned}
x_v&=E_v^{\mathrm{score,cur}}(z^{\mathrm{cur}}),\quad
 e_v=E_v^{\mathrm{score,mem}}(z^{\mathrm{mem}}),\\
z_v&=E_v^{\mathrm{score,stat}}(z^{\mathrm{stat}}),\quad
 f_v^{\mathrm{match}}=[x_v;e_v;z_v],\\
F_v^{\mathrm{match}}(f)&=(w_v^{\mathrm{match}})^\top
 \big[\operatorname{SiLU}(W_v^{\mathrm{match,gate}}f+b_v^{\mathrm{match,gate}})\\
 &\qquad{}\odot(W_v^{\mathrm{match,up}}f+b_v^{\mathrm{match,up}})\big],\\
s_v^{\mathrm{match}}&=b_v^{\mathrm{match}}+
 \alpha_v^{\mathrm{match}}x_v^\top e_v/\sqrt{d_{\mathrm{sel}}}
 +\alpha_v^{\mathrm{res}}F_v^{\mathrm{match}}(f_v^{\mathrm{match}}).
\end{aligned}
\tag{3}
$$

## 3. 所选局部评分

选定拼接或分组匹配构造作为分配篇 §2.3 的 $\operatorname{Score}_v$ 后，本节点的局部评分为

$$
s_v^{\mathrm{loc}}=
\begin{cases}
s_v^{\mathrm{cat}},&\text{选择拼接评分},\\
s_v^{\mathrm{match}},&\text{选择分组匹配评分}.
\end{cases}
$$

两种函数的参数默认按节点独立，允许显式共享同形参数。给定当前特征与记忆描述后，式 (1)、式 (3) 均连续依赖于所用的数值输入。

拼接评分将内容、统计量及当前内容与记忆的逐分量乘积一起送入非线性变换。分组匹配评分先分别编码内容、记忆和统计量，再将内容与记忆的内积同门控残差相加。两者均提供当前内容与记忆的交互，区别在于如何组织这些交互。所选 $s_v^{\mathrm{loc}}$ 写入节点描述；采用独立评分时，区域直接使用这个实数。

## 4. 区域证据

下面实现分配篇 §2.2 的节点函数 $\Phi_v$，将当前接收、当前特征与记忆描述变为 $d_{\mathrm{reg}}$ 维区域证据。上下文控制可选择以下一种构造。

### 4.1 候选构造

#### 拼接区域证据（cat）

使用 §1 的拼接特征，取投影矩阵与偏置，定义

$$
z_v^{\mathrm{reg,cat}}=\mathcal N_{d_{\mathrm{reg}}}
 (W_v^{\mathrm{reg}}f_v+b_v^{\mathrm{reg}}),
\qquad
W_v^{\mathrm{reg}}\in\mathbb R^{d_{\mathrm{reg}}\times(d+4d_s+3)},
\quad b_v^{\mathrm{reg}}\in\mathbb R^{d_{\mathrm{reg}}}.
$$

#### 分组区域证据（grouped）

在式 (2) 中取 $h=\mathrm{reg}$、$g\in\{\mathrm{cur},\mathrm{mem},\mathrm{stat}\}$，使用独立参数，得到当前内容、记忆和统计的表示：

$$
x_v^{\mathrm{reg}}=E_v^{\mathrm{reg,cur}}(z^{\mathrm{cur}}),\quad
e_v^{\mathrm{reg}}=E_v^{\mathrm{reg,mem}}(z^{\mathrm{mem}}),\quad
\ell_v^{\mathrm{reg}}=E_v^{\mathrm{reg,stat}}(z^{\mathrm{stat}}).
$$

取四个矩阵 $A_v^{\mathrm{reg,cur}},A_v^{\mathrm{reg,mem}},A_v^{\mathrm{reg,stat}},A_v^{\mathrm{reg,int}}\in\mathbb R^{d_{\mathrm{reg}}\times d_{\mathrm{sel}}}$ 与 $b_v^{\mathrm{reg,grouped}}\in\mathbb R^{d_{\mathrm{reg}}}$，定义

$$
\begin{aligned}
z_v^{\mathrm{reg,grouped}}=\mathcal N_{d_{\mathrm{reg}}}\big(&
A_v^{\mathrm{reg,cur}}x_v^{\mathrm{reg}}
+A_v^{\mathrm{reg,mem}}e_v^{\mathrm{reg}}
+A_v^{\mathrm{reg,stat}}\ell_v^{\mathrm{reg}}\\
&+A_v^{\mathrm{reg,int}}(x_v^{\mathrm{reg}}\odot e_v^{\mathrm{reg}})
+b_v^{\mathrm{reg,grouped}}\big).
\end{aligned}
$$

### 4.2 所选证据

固定控制直接使用给定的比例，无需节点证据；上下文控制使用所选向量：

$$
z_v^{\mathrm{reg}}=
\begin{cases}
0,&\text{固定控制},\\
z_v^{\mathrm{reg,cat}},&\text{上下文控制，选择拼接区域证据},\\
z_v^{\mathrm{reg,grouped}},&\text{上下文控制，选择分组区域证据}.
\end{cases}
$$

两种上下文构造分别给出函数 $\Phi_v$：拼接构造直接投影已有特征；分组构造先独立编码，再组合各组与匹配乘积。两者均保留内容、统计及内容与记忆的交互，连续且满足 $\|z_v^{\mathrm{reg}}\|\le\sqrt{d_{\mathrm{reg}}}$。分配篇 §2.2 按接收量汇集所得向量并计算总量。

局部评分与证据独立选择，例如 match 评分可配拼接证据。二者的参数默认独立，共享同形参数时显式声明。所选证据与评分一起完成分配篇 §2.3 的四元组。

分配篇 §2.5 的证据可由拼接构造产生。取 $d=d_{\mathrm{reg}}=1$、归一化常数 $\epsilon=1$，令偏置为零，投影只读取 $f_v$ 的第一分量 $\mathcal N_1(u_v)$，其系数分别为 $-\sqrt{2/3},\sqrt{2/3},0$。于是

$$
\begin{aligned}
z_a^{\mathrm{reg}}&=\mathcal N_1(-\sqrt{2/3}\,\mathcal N_1(1))=-1/2,\\
z_b^{\mathrm{reg}}&=\mathcal N_1(\sqrt{2/3}\,\mathcal N_1(-1))=-1/2,\\
z_c^{\mathrm{reg}}&=0.
\end{aligned}
$$

将前两个投影系数置零或反号，即得到该节表中的另两组证据；评分参数保持。

## 5. 区域头函数

下面实现分配篇 §2.2 的区域头 $H_j$。取 $W_j^H\in\mathbb R^{d_r\times(d_{\mathrm{reg}}+2)}$、 $a_j^H,b_j^{H,h}\in\mathbb R^{d_r}$ 和标量 $b_j^{H,\mathrm{out}}$，定义

$$
H_j(f)=b_j^{H,\mathrm{out}}+
 (a_j^H)^\top\operatorname{SiLU}(W_j^H f+b_j^{H,h}).
$$

它连续依赖输入，参数与评分参数分别给定，不使用选择温度，也不增加持久状态。将它代入分配篇 §2.2 的 $\xi_j=\sigma(H_j(f_j^{\mathrm{reg}}))$，便补全了上下文控制。

分配篇 §2.5 的线性头只需两个隐藏单元。取 $d_r=2$、两个偏置均为零，并令

$$
W_j^H=
\begin{pmatrix}
2\log(3/2)&0&0\\
-2\log(3/2)&0&0
\end{pmatrix},\qquad
a_j^H=\begin{pmatrix}1\\-1\end{pmatrix}.
$$

由 $\operatorname{SiLU}(x)-\operatorname{SiLU}(-x)=x$，得到 $H_j(f)=2\log(3/2)f_1$。配合上一节的证据参数，就得到分配篇 §2.5 中从当前内容到发送总量的完整计算。

## 6. 区域 Attention 评分

独立评分直接使用各节点给出的 $s_v^{\mathrm{loc}}$。若希望每个节点评分还依赖区域共同收到的内容，可以汇集当前内容形成一个 query，再与各节点的记忆 key 匹配。这定义区域 Attention 评分（att）；总量计算保持分配篇 §2.2 的规则。

### 6.1 当前内容投影

两种 key 共用相同的 query 输入构造。取 $W_v^{\mathrm{loc}}\in\mathbb R^{d_{\mathrm{sel}}\times d}$、$b_v^{\mathrm{loc}}\in\mathbb R^{d_{\mathrm{sel}}}$，定义

$$
x_v^{\mathrm{sel}}=W_v^{\mathrm{loc}}\mathcal N_d(u_v)+b_v^{\mathrm{loc}}.
$$

### 6.2 记忆 key

记忆 key 向共同 query 提供本节点参与匹配的信息。记忆与统计 key 使用 Mem 的全部四项；内容 key 编码两个记忆向量，写入统计仍可由已有局部评分使用。两者都返回 $d_{\mathrm{sel}}$ 维向量。

使用 §2 的记忆向量 $z^{\mathrm{mem}}$。记忆与统计 key 取 $W_v^{\mathrm{mem}}\in\mathbb R^{d_{\mathrm{sel}}\times(2d_s+2)}$、$b_v^{\mathrm{mem}}\in\mathbb R^{d_{\mathrm{sel}}}$；内容 key 在式 (2) 中取 $h=\mathrm{key}$、$g=\mathrm{mem}$，使用独立参数得到 $E_v^{\mathrm{key,mem}}$。选定构造后，

$$
K_v^{\mathrm{sel}}=
\begin{cases}
W_v^{\mathrm{mem}}
 [z^{\mathrm{mem}};\log(1+W_{\mathrm{short}});\log(1+W_{\mathrm{long}})]
 +b_v^{\mathrm{mem}},
 &\text{记忆与统计 key},\\
E_v^{\mathrm{key,mem}}(z^{\mathrm{mem}}),
 &\text{内容 key}.
\end{cases}
\tag{4}
$$

两种 key 均连续依赖其数值输入；内容 key 另满足 $\|K_v^{\mathrm{sel}}\|\le\sqrt{d_{\mathrm{sel}}}$。固定两个记忆向量时，内容 key 对 $W_{v,\mathrm{short}},W_{v,\mathrm{long}}$ 无直接依赖。编码含偏置，零记忆向量不强制得到零 key。

Mem 的读取方式决定记忆向量本身的依赖：KV 的 qry、循环记忆的 state 已使用当前内容查询记忆；Read$^+$ 还可能把当前接收纳入所读状态。这里的 key 使用该次 Mem 返回值，计算复用须保留这组输入和状态快照。

### 6.3 扩展节点描述

为把两个匹配向量传给区域，定义

$$
\begin{aligned}
D_v^{\mathrm{reg,att}}=\{(w,\mu,x,K,s,z):{}&
 (w,\mu,s,z)\in D_v^{\mathrm{reg,ind}},\\
 &x,K\in\mathbb R^{d_{\mathrm{sel}}}\}.
\end{aligned}
$$

此时 Describe 返回

$$
d_v=(w_v,\mu_v^{\max},x_v^{\mathrm{sel}},K_v^{\mathrm{sel}},
 s_v^{\mathrm{loc}},z_v^{\mathrm{reg}}).
$$

局部评分、记忆 key 与区域证据分别选择；各自参数默认独立，共享同形参数时显式声明。区域收到这些向量后，计算共同 query 与最终评分。

### 6.4 query 与最终评分

记汇集权重为 $q_v^{\mathrm{wt}}$，在当前描述中取 $q_v^{\mathrm{wt}}=w_v$。

区域从完整候选集形成一个 query。取 $W_j^{\mathrm{in}},W_j^{\mathrm{out}}\in\mathbb R^{d_{\mathrm{sel}}\times d_{\mathrm{sel}}}$、$b_j^{\mathrm{in}},b_j^{\mathrm{out}}\in\mathbb R^{d_{\mathrm{sel}}}$ 和非负尺度 $\alpha_j^{\mathrm{loc}},\alpha_j^{\mathrm{sel}}$，定义

$$
\begin{aligned}
\bar x_j&=\frac{\sum_{v\in C}q_v^{\mathrm{wt}}x_v^{\mathrm{sel}}}
 {\max(1,\sum_{v\in C}q_v^{\mathrm{wt}})},\\
Q_j^{\mathrm{sel}}&=\psi_j(\bar x_j),\quad
 \psi_j(x)=W_j^{\mathrm{out}}\operatorname{SiLU}(W_j^{\mathrm{in}}x+b_j^{\mathrm{in}})+b_j^{\mathrm{out}},\\
s_v&=\alpha_j^{\mathrm{loc}}s_v^{\mathrm{loc}}+
 \alpha_j^{\mathrm{sel}}(Q_j^{\mathrm{sel}})^\top K_v^{\mathrm{sel}}/\sqrt{d_{\mathrm{sel}}}.
\end{aligned}
\tag{5}
$$

取 $(\alpha_j^{\mathrm{loc}},\alpha_j^{\mathrm{sel}})=(1,0)$ 恢复独立评分的数值。汇集权重 $w_v$ 使零接收候选对 query 无影响，弱候选的影响趋零。

内容 key 配合非零 $\alpha_j^{\mathrm{loc}}$ 时，两个记忆向量参与共同 query 的匹配，当前接收与写入统计仍可经局部评分影响 $s_v$。取 $\alpha_j^{\mathrm{loc}}=0$ 会关闭局部评分项；在固定 $Q_j^{\mathrm{sel}}$ 与两个记忆向量时，显式写入统计对 $s_v$ 无影响。完整模型仍保留记忆读取、query 权重、发送上限与区域控制各自的统计依赖。

对内容 key，由 §6 的范数界和 Cauchy–Schwarz 不等式，

$$
\left|\frac{(Q_j^{\mathrm{sel}})^\top K_v^{\mathrm{sel}}}
 {\sqrt{d_{\mathrm{sel}}}}\right|\le\|Q_j^{\mathrm{sel}}\|.
$$

该匹配项的幅度还随 query 及 $\alpha_j^{\mathrm{sel}}$ 变化；区域 query 沿用本节的共同函数。

区域 query 的汇集量由本节直接定义；更换记忆模块不会隐式改变它。

本节的 Attention 产生区域评分。得到的 $s_v$ 可直接替换分配篇 §2.4 中的评分，$B$ 与节点上限保持原定义。记忆模块中的 Attention 用于读取历史，与本节的区域匹配分别选择。

## 7. 共同编码与候选自注意力

一个节点可以先把当前接收和记忆编码为向量，再从这个向量计算局部分数，并让区域比较各节点的描述。这样各用途复用一次节点编码。以下构造使用 §1 的特征 $f_v\in\mathbb R^{d+4d_s+3}$；其中保留当前内容、记忆、统计及当前特征与记忆的逐分量乘积。

### 7.1 节点编码与局部读出

取正整数描述宽度 $d_z$、有限参数

$$
W_v^E\in\mathbb R^{d_z\times(d+4d_s+3)},\qquad
b_v^E,a_v^E\in\mathbb R^{d_z},\qquad b_v^{E,s}\in\mathbb R.
$$

定义编码评分（encoded）：

$$
z_v^E=\mathcal N_{d_z}\bigl(\operatorname{SiLU}(W_v^Ef_v+b_v^E)\bigr),
\qquad
s_v^{\mathrm{loc}}=b_v^{E,s}+(a_v^E)^\top z_v^E.
$$

编码连续且 $\|z_v^E\|\le\sqrt{d_z}$。选择 ind 时直接令 $s_v=s_v^{\mathrm{loc}}$，已经得到可用于分配的完整评分。这里复用的是本节点内部的表示；不同节点参数是否相等，由实例另行绑定。

### 7.2 每个候选读取其他候选

若还需结合其他候选的描述，则选择区域评分 self_attention。取正整数头数 $H_R$、每头宽度 $d_h^R$，满足 $d_z=H_Rd_h^R$。区域参数为四个无偏置矩阵

$$
W_j^Q,W_j^K,W_j^V,W_j^O\in\mathbb R^{d_z\times d_z}.
$$

对 $C_+=\{v\in C:w_v>0\}$，计算

$$
Q_v=W_j^Qz_v^E,\qquad K_v=W_j^Kz_v^E,\qquad V_v=W_j^Vz_v^E,
$$

并按连续坐标分成 $H_R$ 个头。第 $h$ 头给出

$$
\begin{aligned}
\ell_{vu}^{(h)}&=\langle Q_v^{(h)},K_u^{(h)}\rangle/\sqrt{d_h^R},\\
A_{vu}^{(h)}&=
\frac{w_u\exp(\ell_{vu}^{(h)})}
{\sum_{r\in C_+}w_r\exp(\ell_{vr}^{(h)})},\\
t_v^{(h)}&=\sum_{u\in C_+}A_{vu}^{(h)}V_u^{(h)}.
\end{aligned}
$$

每个正接收候选读取包括自身在内的完整 $C_+$，分母为正。强度 $w_u$ 是被读取候选的先验；正权重处可计算 $\ell_{vu}^{(h)}+\log w_u$ 的 softmax。零权重精确屏蔽，缺席节点没有描述。枚举顺序不作为位置，不附加输入序号的因果掩码。

### 7.3 逐候选加工与最终评分

读取结果保留每个候选自己的视角。取正整数隐藏宽度 $d_{\mathrm{rf}}$，有限参数

$$
\begin{aligned}
W_j^{R,1}&\in\mathbb R^{d_{\mathrm{rf}}\times d_z},
&b_j^{R,1}&\in\mathbb R^{d_{\mathrm{rf}}},\\
W_j^{R,2}&\in\mathbb R^{d_z\times d_{\mathrm{rf}}},
&b_j^{R,2},a_j^R&\in\mathbb R^{d_z}.
\end{aligned}
$$

定义

$$
\begin{aligned}
y_v&=z_v^E+W_j^O[t_v^{(1)};\ldots;t_v^{(H_R)}],\\
\widehat z_v&=y_v+
W_j^{R,2}\operatorname{SiLU}
 \bigl(W_j^{R,1}\mathcal N_{d_z}(y_v)+b_j^{R,1}\bigr)+b_j^{R,2},\\
s_v&=s_v^{\mathrm{loc}}+(a_j^R)^\top(\widehat z_v-z_v^E).
\end{aligned}
$$

局部评分保留节点自己的判断，第二项加入区域关系修正。逐候选非线性可以使修正依赖本节点与读取背景的共同关系。全部矩阵按本次区域调用复用，不新增持久状态。取 $a_j^R=0$ 时数值上恢复同一编码下的 ind；直接选 ind 时无需配置区域网络。

此处把描述变为分数，再由发送规则形成控制。$\widehat z_v$ 不进入节点 Full，也不替代其私有记忆。原 att 用一个共同 query 匹配各节点记忆 key；self_attention 为每个候选产生 query，并读取其他候选的编码。两者是分别定义的函数。

### 7.4 描述、控制与一次计算

先采用[分配篇 §4.1.3](region-allocation-learning-note.md#413-节点增益与固定阈值分配)的固定或上下文增益取得 $\mu$，定义

$$
\begin{aligned}
D_v^E=\{(w,\mu,s,z):{}&
0\le w\le\mu\le1,\quad \mu\le\gamma_{\max}w,\\
&s\in\mathbb R,\quad z\in\mathbb R^{d_z},\quad
\|z\|\le\sqrt{d_z}\}.
\end{aligned}
$$

Describe 返回 $(w_v,\mu_v,s_v^{\mathrm{loc}},z_v^E)$。SelStep 选择 ind 或 `self_attention` 得到最终评分后，将 $w,\mu,s$ 交给所选发送函数。对零接收坐标约定最终 $s_v=s_v^{\mathrm{loc}}$；它对其他候选的读取无贡献。发送仍按所选规则，例如角色分配强制零发送，`unit_attention` 的 uniform 规则则可向零接收候选分配。$C_+=\varnothing$ 时省去整个区域网络。

角色分配再在元组末尾加入 $(\underline c_v,\overline c_v)$，它们必须等于[分配篇 §4.1.5](region-allocation-learning-note.md#415-带角色上下界的二次分配)的固定角色函数在 $\mu_v$ 上的值；相应空间记为 $D_v^{E,\mathrm{role}}$。全体候选固定通过的区域可取 $s=0,z=0$ 并直接返回角色边界，无需绑定不影响控制的评分参数。

指定总量、区域阈值继续要求 $\mu_v=\mu_v^{\max}$。上下文控制可以复用编码得到证据，取

$$
z_v^{\mathrm{reg},E}
=\mathcal N_{d_{\mathrm{reg}}}(W_v^{E,\mathrm{reg}}z_v^E+b_v^{E,\mathrm{reg}}),
$$

其中矩阵形状为 $d_{\mathrm{reg}}\times d_z$、偏置宽度为 $d_{\mathrm{reg}}$，均为有限参数。这对应 region_evidence=encoded。将证据附到描述末尾，再按分配篇 §2.2 的 $w$ 加权汇集及 §5 的头取得 $B$ 或 $\eta_j$。固定控制不配置这份证据投影。编码评分也可使用原 cat／grouped 证据，它们按原特征另行计算。

给一个展示记忆间影响的例子。取两个候选 $a,b$，$w=\mu=(1,1)$，$d_z=H_R=d_h^R=d_{\mathrm{rf}}=1$，归一化 $\epsilon=1$。节点编码矩阵只读取自己的 $M_{\mathrm{short}}$，系数为 $1$；所有偏置为零，局部读出、区域四投影、两层非线性矩阵与关系读出系数均为 $1$。

先取两个短期记忆均为零，得到 $z^E=(0,0)$、$s=(0,0)$。保持 $a$ 的全部输入不变，仅将 $b$ 的短期记忆改为 $1$。记

$$
q=\mathcal N_1(\operatorname{SiLU}(1)),\qquad
p=\frac{\exp(q^2)}{1+\exp(q^2)}.
$$

此时 $z^E=(0,q)$，$a$ 的读取份额为 $(1/2,1/2)$，$b$ 对自身的份额为 $p$。因此

$$
\begin{aligned}
y_a&=q/2,&s_a&=y_a+\operatorname{SiLU}(\mathcal N_1(y_a)),\\
y_b&=q(1+p),&s_b&=y_b+\operatorname{SiLU}(\mathcal N_1(y_b)).
\end{aligned}
$$

于是 $s_a>0$：另一个候选的记忆已改变 $a$ 的分数。取普通边界、$k=1,\tau=1$ 的 quad，则在本例中 $c_a=(1+s_a-s_b)/2,c_b=1-c_a$，约为 $(0.0331,0.9669)$；两份记忆均为零时为 $(1/2,1/2)$。分数提高不保证份额提高，分配还比较其他候选。数值与编码参数的完整核对见[区域自注意力程序](../../examples/regional_attention_checks.py)。

### 7.5 数值性质与工作量

固定有限区域、有限参数和上述正整数尺寸。共同重排描述及节点身份只重排输出分数与控制。零接收候选的加入、删除不改变其余候选的分数。若描述一致，且节点参数、局部分数与边界待遇相同，则该对称性也保留；本构造不保证消除重复候选或选出最优互补集合。

**弱候选。** 固定有限个候选槽，缺席槽取零权重。设各 $w_u$ 都收敛。编码有统一范数界，故投影、匹配分数、Value 与区域分数有界。先设某个 $w_a$ 趋于 $w_a^*>0$。在一头内略去头标，取 $B$ 使所有 $\lvert\ell_{vu}\rvert\le B$。对充分靠后的每次计算和任一实际查询 $v$，有

$$
D_v=\sum_{u\in C_+}w_u\exp(\ell_{vu})
\ \ge\ \tfrac12 w_a^*\exp(-B)>0.
$$

因此 $w_b\to0$ 时，任一查询分给 $b$ 的份额至多为 $2w_b\exp(2B)/w_a^*$。它作为被读取者的贡献趋零，编码可以不收敛。若所有正极限接收候选的编码收敛，对这些候选发出的查询，分母和加权和中保留下来的每一项都收敛，故其最终评分收敛。

弱候选自己发出的查询则可能变化。沿用 §7.4 的标量投影和 $q>0$，令 $w_a=1,z_a^E=q$，第 $n$ 次取 $w_b=1/n$，让 $z_b^E$ 在 $0,q$ 间交替。此时

$$
D_b=\exp(z_b^E q)+\frac1n\exp((z_b^E)^2).
$$

两条子序列分别趋于 $1$ 和 $\exp(q^2)$。正下界足以控制弱候选的贡献，并不保证每个分母都有极限。

若全部接收趋零，无需分数收敛。具有 $c_v\le\gamma_{\max}w_v$ 的分配使控制趋零，pool 使用趋零总量得到相应结论。各发送函数能否应用带权构造的零消息与连续性结论，见[分析篇 §3](allocation-analysis-learning-note.md#3-发送规则如何满足架构条件)。

区域计算只依赖本次描述，不读取 Full 或选择后的状态。保持 Upd 与选择独立时，既有分块求值可逐时间独立计算这些区域分数。固定 $m=|C_+|$，投影与逐候选网络的主要工作为 $O(md_z^2+md_zd_{\mathrm{rf}})$，成对读取为 $O(m^2d_z)$。它属于选择前的工作；共享矩阵不消除每个候选的数据计算，Full 的预算比例不能替代该成本。


## 8. 哪些计算随候选数增长

对 $n$ 个候选，固定各投影宽度，节点独立描述需要 $n$ 次节点求值。公共查询只要求一次汇集再加 $n$ 次匹配。逐候选对全部候选作注意力时有 $n^2$ 个有序对。相同投影矩阵可以减少独立参数，不能直接减少这些有序对。若一个节点是唯一正接收者，其注意力份额为一，改变打分并不会改变这份份额，内容投影和残差仍可能改变结果。

只传标量时，具有相同标量描述族的两份输入一定得到相同控制。要使区域辨认其差别，首先须有不同的可见描述，随后还须选择函数实际利用这个差别。允许传递向量只解除第一层限制。某个学习到的函数是否使用这些信息，需要从函数值或干预中判断。
