---
type: repository-guide
status: active
cssclasses: [textbook-math]
tags: [tide, presentation]
---

# Tide · 从一条边到一张网络

[开始播放](index.html#1.1) · [逐页 PDF](tide-design-introduction.pdf) · [六幅预览](preview.png) · [简短讲稿](script.md) · [讲者备注与定义出处](speaker-notes.md)

第一幅只有一条边。先让 $x=\sqrt3$ 从 $s$ 走到 $m$，再添一条能加倍的路。等有了第二种加工方法，再圈出需要共同选择的两个节点。十节共 37 幅，按同一顺序放映和阅读。每次改变都在图旁给出这一次的结果。

| 节 | PDF 页 | 沿图增加的能力 |
|---|---|---|
| [1 从一条边到四个节点](index.html#1.1) | 1–7 | 原样传递、同拍相加、选一种加工，分清零与缺席，看到少算一次还要付出的代价 |
| [2 改变到达的时刻](index.html#2.1) | 8–10 | 分两次处理、让相邻输入相遇、按位置对齐 |
| [3 把一次计算接到下一次](index.html#3.1) | 11–12 | 接长一段，或沿回边重复使用同一段 |
| [4 让过去参与现在](index.html#4.1) | 13–14 | 只在入口累加，或只保留最近几拍的记录 |
| [5 从区域的选择到边上的消息](index.html#5.1) | 15–19 | 分开报告、评分、入选、控制与沿边发出的载荷 |
| [6 谁保存哪一份历史](index.html#6.1) | 20–24 | 出口读旧记忆、留新记忆，落选的节点也能保留输入 |
| [7 改变圈内的协作](index.html#7.1) | 25–28 | 在圈内共同打分、分配一单位强度，或在入口限制分发 |
| [8 把几处改动放在一起](index.html#8.1) | 29–31 | 同时改变时延与记忆，把两条通路连起来 |
| [9 把同一条规则写成程序](index.html#9.1) | 32–35 | 从规格到逐拍计算，在首次汇合前暂停，再改变出口的读出时机 |
| [10 扩大网络时，怎样用好更多方法](index.html#10.1) | 36–37 | 只给一条支路分发，检查质量、容量与工作量之间的取舍 |

方向键、空格、滑动或按钮翻页。G 打开目录，N 看备注，L 打开“看变体”，C 打开“看代码”，Esc 关闭弹窗。“重看本节”返回本节第一幅。HTML 内嵌全部画面、交互和备注，可单文件离线播放。出处链接按仓库相对路径打开。

## 一拍是怎样算出来的

在给定的图和局部函数下，把刚要处理时刻 $\theta$ 的[切面](../../tide-learning-note.md#82-切面状态)记作 $Q_\theta$。它包含时刻、节点记忆、区域历史和在途消息。本拍的外部输入为 $I_\theta$，端口输出记录为 $O_\theta$。只观察输出和继续状态时，[逐拍程序](../../examples/one_tick.py)实现

$$
(Q_{\theta+1},O_\theta)=\operatorname{tick}(\mathrm{spec},Q_\theta,I_\theta).
$$

1. 将本拍外部输入与到期消息按节点归组。非空的节点才准备。零是一份输入。
2. 各节点按约定的读取方式作报告。每个非空区域只看带节点名的报告、时刻和自己的历史，交回入选集合、每个候选的控制与新历史。用评分比较只是其中一种选法。
3. 每个候选按本区规则确定本次快照，另算下次状态。只有入选者读本次快照求完整输出。下一状态不能依赖这次完整输出。
4. 逐边和逐端口决定是否给值。端口本拍可读，沿边的消息至少晚一拍。没有到达的节点保持原状。

这给出[共同篇 §6.3](../../tide-learning-note.md#63-按逻辑时间递归)的一个可执行读法。它复用已有的类型与局部函数，省去完整事件记录和部分校验。要看每次准备、选择、快照和发送，查[参考程序](../../examples/positive_delay_graph_reference.py)的 `run_window`。

在仓库根目录运行 `python3 20-tide-decentralized-neural-network/examples/one_tick.py`。默认算例的输出依次是时间 $3$ 的 $5$ 和时间 $7$ 的 $3/4$。[9.4](index.html#9.4) 的 `early_output` 在一拍直达图上只改出口。收到直达值时输出原值加旧记忆。每次有到达都把记忆换成本拍支路贡献之和，空和为零。仅支路到达时端口缺席。这样时间 $2$ 输出 $2$，时间 $3$ 保存贡献，时间 $6$ 输出 $3$。

## 沿用同一张图

[共同教材 §5.6](../../tide-learning-note.md#56-将开篇的计算写成局部函数)给出从 $\sqrt3$ 到 $3\sqrt3$、再到 $6-\sqrt3$ 的计算。[构造课](../../constructions/building-a-network-learning-note.md)写出输入 $2,0$ 时出口怎样留下份额，再改变其中一处。[两通路算例](../../instances/conditional-compositions.md#5-局部用完一个门跨区再保留一份强度)补齐第 8 节连接示意所需的函数。8.3 只说明连法，完整实例另有自己的输入和局部函数。

想核对两次输入，可以随时打开“看变体”。它使用构造课的四节点图，固定在时间 $1,5$ 送入两项。第 6 节、7.2–7.4、8.1–8.2、10.1 打开对应配置。其余画面从构造课 §2.3 的甲开始，9.4 的新出口单独在“看代码”中提供。重置回到甲。

- 从 [6.2](index.html#6.2) 打开，把支路发送从 $(c,z)$ 换成 $(1,cz)$。第一次都输出 $5$，第二次输出从 $3/4$ 变成 $1$。表里能看到第一次留下的 $q$。
- 从 [6.4](index.html#6.4) 打开，把 $v$ 的写入改成仅获选时写。第二项输出从 $1/4$ 变成 $-5/4$。
- 从 [8.1](index.html#8.1) 打开，把直达边从一拍改回两拍。时间 $2,3$ 的两次输出合回时间 $3$ 的一次输出。
- 从 [10.1](index.html#10.1) 打开，切回两条支路都收到输入。入选者仍为 $u$，评分和控制分别列在节点旁。比较控制的分母和输出。

六项设置共有 240 种组合。[计算程序](workbench.py)在构建时调用[四节点求值](../../examples/four_node_checks.py)，比较整段与切分继续。另将短程序与参考程序逐拍对照，检查每个切面和端口输出。两者共用局部函数。展开“核对规则与符号”可查固定条件。图中合成算例只说明计算方式。[结尾的实测数据](../../records/reviews/2026-12-28-language-model-signals.md#2-两个具有不同用途的结果)是 R5 阶段回传中保留全窗注意力的条件容量参照。

[分步图集](../../figures/README.md#逐步展开的四节点图)提供独立 SVG。Transformer、[显式残差 MoE](../../instances/explicit-residual-moe.md) 与 HB 另存作对照图，沿用各自的符号与取值。

## 小修改

地址末尾的 `#2.2` 对应第 2 节第 2 幅，即 PDF 第 9 页。可用编号或标题定位。替换一幅图时留意前后两幅中仍在使用的节点、符号与颜色。

| 改动 | 维护入口 |
|---|---|
| 讲述与转场 | [讲稿](script.md) |
| 标题、计算、结论、备注、引用与顺序 | [content.py](content.py) 的 `SLIDES`，每幅有唯一 ID |
| 图形、边与标注 | [绘图源](../../figures/src/design_introduction.py) 的 `four_node` 或相应辅助函数 |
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
