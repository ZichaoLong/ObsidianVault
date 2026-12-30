---
type: repository-guide
status: active
cssclasses: [textbook-math]
tags: [tide, presentation]
---

# Tide · 从一条边到一张网络

[开始播放](index.html#1.1) · [逐页 PDF](tide-design-introduction.pdf) · [六幅预览](preview.png) · [简短讲稿](script.md) · [讲者备注与定义出处](speaker-notes.md)

先用一条直达边，让 $x=\sqrt3$ 从 $s$ 走到 $m$。加上两条支路后，先问入口能不能提前选好。弄清谁能看到什么，再看每一拍的四类作用，最后把同样的计算换个次序做。五节共 16 幅。

| 节 | PDF 页 | 讲完这一节能回答什么 |
|---|---|---|
| [1 从一条边到四个节点](index.html#1.1) | 1–5 | 时延、载荷和节点各标在哪里，怎样从输入算到输出，零与缺席有何区别 |
| [2 选择应该在哪里做](index.html#2.1) | 6–9 | 入口什么时候能代选，第二个上游为什么会改变答案，逐步收拢要付出什么 |
| [3 一拍里，谁把什么交给谁](index.html#3.1) | 10–12 | 一拍中要调用哪些节点与区域函数，哪些信息要带到下一拍 |
| [4 同一张图还能怎样设计](index.html#4.1) | 13–14 | 报告、评分、系数与载荷怎样区分，连续输入时哪几项能相遇 |
| [5 逐拍定义，能否整段计算](index.html#5.1) | 15–16 | 从节点图怎样画出区域图，为什么上游能先算完整段，回边改变了哪条依赖 |

方向键、空格、滑动或按钮翻页。G 打开目录，N 看备注和相关工作，L 打开独立的四节点变体，C 看讲述中用到的实际代码，Esc 关闭弹窗。“重看本节”返回本节第一幅。HTML 内嵌全部画面、交互和备注，可单文件离线播放。仓库出处按相对路径打开，论文链接需联网。

[2.1](index.html#2.1) 可以略停一下，讲者随即给出能省掉分发的例子。[2.2](index.html#2.2) 再把独立的另一条来路画出来。这样听众能看到改变判断所需的那一份信息。讲述次序见[讲稿](script.md)，推导、外部先例和条件范围见[讲者备注](speaker-notes.md)。

## 一拍是怎样算出来的

在给定的图和局部函数下，把刚要处理时刻 $\theta$ 的[切面](../../tide-learning-note.md#82-切面状态)记作 $Q_\theta$。它包含时刻、节点记忆、区域历史和在途消息。本拍的外部输入为 $I_\theta$，端口输出记录为 $O_\theta$。只观察输出和继续状态时，[逐拍程序](../../examples/one_tick.py)实现

$$
(Q_{\theta+1},O_\theta)=\operatorname{tick}(\mathrm{spec},Q_\theta,I_\theta).
$$

1. 将本拍外部输入与到期消息按节点归组。非空的节点才准备。零是一份输入。
2. 各节点按约定的读取方式作报告。每个有候选的区域只看本区带节点名的报告、时刻和自己的历史，交回入选集合、每个候选的控制与新历史。用评分比较只是其中一种选法。
3. 每个候选按本区规则确定本次快照，另算下次状态。只有入选者读本次快照求完整输出。下一状态不能依赖这次完整输出。
4. 逐边和逐端口决定是否给值。端口本拍可读，沿边的消息至少晚一拍。没有到达的节点保持原状。

这给出[共同篇 §6.3](../../tide-learning-note.md#63-按逻辑时间递归)的一个可执行读法。它复用已有的类型与局部函数，省去完整事件记录和部分校验。要看每次准备、选择、快照和发送，查[参考程序](../../examples/positive_delay_graph_reference.py)的 `run_window`。

在仓库根目录运行 `python3 20-tide-decentralized-neural-network/examples/one_tick.py`。默认算例的输出依次是时间 $3$ 的 $5$ 和时间 $7$ 的 $3/4$。答疑例子 `early_output` 在一拍直达图上只改出口。收到直达值时输出原值加旧记忆。每次有到达都把记忆换成本拍支路贡献之和，空和为零。仅支路到达时端口缺席。这样时间 $2$ 输出 $2$，时间 $3$ 保存贡献，时间 $6$ 输出 $3$。

## 沿用同一张图

[共同教材 §5.6](../../tide-learning-note.md#56-将开篇的计算写成局部函数)给出报告、评分和控制的取值。第 4 节让区域从报告计算评分，教材还把同一公式放在节点中直接报告分数。两种写法的报告记录有别。按 C 查看代码时，`LogScore(d)` 表示分数 $\log d$。程序保存正有理数 $d$，这样接近平局也能[精确比较](../../reference/model-specification.md#四个节点怎样续算)。`read` 回调虽收到两个状态，这里的报告只用当前输入。保持同一控制规则且只看当次输出时，支路先乘或出口再乘都得到 $6-\sqrt3$。

[连续输入](index.html#4.2)从同一端口依次送入 $x,y,x$，其中 $x>0$，$y<0$。同一节点每次参与计算就再画一次，支路只画入选者。沿紫线从第一项走两步，再沿蓝线从第二项走一步，两路在时间 $2$ 的 $m$ 相遇。出口连续得到 $x,2x+y,x-y,2x$。三个输入有四个输出时刻，最后一项的支路仍需走完。不同输入端口还可以各用自己的间隔，共用逻辑时间。

[从节点图画出区域图](index.html#5.1)时，把每条消息边的两端换成所属区域。区内边变成自环，仍要保留。若区域图无环，上游就能先发完整段消息，下游由此知道每一拍的到达。若用[省略自环的商图](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#61-区域商图与严格分层)，还要单独检查没有区内消息边。给定相容的起始切面和封闭的整窗外部输入，等前驱处理完整窗，再用精确的区域状态与节点输出算法，就能应用[整块定理](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#63-分层推进算法)。块内的并行深度与设备成本另计。

[回边](index.html#5.2)使区域图出现环。每个节点环缩成区域后仍有非空闭游走，必含环。反过来，即便只有 $a\to b\to c$，把 $a,c$ 放在同一区，$b$ 单独成区，区域间也会来回传值。此时仍能按正时延逐拍算到有限时刻。[分量求值](../../theory/evaluation/timed-dag-chunk-prefill-learning-note.md#66-静态分量窗口算法)还可利用没有回返的部分。

### 只在入选时更新，还能成批加工吗

按 C 展开“答疑图”，或单独打开[记忆与加工图](../../figures/design-introduction/four-separate.svg)。

给 $u$ 增加记忆 $p$。设初值为零，Upd 提议 $p+h$，其中 $h$ 是当拍输入。规定入选才采用提议，落选保留旧值，Next 留下快照。选择仍只看输入符号。三次依次选 $u,v,u$，所以 $u$ 的记忆依次是 $x,x,2x$。Full 将入选时的快照加倍，保留原发送时刻，得到时间 $1$ 的 $2x$ 与时间 $3$ 的 $4x$。于是只有最后一个出口值改成 $4x$。

选择结果在 S 完成后已经可用。即使各拍的选择还要读前面的记忆，给全本区输入以后也可以先求 P、S、U，再集中求 F。若改成让下一状态读取本拍 Full 的结果，这个先后次序可能失效。共同语义排除了这种直接依赖。实现仍可以用一次联合调用求出状态和输出。

按 C 可以查看[逐拍程序](../../examples/one_tick.py)和[算例](../../examples/four_node_checks.py)。运行后者会核对第二个上游、轮流选择、两种落选写入和带权载荷。用正数、负数和零组成 120 个短序列。按到达时刻重排的代码比较赢家和端口值，按入选快照合批的代码比较 $u$ 的状态与发送消息。这两段程序各自只求例子里列出的量。

## 单独试算局部设计

按 L 打开[构造课](../../constructions/building-a-network-learning-note.md)的四节点图。这里换用另一套明确的规则，时间 $1,5$ 送入两项，支路报告正数，出口可以保留收到的强度。每次从另一幅打开或按“重置”都会回到构造课的甲。试改一处，再切换第一项和第二项。

- 把发送从 $(c,z)$ 换成 $(1,cz)$。两次运行中首次都输出 $5$，第二次输出从 $3/4$ 变成 $1$。
- 把第二项换成 $-2$，给 $v$ 开启记忆。比较每次都写和仅入选时写，第二项输出分别为 $1/4,-5/4$。这里的记忆按输入累加，与[答疑图](../../figures/design-introduction/four-recall.svg)的保存上次输入不同。
- 把直达改成一拍。时间 $3$ 的一次输出分成时间 $2,3$ 的两次。若要求每项只输出一次，按 C 看 `early_output` 如何只改出口，保留迟到的贡献。
- 改成只发上路，入选者仍为 $u$，份额从 $3/4$ 变成 $1$，第一次输出从 $5$ 变成 $6$。还可以改成共同查询或二次分配。

六项设置共有 240 种组合。[计算程序](workbench.py)在构建时比较整段与切分继续。另将短程序与参考程序逐拍对照，检查每个切面和端口输出。两者共用局部函数。展开“核对规则与符号”可查固定条件。

[分步图集](../../figures/README.md#逐步展开的四节点图)另有入口 KV、两通路交换和完整构造等答疑图。[改变汇合间隔](../../figures/design-introduction/four-test.svg)可以配合第 2、4 节追问哪些信息需要中途交换。评估不同设计时，可以回到[研究目标](../../memos/design/design-requirements-and-architecture.md#怎样判断是否还在研究同一个问题)，同时比较任务质量、消息量、完整加工次数和实际耗时。

## 小修改

地址末尾的 `#2.2` 对应第 2 节第 2 幅，即 PDF 第 7 页。可用编号或标题定位。替换一幅图时留意前后两幅中仍在使用的节点、符号与颜色。

| 改动 | 维护入口 |
|---|---|
| 讲述与转场 | [讲稿](script.md) |
| 标题、计算、结论、备注、引用与顺序 | [content.py](content.py) 的 `SLIDES`，每幅有唯一 ID |
| 图形、边与标注 | [绘图源](../../figures/src/design_introduction.py) 的 `four_node`、相应辅助函数或[共用图源](../../figures/manual/) |
| 页面、试算与导航 | [拼装](build.py)、[变体](workbench.py)、[样式](deck.css)、[交互](deck.js) |
| 数学定义与可执行例子 | [共同教材](../../tide-learning-note.md)、[构造课](../../constructions/building-a-network-learning-note.md)、[四节点核对](../../examples/four_node_checks.py) |
| PDF、预览与浏览器检查 | [导出](export.py) |

## 内容与复现

在仓库根目录执行以下命令。新克隆需先生成本地产物。只看 HTML 时构建 `presentation-build` 即可。导出组会先构建依赖，再生成 PDF、预览与[渲染报告](render-checks.json)。

```bash
python3 tools/check_artifacts.py --affected 20-tide-decentralized-neural-network/presentations/design-introduction/content.py
python3 tools/build.py --group presentation-export
python3 tools/check_artifacts.py --require-built --group presentation-export
python3 tools/check_links.py
python3 20-tide-decentralized-neural-network/tools/check_documents.py
```

按实际改动替换第一行路径，核对需要人工复查的定义、例子和图片。HTML 构建只需 Python 标准库。导出使用 Chrome、Pillow 和 Noto CJK 字体。可用 `playwright-cli` 或设置 `VAULT_CHROMIUM` 再用 Node.js 与 `playwright-core`。导出只在本机临时提供页面，检查翻页、目录、重看、备注、代码、变体及 1600 × 900 版面与 SVG 边界。另需目视核对数字、箭头、公式和小屏阅读顺序。

产物默认不随 Git 保存。新增或改名时同步清单、引用和忽略路径，见[全仓维护约定](../../../ARTIFACTS.md)。
