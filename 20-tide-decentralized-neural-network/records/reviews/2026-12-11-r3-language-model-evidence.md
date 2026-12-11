---
type: research-review
status: reference
as-of: 2026-12-11
upstream-revision: 4f5b9f20a4030d68ee66ae2d26e34659a5e37234
experiment-revision: 1c208a2af7f3c7a0aa158997ac86e852ee2a3103
recipe-evidence-revision: 0c9844f2ea032187acad45c35b396baf517ef740
tags:
  - tide
  - training
  - experiments
---

# R3 语言建模证据复核

哪些带权消息绑定能在自然语言下一词元预测上接近匹配的 Transformer 或 MoE，同时减少实际参与的参数？R3 给出了两个不同的结果。最佳绝对质量来自几乎所有骨干参数都参与的宽模型。三项对照都胜出的主体中，最低的 A3 实测活跃骨干比例为 **67.3%**。这两个观察分别约束宽度和低活动的设计判断。[上游研究问题](../../memos/training/weighted-message-research-questions.md) · [下游结案报告][results]

## 比较了哪些模型

目标站完成 343 个 Tide、30 个 Dense、92 个 MoE。有 32/343 个 Tide 在确认集上胜过自己的全部三项对照。本机另完成一个 multiscale timed d256 X_reverse mixed9，三项对照均在目标站，该模型也三项全胜。两站合起来是 **33/344**，共有 1,032 项角色比较。两项 Dense 可指向同一模型，对照也被多个主体复用，独特的主体与对照配对共 895 对。[逐主体明细][subjects] · [两站合并原件][merged]

33 个胜者实际匹配到 13 个 Dense 和 15 个 MoE。冻结的 466 份正式任务规格都能按返回绑定取出，模型定义逐字段匹配正式目录。上游笔记给出可选绑定和实例，逐模型的尺寸、分区、时钟、记忆归属和读出取对应规格。例如多跨度笔记的九层 n32 主例与本批使用 compact-5-dd4、n16 的低活动组有不同尺寸。[33 个主体、28 个对照的结构与配方][recipes]

每个模型用一枚正式训练种子学习 12,582,912 个 token。在选择集评估 16,384 个 token 后，同一份权重在另一些留出文章上再评估 131,072 个 token。数据来自 WikiText-103 上游训练文章，使用项目自建的 8,192 词元 BPE、长度 128 的窗口。这里的独立确认检验了更换评估文章后的质量，跨训练种子波动仍未知。

文中差值均为 Tide 减对照的每 token 平均负对数似然（NLL，单位 nat），负值表示 Tide 领先。两种 Dense 分别匹配骨干总参数、A3 每 token 平均活跃骨干参数，MoE 同时匹配两项和活跃比例。适用参数量允许 10% 相对偏差，MoE 的活跃比例允许 0.02 绝对偏差。确认集上分别有 45、50、138 个主体胜过这三类对照。若三个角色都允许最多落后 0.05 nat，满足者有 69/344 个，包含全胜者。这个描述性门槛对应困惑度最多高约 5.1%。[匹配口径与 A3 实测][resources] · [确认集分布][results]

## 宽度、局部记忆和时间绑定

**宽度。** 主组有 72 组三种宽度的相同拓扑族、记忆形式和目录变体。d64 增至 d128 时 72/72 组的确认 NLL 改善，d128 增至 d256 时有 71/72 组改善。反例是 multiscale timed 的 X mixed9，d256 的 NLL 反而高 0.131。胜过 Dense 的 Tide 均比对应 Dense 更宽，全模型参数也更多。骨干匹配排除了词表参数，且同宽 Dense 比较集中在 d64。等宽或等全模型参数的 d256 优势仍是开放问题。[逐主体明细][subjects]

