---
type: repository-guide
status: active
cssclasses: [textbook-math]
tags: [tide, figures]
---

# Tide 教学图集

[共同教材的五张图源](manual/)随 Git 保存。其余 PNG、SVG 按下方“生成与修改”命令在本地重建，默认不随 Git 保存；首次克隆需先生成，再打开图片链接。维护源与历史来源快照继续跟踪，规则见[仓库生成物约定](../../ARTIFACTS.md)。

## 逐步展开的四节点图

[从一条边开始播放](../presentations/design-introduction/index.html#1.1) · [简短讲稿](../presentations/design-introduction/script.md) · [逐幅备注](../presentations/design-introduction/speaker-notes.md)

沿蓝色箭头看本次发送。标在边上的“拍”给出时延，旁边的信号是载荷。橙色虚框圈出共同选择的范围，填色的支路节点已经入选。灰实线是可用边，灰虚线表示本次没有发送。报告与评分用紫色，决定与控制用橙色。绿色还用来标出记忆和留给下一次的状态。

| 节 | 按讲述顺序取用 SVG | 图上的变化 |
|---|---|---|
| 1 | [直达](design-introduction/four-line.svg) · [加倍](design-introduction/four-detour.svg) · [两种加工](design-introduction/four-paths.svg) · [选上路](design-introduction/four-winner.svg) · [选下路](design-introduction/four-zero.svg) | 先从 $s$ 送到 $m$，再添 $u,v$。两份报告只选一个加工者 |
| 2 | [参与成本](design-introduction/four-cost.svg) · [另一个上游](design-introduction/four-parents.svg) · [两种收拢](design-introduction/four-fold.svg) · [分处选择](design-introduction/four-local.svg) | 让入口看不到的信号改变赢家，再看局部选择怎样接起来 |
| 3 | [准备与选择](design-introduction/four-prepare.svg) · [确定状态与加工](design-introduction/four-states.svg) · [一拍的函数](design-introduction/four-tick.svg) | 依次读出 P、S、U、F 中的主体、函数与结果 |
| 4 | [系数与载荷](design-introduction/four-control.svg) · [沿时间展开快慢两路](design-introduction/four-batch.svg) | 在连续输入图中，同名圆圈是同一节点在不同拍的计算。蓝线直达，紫线经过入选的支路，每支箭头走一拍 |
| 5 | [从节点图到区域图](design-introduction/four-theorem.svg) · [加一条回边](design-introduction/four-feedback.svg) | 区域图无环时上游为什么能先算完，回边让谁等谁 |

[共同教材](../tide-learning-note.md)直接使用五张手工维护的图。[直达](manual/signal.svg)、[加倍](manual/detour.svg)、[两种加工](manual/choice.svg)、[另一个上游](manual/second-parent.svg)、[四类作用](manual/psuf.svg)均由展示[绘图源](src/design_introduction.py)读入。教材不依赖导出的 SVG。修改图源时连同教材核对版本，保留四类作用图中用于分步显示的 `data-phase` 分组。

[两轮之间的交换](manual/lane-handoff.svg)单独用于[构造课 §4.4](../constructions/building-a-network-learning-note.md#44-让发送方决定这一次告诉邻路多少)。箭头旁标实际载荷，轮间四条边的端点和强度按[混合实例](../instances/conditional-compositions.md#5-局部用完一个门跨区再保留一份强度)核对。这份手工图随教材直接分发。

### 答疑与另一个四节点算例

下列图可单独打开。涉及输入 $2,0$ 或 $2,-2$ 的变体采用[构造课](../constructions/building-a-network-learning-note.md)的规则，支路报告正数，区域取对数评分。选择、发送和出口记忆也可在“看变体”里逐项切换。

- **共同例子的细节。** [两种记忆](design-introduction/four-recall.svg) · [区域评分](design-introduction/four-scores.svg) · [赢家份额](design-introduction/four-share.svg) · [消息的字段](design-introduction/four-envelope.svg)
- **改变汇合的位置和时间。** [先后到达](design-introduction/four-timing.svg) · [只送两项](design-introduction/four-overlap.svg) · [按位置结算](design-introduction/four-settle.svg) · [改变汇合间隔](design-introduction/four-test.svg)
- **记忆可以放在哪里。** [只在入选时累加与合批加工](design-introduction/four-separate.svg) · [入口累加](design-introduction/four-inlet.svg) · [入口 KV](design-introduction/four-window.svg) · [留下份额](design-introduction/four-write.svg) · [用旧值](design-introduction/four-remember.svg) · [落选时写入](design-introduction/four-private.svg) · [再次入选](design-introduction/four-adopt.svg)
- **怎样评分、分配与发送。** [发乘积](design-introduction/four-carry.svg) · [从报告到载荷](design-introduction/four-fields.svg) · [两种发法](design-introduction/four-packing.svg) · [增加报告字段](design-introduction/four-compare.svg) · [共同查询](design-introduction/four-joint.svg) · [二次分配](design-introduction/four-allocation.svg) · [只发直达](design-introduction/four-address.svg) · [只发上路](design-introduction/four-subset.svg)
- **怎样组合。** [接长](design-introduction/four-layers.svg) · [两路交换](design-introduction/four-lanes.svg) · [提早到达](design-introduction/four-solution.svg) · [空拍后读记忆](design-introduction/four-later.svg)
- **怎样实现。** [规格](design-introduction/four-bindings.svg) · [程序](design-introduction/four-evaluate.svg) · [切面](design-introduction/four-resume.svg) · [迟到的贡献](design-introduction/four-defer.svg) · [每拍运行同一段程序](../examples/one_tick.py)

另有三组对照图可独立查阅。[Transformer](design-introduction/transformer.svg)画出残差旁路，[三专家 MoE](design-introduction/moe-result.svg)的第一次合并见[显式残差实例](../instances/explicit-residual-moe.md)，[HB 汇合](design-introduction/hb-output0.svg)见[三层图实例](../instances/hb-lattice-weighted-message.md#2-三层图上的分叉汇合与记忆)。各组使用自己的图例与参数。

## 整体结构与一次区域作用

| 图片 | 用途 | 数学定义 |
|---|---|---|
| 节点、区域与消息流：[PNG](tide-structure.png)／[SVG](tide-structure.svg) | DAG 的发散、汇合、跨区连接与节点局部流程 | [共同语义 §2—6](../tide-learning-note.md#2-固定结构时间节点图端口与区域划分) |
| P/S/U/F 简图：[PNG](PSUF-simple.png)／[SVG](PSUF-simple.svg) | 共同选择、候选状态保留与激活后的发送 | [共同语义 §5](../tide-learning-note.md#5-区域候选集合选择函数选择历史与状态采用) |
| P/S/U/F 详图：[PNG](PSUF-complete.png)／[SVG](PSUF-complete.svg) | 计算快照、下一状态、控制与完整输出 | [共同接口索引](../reference/semantic-interface-index.md#局部函数) |

图中的节点名称只用于对应示例。结构图画出 TimedDAG，P/S/U/F 图表达各图共用的作用顺序。

## 固定汇合与局部协作

| 图片 | 计算内容 |
|---|---|
| [按地址分发](design-introduction/candidate-address.svg) | 词项 5 选中 01，四个候选的指数份额决定本次系数 |
| [入口历史](design-introduction/entrance-memory.svg) | 输入 2 与 −1，入口只向支路提供基础值 |
| [邻路交换](design-introduction/lane-exchange.svg) | 逐步对照交换前后两处输入与输出 |
| [门值的三种用法](conditional-paths.svg) · [PNG](conditional-paths.png) | 固定基础值和支路函数，比较先乘、保留系数与整体归一化 |

前三张由展示构建组生成，最后一张由局部图集生成。手算见[六种构造](../instances/conditional-compositions.md)及[条件内容教材](../constructions/conditional-contributions-learning-note.md)。

## 带权消息与两个算例

这组图采用[带权传播构造](../constructions/weighted-propagation-learning-note.md)。蓝色表示当前内容与传播，绿色表示记忆，金色表示区域描述与控制。

### 一次接收到发送

先由 Agg 形成接收，再执行 Upd。图中采用 Read$^+$，描述读取新状态；全部候选保留接收更新。区域给出正控制后，Full 计算完整内容，并在每条出边复制同一带权载荷。

Agg 可选来源残差或[同刻局部自注意力](../components/reception-learning-note.md#23-同刻消息的局部自注意力)，图中均表示为 $(r^{\mathrm{in}},u)$ 接口。自注意力先在到达消息间联合读取，再逐条加工与汇聚；下方原有数值算例继续采用来源残差。

[PNG](weighted-message-flow.png) · [可编辑 SVG](weighted-message-flow.svg) · [定义：带权构造 §2—4](../constructions/weighted-propagation-learning-note.md#2-接收聚合)

![带权消息的一次处理](weighted-message-flow.png)

### 区域怎样分配发送强度

沿用教材的三个候选：接收权重与发送上限均为 $(1,1,0)$，评分为 $(2,1,100)$。区域头给出总量 $B=1.4$，二次分配在温度 $2$ 得到 $(0.95,0.45,0)$。总强度为 $1.4$，激活节点数为 $2$。

[PNG](region-allocation.png) · [可编辑 SVG](region-allocation.svg) · [定义与数值：区域分配 §2.5](../components/selection/region-allocation-learning-note.md#25-三个候选的一次计算)

![区域怎样分配发送强度](region-allocation.png)

### 收到时记住，激活时发送

沿用 KV 教材的两次接收例子。Read$^+$ 和 sum 描述给出长期摘要；硬选择每次激活最高正分节点。节点 $b$ 第一次未激活，仍保留 $+1$；第二次收到 $-1$ 后，两条记忆共同影响它的评分与完整内容。

[PNG](remember-before-send.png) · [可编辑 SVG](remember-before-send.svg) · [定义、参数与数值：KV §5.2](../components/memory/kv-memory-learning-note.md#52-未激活时保留的记忆)

![收到时记住，激活时发送](remember-before-send.png)

## 记忆模块

四张图按 Upd、Mem、G 的顺序展开。图中描述均采用 Read$^+$；其他快照模式由带权构造定义。循环记忆图展示 state 描述，sum 候选从独立摘要取得描述。图中的 $N_d$ 对应教材的归一化函数 $\mathcal N_d$。

| 图 | 主要问题 | 定义出处 |
|---|---|---|
| KV：[PNG](kv-memory.png)／[SVG](kv-memory.svg) | 带时间的条目怎样保存，怎样用于描述与完整 Attention 读取 | [KV §1](../components/memory/kv-memory-learning-note.md#1-状态与接收写入)、[§3—4](../components/memory/kv-memory-learning-note.md#3-记忆描述) |
| 仿射与 Delta：[PNG](affine-delta-memory.png)／[SVG](affine-delta-memory.svg) | 外积叠加与预测误差修正怎样填入同一更新接口 | [基础循环 §1—3](../components/memory/affine-delta-learning-note.md#1-状态与逻辑时间) |
| Gated DeltaNet：[PNG](gated-delta-memory.png)／[SVG](gated-delta-memory.svg) | 短卷积与门怎样形成误差写入；每头 RMS 后怎样调制输出 | [Gated DeltaNet §2](../components/memory/gated-delta-learning-note.md#2-投影与接收更新)、[§3](../components/memory/gated-delta-learning-note.md#3-矩阵读取记忆描述与完整内容) |
| SSD：[PNG](ssd-memory.png)／[SVG](ssd-memory.svg) | 输入步长怎样控制保留与写入；直通项、输出门与全宽 RMS 怎样组合 | [SSD §2](../components/memory/ssd-learning-note.md#2-投影门与写入)、[§3](../components/memory/ssd-learning-note.md#3-矩阵读取记忆描述与完整内容) |

基础循环保存 short、long 两种时间尺度的矩阵；Gated DeltaNet 与 SSD 保存多头矩阵，state 描述的 short 通道使用时间摘要，long 通道使用矩阵查询。各模块的接收门参与记忆更新，区域控制 $c_v$ 决定后续发送。

## 发送规则与逻辑时间

| 图 | 主要问题 | 定义出处与图中条件 |
|---|---|---|
| 发送规则：[PNG](sending-rules.png)／[SVG](sending-rules.svg) | 区域总量、共同阈值、节点上限与 Attention 份额分别起什么作用 | [区域分配 §4.1—4.2](../components/selection/region-allocation-learning-note.md#41-约束分配)；图中比较六种发送规则，其他候选见教材 |
| 温度与激活数量：[PNG](temperature-support.png)／[SVG](temperature-support.svg) | 同样的总强度怎样对应不同数量的激活节点 | [区域分配 §5.5](../components/selection/region-allocation-learning-note.md#55-分配与饱和)；节点增益与固定阈值分配，quad，单位上限，$t=(4,3,2,1)$，$k=2$ |
| 固定逻辑时间槽：[PNG](logical-time-slots.png)／[SVG](logical-time-slots.svg) | 缺失接收与弱接收怎样进入短卷积，其他历史怎样保持原坐标 | [短卷积 §1](../components/memory/causal-convolution-learning-note.md#1-缓存卷积与写入)、[§2.2—3](../components/memory/causal-convolution-learning-note.md#22-与通常短卷积的对应)；标量、间距 $2$、三抽头系数 $(1,2,3)$、零偏置 |

Attention 的最终控制按各自公式形成：直接 Attention 满足 $c_v\le\mu_v$；固定总强度和总量缩放 Attention 允许单个分量超过 $\mu_v$。温度图使用指定的 quad 算例，三次总和均为 $2$，激活数量依次为 $4,3,2$。

## 生成与修改

首次克隆可在仓库根目录运行 `python3 tools/build.py`，一并生成图集、展示 HTML 和备注；`--full` 另导出 PDF 与预览。安装方法及 CI 入口见[统一构建说明](../../ARTIFACTS.md#本地生成)。只修改图集时，使用 `python3 tools/build.py --group legacy-figures` 或 `--group local-figures`，会同步更新构建指纹。下方底层命令适合单图或临时预览，不更新统一构建记录；正式核验前再按组构建。

从仓库根目录进入图集目录。需要 Python 3.10 或更高版本、[Python 依赖](requirements.txt)、Cairo、Noto Sans CJK 和 DejaVu Sans，默认字体路径见 [drawing.py](src/drawing.py)。按需选择最后四条命令之一。

```bash
cd 20-tide-decentralized-neural-network/figures
python3 -m pip install -r requirements.txt
python3 render.py                   # 整套图集
python3 render.py --group legacy    # 旧图
python3 render.py --group local     # 局部语义图
python3 render.py --only kv-memory  # 单图
```

`--output-dir` 可将结果写到其他目录。三张旧图和局部语义图均同时导出 PNG 与可编辑 SVG；旧图沿用原始画布，局部语义图为 2400 × 1350。SVG 保留文字和形状，定义出处见本页及各图来源记录。编辑 SVG 可直接制作演示变体；持续修改宜同步到生成脚本，重新运行会覆盖同名输出。

### 用鼠标修改旧图

用 Inkscape 打开上表的 SVG，按 `T` 使用文字工具修改字词，按 `F1` 使用选择工具移动、缩放对象或改变颜色。箭头的线段和箭头头部已经编组，可以整体移动；节点、标签和相邻连线仍是独立对象，移动节点后需自行调整连线端点。需要一起移动时，可多选后按 `Ctrl+G` 编组。

SVG 使用 Noto Sans CJK SC 字体；编辑机器安装该字体可减少排版差异。手工维护时可另存到 `figures/manual/` 并作为源文件跟踪，避免运行脚本时覆盖。若希望继续由脚本重绘，将文字、坐标或颜色同步回对应的 Python 脚本；采用手工图源时，让展示构建读取该文件。

| 源码 | 维护内容 |
|---|---|
| [src/legacy/](src/legacy/) | 结构图与 P/S/U/F 两图的绘制内容、坐标和配色 |
| [svg_export.py](src/legacy/svg_export.py) | 同步保存旧图的 SVG 文字与图元；PNG 继续使用原 Pillow 绘制 |
| [local_figures.py](src/local_figures.py) | 带权消息流程与两个算例 |
| [memory_figures.py](src/memory_figures.py) | KV、仿射／Delta、Gated DeltaNet、SSD |
| [control_time_figures.py](src/control_time_figures.py) | 发送规则、温度和固定时间槽 |
| [drawing.py](src/drawing.py) | 配色、字体、SVG 文字、形状与 PNG 导出 |
| [catalog.py](src/catalog.py) | 图名注册与定义路径；具体出处及条件与各绘图函数相邻保存 |

完整重绘后，可加 `--record-provenance` 生成本地的[局部图渲染报告](local-render-checks.json)，包含每张图的定义章节、条件、教材与源码哈希、字体、渲染版本及输出哈希。该报告默认忽略；已有[历史核验快照](local-provenance.json)继续留存，正常构建不覆盖。来源和复现核验记录见 [PROVENANCE.md](PROVENANCE.md)。
