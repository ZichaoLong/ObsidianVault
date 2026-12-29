---
type: mathematical-learning-note
status: active
cssclasses: [textbook-math]
tags: [tide, mathematics, components, reception]
---

# 收到几条消息以后怎样合并

[共同教材 §3.4](../tide-learning-note.md#34-由节点与时间取出的纤维)给了汇合点一份带来源的完整集合。把它交给 Agg 以后，后续函数能看见什么？先假定汇合点既要交付一个数，又要把本次收到的支路总强度留给记忆。

## 1. 先选择接收者需要保留的量

### 1.1 按来源求和

取实数和数对的带标签不交并作为载荷。直达边传 $b$，支路传 $(c,z)$，其中 $0\le c\le1$。按边身份把相符的原子分成直接项 $D$ 与支路项 $E$，忽略其他标签。下标逐个标识原子。可以把本地内容选成

$$
a=\sum_{i\in D} b_i+\sum_{i\in E}c_i z_i,
\qquad r=\sum_{i\in E}c_i .
$$

空和为零。两条平行边即使带来相同的数也各计一次。一条强度为一的消息、两条强度各为一半的消息都给出 $r=1$。要知道支路上到达了几条消息，应另保留 $|E|$。

若只把 $a$ 交给 Upd，它就不能在一般情形下重建 $r$。例如把一条支路的 $(c,z)$ 换成 $(1,cz)$，总和不变，$r$ 却可能变化。

### 1.2 把全部输入都看作强度和内容

换一个任务。现在希望等比例放大所有强度时，代表内容保持原值，总量随之改变。下文让所有边都传数对，包括原来的直接边。沿用共同教材的 $B_{v,\theta}$、端口、边和原子身份。

固定内容宽度 $d\ge1$，载荷空间取 $P=\mathbb R^{1+d}$，载荷 $(m,z)$ 含强度 $m$ 与内容 $z\in\mathbb R^d$。记 $x_+=\max(x,0)$。接收使用 $m_+$，实际发送的强度非负。缺席记为 $\bot$。数值比较使用

$$
\pi_P(m,z)=(m_+,m_+z),\qquad \pi_P(\bot)=0.
\tag{1}
$$

存在的零强度消息仍产生输入原子；缺席不产生原子。两者的数值投影相同，原始事件记录可以不同。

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

本节给出两个接收候选：§2.1 逐条作来源残差变换后汇聚；§2.3 先在同刻消息间作自注意力，再逐条变换与汇聚。两者都返回接收总强度与一个内容向量，使用相同的来源分类。只要在使用处指定本地内容的解释，这两种函数均可单独作为 Agg。

### 2.1 来源分类与聚合

为节点 $v$ 固定有限类别集 $\mathsf L_v$ 和来源分类函数

$$
\operatorname{SrcClass}_v:
 (\{\mathrm{ext}\}\times\operatorname{InPort}(v))
 \sqcup(\{\mathrm{msg}\}\times\operatorname{In}(v))\longrightarrow\mathsf L_v.
$$

将完整输入集合 $B$ 中的原子逐个编号。第 $i$ 个原子的载荷记为 $(m_i,z_i)$，来源 $s_i$ 取其 $(\mathrm{ext},\text{输入端口})$ 或 $(\mathrm{msg},\text{入边})$，类别为 $a_i=\operatorname{SrcClass}_v(s_i)$。分类不使用输入序号或发送时间；原子仍保留完整身份，相同类别的不同原子各参与一次聚合。

取 $\alpha_{\mathrm{agg}}\ge0$，对每个类别 $a\in\mathsf L_v$ 固定在有界集上有界的连续函数 $F_{v,a}:\mathbb R^d\to\mathbb R^d$。聚合空间取 $X_v=\mathbb R^{1+d}$，定义

$$
\begin{aligned}
r^{\mathrm{in}}&=\sum_i(m_i)_+,\\
u&=\begin{cases}
\displaystyle\frac{\sum_i(m_i)_+z_i+
 \alpha_{\mathrm{agg}}\sum_i(m_i)_+F_{v,a_i}(z_i)}{r^{\mathrm{in}}},&r^{\mathrm{in}}>0,\\
0,&r^{\mathrm{in}}=0,
\end{cases}\\
\operatorname{Agg}_v(\theta,B)&=(r^{\mathrm{in}},u).
\end{aligned}
\tag{3}
$$

这里 $r^{\mathrm{in}}$ 是接收强度之和，$u$ 是聚合内容；写出节点下标时记为 $r_v^{\mathrm{in}},u_v$。全部输入强度同乘正数时，$u$ 保持，$r^{\mathrm{in}}$ 按比例变化。空集同样得到 $(0,0)$；无输入节点由正典规则保持状态。

### 2.2 来源函数与参数共享

取正整数宽度 $p_a$ 以及矩阵 $A_{v,a}\in\mathbb R^{p_a\times d}$、$B_{v,a}\in\mathbb R^{d\times p_a}$ 和向量 $e_{v,a}\in\mathbb R^{p_a}$。一种完整的来源函数是

$$
F_{v,a}(z)=B_{v,a}\operatorname{SiLU}(A_{v,a}\mathcal N_d(z)+e_{v,a}),
\tag{4}
$$

参数均有限。令 $j=\rho(v)$，以下绑定给出四种聚合；共享矩阵的宽度须相同：

| 绑定 | 参数 |
|---|---|
| 区域共享 | $A_{v,a}=A_j,B_{v,a}=B_j,e_{v,a}=e_{j,a}$ |
| 节点独立 | $A_{v,a}=A_v,B_{v,a}=B_v$，嵌入按节点和类别指定 |
| 来源独立 | $A_{v,a}=A_{j,a},B_{v,a}=B_{j,a},e_{v,a}=e_{j,a}$ |
| 节点与来源适配 | $A_{v,a}=A_j+L^A_{v,a}R^A_{v,a}$，$B_{v,a}=B_j+L^B_{v,a}R^B_{v,a}$ |

最后一行的因子取相容形状与指定秩。式 (3) 在压缩前引入来源差异，但每个 $F_{v,a_i}$ 只读取本条内容。聚合后的函数只能使用已保留的 $u$；后续非线性仍可让这些摘要信息共同作用。相同来源类别、载荷多重集和参数才保证聚合值相同。式 (3) 在 $\alpha_{\mathrm{agg}}=0$ 时给出加权均值。

### 2.3 同刻消息的局部自注意力

固定节点 $v$，沿用 §2.1 的原子编号、来源类别与函数 $F_{v,a}$。令

$$
w_i=(m_i)_+,\qquad r^{\mathrm{in}}=\sum_iw_i,\qquad
I_+=\{i:w_i>0\}.
$$

若 $r^{\mathrm{in}}=0$，定义 $\operatorname{Agg}_v(\theta,B)=(0,0)$。若 $r^{\mathrm{in}}>0$，只对 $I_+$ 中的原子进行以下计算，并记 $p_i=w_i/r^{\mathrm{in}}$。这项数值省略不删除原始事件记录。

给定正整数头数 $H_A$、每头宽度 $d_h$ 和内部总宽度 $d_A=H_A d_h$，有限参数

$$
W^Q_v,W^K_v,W^V_v\in\mathbb R^{d_A\times d},\qquad
W^O_v\in\mathbb R^{d\times d_A},\qquad
e^{\mathrm{SA}}_{v,a}\in\mathbb R^d,
$$

以及固定残差尺度 $\lambda_{\mathrm{SA}}\ge0$。每个投影是一个数学矩阵；分头只取输出坐标的连续切片。来源嵌入 $e^{\mathrm{SA}}_{v,a}$ 与式 (4) 的 $e_{v,a}$ 分别给定。以下省略参数的节点下标。

先计算

$$
x_i=\mathcal N_d(z_i)+e^{\mathrm{SA}}_{a_i},\qquad
Q_i=W^Qx_i,\quad K_i=W^Kx_i,\quad V_i=W^Vx_i.
$$

将三个 $d_A$ 维向量各分为 $H_A$ 个 $d_h$ 维头。第 $h$ 头的分数、读取份额与读取结果为

$$
\begin{aligned}
\ell^{(h)}_{ij}
 &=\frac{\langle Q_i^{(h)},K_j^{(h)}\rangle}{\sqrt{d_h}},\\
A^{(h)}_{ij}
 &=\frac{p_j\exp(\ell^{(h)}_{ij})}
 {\sum_{k\in I_+}p_k\exp(\ell^{(h)}_{ik})},\\
t_i^{(h)}&=\sum_{j\in I_+}A^{(h)}_{ij}V_j^{(h)}.
\end{aligned}
$$

每个正强度原子都可读取包括自身在内的全部正强度原子，故分母为正。$A^{(h)}_{ij}$ 是本节点内部的读取份额，与区域激活集合 $\mathcal A$ 分别记号。接收强度提供 Key／Value 的先验；对正强度位置，上式等于对 $\ell^{(h)}_{ij}+\log p_j$ 作 softmax。固定小正数替代零强度会改变此函数。

再定义逐条的残差与来源变换：

$$
\begin{aligned}
\Delta_i&=W^O[t_i^{(1)};\ldots;t_i^{(H_A)}],\\
y_i&=z_i+\lambda_{\mathrm{SA}}\Delta_i,\\
g_i&=y_i+\alpha_{\mathrm{agg}}F_{v,a_i}(y_i),\\
u&=\sum_{i\in I_+}p_i g_i,\qquad
\operatorname{Agg}_v(\theta,B)=(r^{\mathrm{in}},u).
\end{aligned}
$$

逐条非线性发生在最终汇聚之前：不同消息可以先读取同一背景，再各自改变加工结果。内层的 $p_j$ 控制被读取的消息，外层的 $p_i$ 控制哪些消息视角贡献摘要；两处共同排除零强度原子的影响。正强度是先验而非注意份额的上界。$\lambda_{\mathrm{SA}}=0$ 时精确得到式 (3)；仅令 $\alpha_{\mathrm{agg}}=0$ 时仍保留自注意力。

这里的元素是同一 $B_{v,\theta}$ 中的原子。枚举顺序不充当位置，也不增加按输入序号的因果掩码；图的到达规则已经确定本次可见输入。不同发送时间或输入位置的信息可以同刻相遇，来源分类仍按 §2.1 给定。没有收到的上游内容不参与计算。

该 Agg 不读取节点旧状态。全部中间 Query、Key、Value 和逐条表示只用于本次作用；最终 $(r^{\mathrm{in}},u)$ 再进入 Upd，每次作用按所选记忆定义写入。接收投影与历史 KV 的投影是不同参数用途。此构造为一个自注意力块，没有新增图内边、持久缓存或逻辑时间步；其物理计算计入接收工作。

### 2.4 两条消息的计算与接收性质

取两条同类消息 $(1,1),(1,-1)$，$d=d_A=H_A=d_h=1$，$\epsilon=1$，$e^{\mathrm{SA}}=0$，$W^Q=W^K=W^V=\sqrt2$，$W^O=1$。取 $\lambda_{\mathrm{SA}}=\alpha_{\mathrm{agg}}=1$，式 (4) 中 $A_{v,a}=B_{v,a}=1,e_{v,a}=0$。则 $p_1=p_2=1/2$，$Q_i=K_i=V_i=z_i$，读取份额为

$$
(A_{ij})=\frac1{\exp(2)+1}
\begin{pmatrix}\exp(2)&1\\1&\exp(2)\end{pmatrix}.
$$

记 $a=1+\tanh(1)$、$c=a/\sqrt{1+a^2}$。两条消息得到 $y_1=a,y_2=-a$，最终

$$
r^{\mathrm{in}}=2,\qquad
u=\frac{\operatorname{SiLU}(c)+\operatorname{SiLU}(-c)}2
  =\frac c2\tanh(c/2).
$$

attention 残差在本例中的均值为零，逐条非线性仍能使其影响最终内容。取 $\lambda_{\mathrm{SA}}=0$ 后，同一公式中的 $c$ 改为 $1/\sqrt2$，得到来源残差候选的结果。这个例子比较同一组来源函数下的两种计算，不声称只有自注意力才能区分这些输入。

两个接收候选共同满足以下性质：

- 重排原子编号不改变输出；同类别的不同原子仍分别参与。
- 增删零强度原子不改变 $(r^{\mathrm{in}},u)$；全部强度同乘正数只缩放 $r^{\mathrm{in}}$。
- 固定有限参数及有限原子槽，有界内容产生有界 $u$。输入的 $\pi_P$ 收敛且极限总强度为正时，$u$ 收敛到极限输入的聚合值。

最后一项对趋零原子只要求其内容一致有界，不要求内容本身收敛；证明见 §3。总强度趋零时 $u$ 可以不收敛，还需另外检查接收后的更新、控制和发送，才能讨论全网连续性。

### 2.5 只有一条正消息时还改变了什么

固定一个正强度原子，其余都为零。按 §2.3，唯一正项的归一化份额恰为一，故对该项改变 query 或 key 不能改变份额。只剩投影、内容项、归一化及残差仍可改变正项。若有两个正项，令某一查询对应的两个 logit 相同，则份额按两者强度成比例。要得到依赖消息间匹配的差异，需有两个可以互相改变相对份额的正项。

因而接收函数改变后的收益可以来自单条内容处理。判断多消息交互时应区分同一时间有几条正消息、是否有不同内容，以及在仅一条消息时两种函数是否已经给出不同结果。上游节点对每条出边的独立投影和这里在收到以后共同作的变换也有不同的可见输入。

## 3. 归一化的边界与极限

固定有限个原子槽，缺席填零投影，各槽内容一致有界。若输入投影收敛，则接收强度收敛。正极限强度的单条内容可由 $(m,mz)$ 相除恢复。对 §2.1，零极限强度的有界内容和来源项对加权和的贡献趋零，因而在 $r^{\mathrm{in},*}>0$ 处有 $u\to u^*$。

对 §2.3，固定有限参数与来源类，归一化特征、Query、Key、Value 有界，故存在统一的 $L<\infty$ 使 $|\ell^{(h)}_{ij}|\le L$。在正总强度处，

$$
0\le A^{(h)}_{ij}
\le e^{2L}p_j,\qquad
\sum_jA^{(h)}_{ij}=1.
$$

读取是有界 Value 的凸组合，所以 $\Delta_i,y_i,g_i$ 及 $u$ 在有界输入上有界。若 $r^{\mathrm{in},*}>0$，对极限正强度的 Query，其内容和 Query 收敛；极限正强度的 Key／Value 也收敛，零极限强度项则由上界在分子和分母中消失。分母始终至少为 $e^{-L}$，于是这些 Query 的读取与 $g_i$ 收敛。其余 Query 的 $g_i$ 保持有界，最终贡献 $p_i g_i$ 趋零。有限求和给出 $u\to u^*$。

两个候选在 $r^{\mathrm{in}}\to0$ 时都只要求 $u$ 有界。局部自注意力的外层强度权重和完整正强度读取集参与了上述证明；另换掩码或等权 Query 汇聚时须重新核对。

重排原子对 §2.1 只重排求和，对 §2.3 同时重排 attention 的行列和最终求和，故结果不变。零强度项在 §2.1 的求和中为零，在 §2.3 不进入 $I_+$；整体强度缩放在两个候选中均保持归一化份额。因此 §2.4 的性质全部成立。