**记忆。** 上游主绑定 K 给各节点使用有限窗口 KV，S 使用 SSD，X 将普通节点和 hub 分别绑定到两种记忆。主组里有 68 对 K 和 S 的冻结模型定义除 `memory` 外相同，61 对的 S 在确认集上更低，配对差 S − K 的中位数为 −0.0619。更换记忆也会改变参数形状和计算，各模型的后段配方可以不同。这组观测给出了这些形状与配方下的语言建模质量，长程检索能力和设备成本需要各自的测量。[记忆绑定定义](../../instances/hb-multiscale-weighted-message.md#2-两类记忆与三个主候选) · [冻结定义与版本][handoff]

**时间与图配置。** 在冻结目录标出的 64 对 timed/settle 中，19 对的 timed 确认 NLL 更低。即使固定 d256 和 X 记忆，group5 的 timed 领先 settle 0.251 nat，mixed9 的 timed 却落后 0.385。两个全批极值都来自 timed。S singleton7 的绝对 NLL 最低（4.17792），X group5 对自身最强匹配对照的优势最大（0.24678 nat）。解释这两个点需要同时保留图配置、时间绑定及各自的语言模型读出。[多跨度拓扑](../../topologies/hb-multiscale.md) · [时间绑定的配对比较][results]

## 普通节点预算与实际活动

低活动补充组固定 n16、d128，32 个模板各比较 k1、k2、k4、k8。四档 A3 活跃骨干比例的中位数依次为 69.6%、72.9%、75.5%、77.8%。在同模板内 k1 比 k8 的确认 NLL 更低的有 18/32 对，配对差从 −0.195 到 +0.329。预算向下调整，质量的变化方向取决于绑定。[A3 逐模型观测][stagea]

multiscale timed mixed k1 在两个评估划分都胜过三个互不相同的对照。它的确认 NLL 为 **4.48482**，对最强对照领先 0.03189 nat。普通节点名义预算为 1/16（6.25%）。A3 在 1,024 个外部 token 上实测平均参与约 249.4 万个骨干参数，占全部 370.6 万的 **67.30%**。相较之下，绝对质量最好的 S singleton7 在 A3 的活跃比例为 100%。全部 344 个主体中有 19 个的 A3 活跃比例不超过 50%，其中仅 1 个胜过 MoE，两类 Dense 都没有胜例。关于分工和运行成本，仍需分别观察节点与边的参与、实际计算、带宽和时间。[区域与角色预算](../../instances/hb-multiscale-weighted-message.md#3-三种分区及角色预算) · [参数与质量明细][subjects]

k1 的 Full 占全部节点时隙的 **4.25%**，占收到正输入候选的 **37.24%**。12 月 7 日现场记录显示，原绑定的正式 B 已以全局 batch 8、两个 rank 完成，初段 batch 为 4。该 case 对应累计 13,312 次更新。005 的 32/4 开发首测有独立的实现绑定。[现场记录、候选与正式轨迹][recipes]

## 短程筛选能否代表长程质量

每个模型有两枚开发种子，在 A3 各训练至 2,097,152 个 token，各评估 16,384 个选择集 token。按两枚种子的平均 NLL 与各自对照比较，A3 有 **191/344** 个主体三项全胜。最终确认集的 33 个全胜者中，32 个在 A3 已全胜。从 A3 全胜的主体看，保持全胜的比例为 **32/191**。即便在正式 B 继续比较选择集，全胜的也只有 35 个。短窗筛选能保留大部分最终胜者，也会留下许多长程优势消失的配置。训练长度、种子和所选配方在两个阶段同时变化。[A3 与 B 的同主体复算][results]

234 个 Tide 在选中的 A1 至 A3 轨迹上与自己的三个对照都有相同的全局 batch、学习率、步数、种子与评估暴露。在 A3 的 8,192 次更新后，有 **105/234** 个主体的双种子平均 NLL 三项全胜。有 **98/234** 个主体在两枚种子上分别三项全胜。该子集到正式 B 有 22 个确认集全胜，期间各方分别选定后段 batch。短程共同配方下的胜例与长程逐模型选方下的胜率，可分别用来判断架构的研究价值和整套训练方案的表现。[等配方子集与复算口径][recipes]

还有 186 个 Tide 完成了原配方和新 B 两种正式训练。在相同正式种子、相同训练 token 预算、相同选择集评估口径下，183 个新 B 终点的 NLL 更高，新减旧的中位数为 **+0.1816 nat**，对应困惑度高约 19.9%。短窗选方考察两个开发种子的速度和质量，较大的后段 batch 在同 token 预算下意味着较少的优化步。原任务逐项核对确认每对的基础学习率与按 token 的衰减曲线相同。带回目标站封存清单可重建实选 batch、对应步数及配方相同的跨架构子集。若要分解更新次数的因果贡献，还需要受控改变配方并观察多处训练终点。这 186 对均为 Tide，旧 Dense 与 MoE 缺少同口径终点。[原配方比较][results] · [站封存字段与配方分层][recipes]

## 较早的运行能解释什么

R1 保留了 40 项试运行的接入、资源和恢复记录。R2 的 24 项正学习率训练中，17 项通过八步恢复检查，7 项超出原容差。R3 的弱质量配对则定位到两个 Shannon 任务的失败更新，在各自原批次上核验过反向范围修复。弱质量用对数保留或以 FP32 极小值补齐时，故障批出现可测的梯度差，在该组普通短窗中首选 token 保持一致。这些观测限定了数值实现和恢复的适用范围。正式 B 质量排名用于比较训练后的模型，修复对长程质量的独立贡献仍缺少同口径实验。[R1 结果][r1] · [R2 恢复审阅][r2] · [弱质量的输入、梯度与配对窗口][weak]

## 采用与复核来源

原发布 `c9456142f2f5` 登记了三组源码。446 个模型的基座 Python 文件匹配 `6e14a6cc`，19 个匹配 `e9bd1483`，本机一项从第一组出发覆盖 `63377f15` 的两个算子文件。三次基座提交的语义锁均为 `tide-core-5`、本 Vault 的 `4f5b9f20`，108 份上游文件与各固定基座快照逐字节对应。目标站后续热修订的实际采用按相应模型的现场封存记录认定。实验分支内的冻结附件与复核程序可在普通 CPU 客户机上校验上述登记和全批结果。[版本与下游采用](../semantic-versions-and-adoption.md) · [固定发布、复核命令与附件][handoff]

[results]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/reports/r3-stage-b-results.md
[subjects]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/reports/r3-stage-b-subjects.csv
[merged]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/merged.json
[stagea]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/reports/r3-stage-a-subjects.html
[resources]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/reports/r3-resource-comparison.html
[handoff]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/reports/r3-evidence-handoff.md
[r1]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/pilot-round1-results.md
[r2]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/pilot-round2-assessment.md
[weak]: https://github.com/ZichaoLong/tide/blob/1c208a2af7f3c7a0aa158997ac86e852ee2a3103/docs/pilot-r3-weak-mass-comparison.md
[recipes]: https://github.com/ZichaoLong/tide/blob/0c9844f2ea032187acad45c35b396baf517ef740/docs/reports/r3-winner-models.md
