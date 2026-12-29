---
type: repository-guide
status: active
cssclasses: [textbook-math]
tags: [tide, presentation]
---

# Tide · 从一条边到一张网络

[开始播放](index.html#1.1) · [逐页 PDF](tide-design-introduction.pdf) · [六幅预览](preview.png) · [简短讲稿](script.md) · [讲者备注与定义出处](speaker-notes.md)

第一幅只有一条边。先让 $x=\sqrt3$ 从 $s$ 走到 $m$，再添一条能加倍的路。等有了第二种加工方法，再圈出需要共同选择的两个节点。八节共 26 幅，按同一顺序放映和阅读。每次改变都在图旁给出这一次的结果。

| 节 | PDF 页 | 沿图增加的能力 |
|---|---|---|
| [1 从一条边到四个节点](index.html#1.1) | 1–5 | 原样传递、同拍相加、选一种加工，分清零与缺席 |
| [2 改变到达的时刻](index.html#2.1) | 6–8 | 分两次处理、让相邻输入相遇、按位置对齐 |
| [3 把一次计算接到下一次](index.html#3.1) | 9–10 | 接长一段，或沿回边重复使用同一段 |
| [4 让过去参与现在](index.html#4.1) | 11–12 | 只在入口累加，或只保留最近几拍的记录 |
| [5 从选择到份额](index.html#5.1) | 13–15 | 由输入求分数，给赢家一个系数，把份额和内容一起送出 |
| [6 谁保存哪一份历史](index.html#6.1) | 16–19 | 出口读旧记忆、留新记忆，落选的节点也能保留输入 |
| [7 改变圈内的协作](index.html#7.1) | 20–23 | 在圈内共同打分、分配一单位强度，或在入口限制分发 |
| [8 把几处改动放在一起](index.html#8.1) | 24–26 | 同时改变时延与记忆，把两条通路连起来 |

方向键、空格、滑动或按钮翻页。G 打开目录，N 看备注，L 打开“看变体”，Esc 关闭弹窗。“重看本节”返回本节第一幅。HTML 内嵌全部画面、交互和备注，可单文件离线播放。出处链接按仓库相对路径打开。

## 沿用同一张图

[共同教材 §5.6](../../tide-learning-note.md#56-将开篇的计算写成局部函数)给出从 $\sqrt3$ 到 $3\sqrt3$、再到 $6-\sqrt3$ 的计算。[构造课](../../constructions/building-a-network-learning-note.md)写出输入 $2,0$ 时出口怎样留下份额，再改变其中一处。[两通路算例](../../instances/conditional-compositions.md#5-局部用完一个门跨区再保留一份强度)补齐最后一幅连接示意所需的函数。最后一幅只说明连法，完整实例另有自己的输入和局部函数。

想并排核对两次输入，可以随时打开“看变体”。它使用构造课的四节点图，固定在时间 $1,5$ 送入两项。第 6 节、7.2–7.4、8.1–8.2 打开相应配置，其余画面从构造课 §2.3 的甲开始。重置回到甲。

- 从 [6.2](index.html#6.2) 打开，把支路发送从 $(c,z)$ 换成 $(1,cz)$。第一次都输出 $5$，第二次输出从 $3/4$ 变成 $1$。表里能看到第一次留下的 $q$。
- 从 [6.4](index.html#6.4) 打开，把 $v$ 的写入改成仅获选时写。第二项输出从 $1/4$ 变成 $-5/4$。
- 从 [8.1](index.html#8.1) 打开，把直达边从一拍改回两拍。时间 $2,3$ 的两次输出合回时间 $3$ 的一次输出。

六项设置共有 192 种组合。[计算程序](workbench.py)在构建时调用[四节点求值](../../examples/four_node_checks.py)，比较整段与切分继续，离线页面按选项显示相应记录。展开“核对规则与符号”可查固定条件。图和数值只说明计算方式。

[分步图集](../../figures/README.md#逐步展开的四节点图)提供独立 SVG。Transformer、[显式残差 MoE](../../instances/explicit-residual-moe.md) 与 HB 另存作对照图，沿用各自的符号与取值。

## 小修改

地址末尾的 `#2.2` 对应第 2 节第 2 幅，即 PDF 第 7 页。可用编号或标题定位。替换一幅图时留意前后两幅中仍在使用的节点、符号与颜色。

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

按实际改动替换第一行路径，核对需要人工复查的定义、例子和图片。HTML 构建只需 Python 标准库。导出使用 Chrome、Pillow 和 Noto CJK 字体。可用 `playwright-cli` 或设置 `VAULT_CHROMIUM` 再用 Node.js 与 `playwright-core`。导出只在本机临时提供页面，检查翻页、目录、重看、备注、变体及 1600 × 900 版面与 SVG 边界。另需目视核对数字、箭头、公式和小屏阅读顺序。

产物默认不随 Git 保存。新增或改名时同步清单、引用和忽略路径，见[全仓维护约定](../../../ARTIFACTS.md)。
