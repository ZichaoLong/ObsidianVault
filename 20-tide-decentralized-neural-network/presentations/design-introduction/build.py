#!/usr/bin/env python3
"""Build the self-contained HTML, speaker notes and editable SVG figures."""
from pathlib import Path
from html import escape
import importlib.util
import inspect
import json
import re
import sys

sys.dont_write_bytecode=True

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def module(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


content=module('intro_content',HERE/'content.py')
fig=module('intro_figures',BASE/'figures/src/design_introduction.py')


model=module('intro_example',BASE/'examples/explicit_residual_moe_checks.py')
sys.path.insert(0, str(BASE/'examples'))
import four_node_checks
import workbench
import one_tick

FIRST=model.run_one()
HISTORY_FIRST=model.run_one(counts=dict.fromkeys(model.EXPERTS,0))
HISTORY_SECOND=model.run_one(counts=HISTORY_FIRST['new'],start=4)
FIGURES={f'hb-{name}': fig.graph(name) for name in (
    'regions','neighbors','input0','select0','middle0','exit0','output0',
    'memory0','input1','select1','middle1','output1')}
FIGURES.update({'candidate-address':fig.candidate_address(),
                'entrance-memory':fig.entrance_memory(),
                'lane-exchange':fig.lane_exchange()})
FIGURES.update({'sequential':fig.chain(), 'bounded-propagation':fig.expansion(),
                'transformer':fig.transformer()})
for name in ('roles','mapping','select','contributions','result','history1','history2','phases'):
    trace = None if name in ('roles','mapping') else HISTORY_SECOND if name=='history2' else HISTORY_FIRST if name in ('history1','phases') else FIRST
    FIGURES['moe-'+name]=fig.moe(name,trace)


# Keep the separate comparison illustrations available in the figure library.
FIGURES.update({'four-'+step['id']: fig.four_node(step['id'])
                for scene in content.SLIDES for step in scene['steps']})


def math_text(text):
    """A small offline subset: paired dollar spans, single-letter indices and powers."""
    spans = text.split('$')
    if len(spans) % 2 == 0:
        raise ValueError(f'Unpaired formula delimiter in {text}')
    rendered = []
    for i, span in enumerate(spans):
        span = escape(span)
        if i % 2:
            span = re.sub(r'_(\w)', r'<sub>\1</sub>', span)
            span = re.sub(r'\^(\w)', r'<sup>\1</sup>', span)
            span = span.replace('log', '<span class="roman">log</span>').replace('max', '<span class="roman">max</span>')
            span = f'<span class="math">{span}</span>'
        rendered.append(span)
    return ''.join(rendered)


def script_data(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def board(i, j, scene, stop):
    key = stop['id']
    artwork = FIGURES['four-'+key]
    steps = len(scene['steps'])
    dots = ''.join(f'<b class="{"past" if k<=j else ""}"></b>' for k in range(steps))
    lines = ''.join(f'<p>{math_text(line)}</p>' for line in stop['work'])
    return f'''<section class="frame {"active" if i==j==0 else ""}"
      data-slide="{i}" data-step="{j}" data-stop-id="{key}" aria-label="{escape(stop["title"])}">
      <header><span class="wordmark"><svg width="51" height="32" viewBox="0 0 51 32" aria-hidden="true">
        <path d="M1 22Q10 1 19 16T37 14L43 7 M13 27Q18 19 24 24T40 23L49 11"
        stroke="currentColor" fill="none" stroke-width="4" stroke-linecap="round"/></svg>Tide</span>
      <span class="chapter"><b>{i+1:02d}</b>{escape(scene['name'])}</span>
      <span class="progress">{dots}</span><span class="number">{i+1}.{j+1}</span></header>
      <h1>{math_text(stop['title'])}</h1>
      <p class="lede">{math_text(stop['lead'])}</p>
      <div class="content">
        <div class="diagram">{artwork}</div>
        <aside><div class="label">{math_text(stop['label'])}</div>
          <div class="work">{lines}</div></aside>
      </div>
      <footer class="footer"><div class="take"><span class="mark">→</span>
        <span class="thought">{math_text(stop['takeaway'])}</span></div></footer>
    </section>'''


def listing():
    # The reader sees the very functions used for the numerical checks.
    loop = escape(inspect.getsource(one_tick.tick))
    example = escape(inspect.getsource(one_tick.example))
    binding = escape(inspect.getsource(four_node_checks.network))
    early = escape(inspect.getsource(one_tick.early_output))
    return f"""<dialog id="code-dialog" aria-labelledby="code-title">
      <button class="close" data-close>关闭</button>
      <h2 id="code-title">一份规格，逐拍执行</h2>
      <p>本例在时间 1、5 输入 2、0。每次只把当拍的外部输入交给 tick，旧状态和在途消息由上次返回。换图、选择或记忆规则时，换传入的 spec。</p>
      <div class="code-intro"><strong>tick(spec, left, external) → 新切面，端口输出</strong>
        <p>切面保存下一拍时刻、节点状态、区域历史和在途消息。输入与局部函数须满足规格。沿边的值要等正时延，端口的值本拍就能读。</p></div>
      <p>在仓库根目录运行 <code>python3 20-tide-decentralized-neural-network/examples/one_tick.py</code>。将看到时间 3 前的两条在途消息，以及下面的输出。</p>
      <p class="readings">时间 3　输出 5，留下 q = 3/4<br>时间 7　输出 3/4，留下 q = 3/8</p>
      <details open><summary>推进一拍 · tick</summary>
      <p>P 节点准备，S 区域选择，U 确定本次和下次的状态，F 获选者加工。没有到达就保持原状。F 读 now，不能改读 next_q。这里用缺键表示某条边没发，零值仍保留。</p>
      <pre><code>{loop}</code></pre></details>
      <details><summary>从初始状态调用八次 · example</summary><pre><code>{example}</code></pre></details>
      <details><summary>改造出口 · 让加工结果留给下一项</summary>
      <p>把 example 里的 spec = network() 换成 spec = early_output()。时间 2 输出 2，时间 3 只保存支路贡献，时间 6 输出 3。没有到达时，tick 不调用这个节点。</p>
      <pre><code>{early}</code></pre></details>
      <details><summary>四节点图的具体函数 · network</summary>
      <p>只看默认路径时，rule 取 winner，分数为 log d。直接比较正报告 d，除以全部报告之和，与比较对数分数再做指数归一化等价。read 在本例只读本次内容。区域通过 observe_all 选择采用范围。</p>
      <pre><code>{binding}</code></pre></details>
      <p>这里展示已核对的函数体。<a target="_blank" rel="noopener" href="../../examples/one_tick.py">教学源码</a>复用仓库中的类型和局部函数，只返回继续状态与端口值。需要所有中间记录和规格检查时，见<a target="_blank" rel="noopener" href="../../examples/positive_delay_graph_reference.py">参考程序 run_window</a>。</p>
    </dialog>"""


def laboratory():
    fields = []
    for key, name, choices in workbench.FIELDS:
        options = ''.join(f'<option value="{value}">{escape(text)}</option>' for value,text in choices)
        fields.append(f'<label>{name}<select name="{key}">{options}</select></label>')
    return f'''<dialog id="lab-dialog" aria-labelledby="lab-title">
      <button class="close" data-close>关闭</button><h2 id="lab-title">构造课 · 四节点图的计算变体</h2>
      <p>时间 1、5 各送一项。支路每条边走一拍。切换第一项和第二项，查看各自的发送与接收。</p>
      <div class="trial"><form id="choices">{''.join(fields)}
        <div class="buttons">
        <button type="reset">重置</button></div></form>
        <div class="trial-right"><div class="trial-tabs"><button id="item-0">第一项</button>
          <button id="item-1">第二项</button><span id="item-time"></span></div>
          <div class="trial-view"><div id="lab-graph">{fig.four_node("play")}</div>
            <div class="summary" id="summary"></div></div>
          <div id="trial-output" aria-live="polite"></div></div></div>
      <details><summary>核对规则与符号</summary>
      <p>入口把同一份 x 直接送给 m，也发给两支路，除非指定停发。有输入的支路报告的正数 d 分别为 1 + max(x, 0) 和 1 + max(−x, 0)。独立分数是 log d。共同查询再加 Qk，两个 k 为 0 和 2，Q 是它们的平均数。</p>
      <p>选一人时只选严格正分里的最高者，同分优先 u。份额 c 按实际候选的评分取指数后归一化。二次分配用独立分数。在非负、总和为 1 的份额中，最大化各项“分数 × 份额 − log 3 × 份额平方”之和。允许两人入选，拿到正份额就发。</p>
      <p>u 的内容为 2x。v 有记忆时提出 p + x，按指定规则采用，内容为 −x 加采用后的 p，初始 p 为零。关闭记忆时内容为 −x。</p>
      <p>支路可把控制 c 和加工结果分开发，也可先乘好。出口只看收到的两个字段，强度 w 和内容 z。合计 a 是直达值加各支路的 wz，r 是收到的支路强度之和。开记忆时，q 初始为零，输出 a + q，留下 q/2 + r。没有收到任何消息时，q 原样保留。关记忆时只输出 a。缺席用横线表示。近似值保留三位小数。</p></details>
    </dialog>'''


def main():
    generated = BASE/'figures/design-introduction'
    generated.mkdir(exist_ok=True)
    print(model.check())
    print(four_node_checks.check())
    one_tick.check_early_output()
    trials = workbench.cases()
    print(f'Checked {len(trials)} combinations against tick, run_window and partitioned replay')
    for name, svg in FIGURES.items():
        (generated/f'{name}.svg').write_text(svg)
    frames, metadata = [], []
    notes = ['# Tide · 从一条边到一张网络\n', '与[讲述脚本](script.md)同一顺序。每节沿用前面已经出现的图和符号。\n']
    for i, scene in enumerate(content.SLIDES):
        notes.append(f'## {i+1}. {scene["name"]}\n')
        refs = [dict(label=content.SOURCES[k][0], href=content.SOURCES[k][1]) for k in scene['sources']]
        for j, stop in enumerate(scene['steps']):
            frames.append(board(i, j, scene, stop))
            metadata.append(dict(slide=i, step=j, title=stop['title'].replace('$',''), topic=scene['name'],
                                 notes=stop['notes'], refs=refs, id=stop['id'],
                                 preview=stop['preview']))
            notes.append(f'### {i+1}.{j+1} {stop["title"]}\n')
            notes.append(stop['notes']+'\n')
        notes.append(' · '.join(f'[{r["label"]}]({r["href"]})' for r in refs)+'\n')
    ids = {frame['id'] for frame in metadata}
    if len(ids) != len(metadata):
        raise ValueError('Each stop needs a unique id')
    css, js = (HERE/'deck.css').read_text(), (HERE/'deck.js').read_text()
    output = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light"><link rel="icon" href="data:,"><title>Tide · 从一条边到一张网络</title><style>{css}</style></head>
<body><main id="viewport"><div id="stage">{''.join(frames)}</div></main>
<nav class="controls" aria-label="演示控制">
<div class="buttons"><button id="prev" aria-label="上一步">←</button><span id="position"></span><button id="next" class="primary">下一步 →</button></div>
<div class="buttons"><button id="replay">重看本节</button>
<button id="toc">目录</button><button id="lab">看变体</button><button id="code">看代码</button><button id="notes">备注</button><button id="fullscreen">全屏</button></div></nav>
<dialog id="notes-dialog"><button class="close" data-close>关闭</button><h2 id="notes-title"></h2><p id="notes-body"></p><h3>定义出处</h3><ul id="notes-sources"></ul></dialog>
<dialog id="toc-dialog"><button class="close" data-close>关闭</button><h2>从一条边到一张网络</h2>
<p>方向键翻页，N 看备注，G 打开目录，L 查看计算变体，C 看逐拍代码。</p>
<div id="toc-list"></div></dialog>{laboratory()}{listing()}<div id="live" class="sr-only" aria-live="polite"></div>
<script id="frame-data" type="application/json">{script_data(metadata)}</script>
<script id="trial-data" type="application/json">{script_data(trials)}</script><script>{js}</script></body></html>'''
    (HERE/'index.html').write_text(output)
    (HERE/'speaker-notes.md').write_text('\n'.join(notes))
    print(f'Built {len(content.SLIDES)} scenes / {len(frames)} stops; HTML {len(output.encode()):,} bytes')


if __name__ == '__main__':
    main()
