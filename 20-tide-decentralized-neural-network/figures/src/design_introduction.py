"""Native SVG figures for the design introduction.

The four-node series follows the common chapter and the construction course.
The standalone HB states use instance §2: b=2, h=1, n=3, offsets={0,1}. The explicit
residual diagram uses instances/explicit-residual-moe.md and checked traces
supplied by build.py. Transformer is a pre-norm structural illustration.
"""
from html import escape
from pathlib import Path

INK = '#193d46'
MUTED = '#677e82'
BLUE = '#327bb1'
GREEN = '#267b5c'
GOLD = '#bd7c25'
BOX = '#eef2ef'

REGIONS = {
    'I': (58, 152, 164, 264, '入口 I', [228, 298, 368]),
    'L': (354, 36, 164, 208, '左区 L', [104, 164, 224]),
    'R': (354, 340, 164, 208, '右区 R', [408, 468, 528]),
    'E': (650, 152, 164, 264, '出口 E', [228, 298, 368]),
}
POSITIONS = {f'{r}{s}': (x + w / 2, ys[s]) for r, (x, y, w, h, label, ys) in REGIONS.items() for s in range(3)}
EDGES = [(f'{a}{s}', f'{b}{(s+d)%3}') for a, b in [('I','L'),('I','R'),('L','E'),('R','E')] for s in range(3) for d in (0,1)]
ROUTES = [dict(I=0,L=0,R=1,E=1), dict(I=1,L=1,R=2,E=1)]


def text(x, y, value, size=22, fill=INK, anchor='middle', weight=500):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>'


def start(label, width=900, height=580):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label, quote=True)}" font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif"><defs><marker id="arrow-blue" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L6 3L0 6" fill="none" stroke="{BLUE}" stroke-width="1.6"/></marker><marker id="arrow-ink" markerWidth="10" markerHeight="10" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L7 4L0 8" fill="none" stroke="{INK}" stroke-width="1.6"/></marker></defs>'


def snapshot(round_index, level):
    route = ROUTES[round_index]
    candidate = {f'I{s}' for s in range(3)} if level >= 1 else set()
    active = {f'I{route["I"]}'} if level >= 2 else set()
    used = []
    if level >= 3:
        used += [(a,b) for a,b in EDGES if a in active and a.startswith('I')]
        candidate |= {b for a,b in used}
        active |= {f'L{route["L"]}', f'R{route["R"]}'}
    if level >= 4:
        used += [(a,b) for a,b in EDGES if a in active and a[0] in 'LR']
        candidate |= {b for a,b in used}
        active.add(f'E{route["E"]}')
    return candidate, active, used


def graph(stage='neighbors'):
    states = {'regions':(0,0), 'neighbors':(0,0), 'input0':(0,1), 'select0':(0,2), 'middle0':(0,3), 'exit0':(0,4), 'output0':(0,5), 'memory0':(0,0), 'input1':(1,1), 'select1':(1,2), 'middle1':(1,3), 'output1':(1,5)}
    r, level = states[stage]
    candidate, active, used = snapshot(r, level)
    remembered = set(candidate)
    if r == 1 or stage == 'memory0':
        remembered |= snapshot(0,4)[0]
    highlighted = [(a,b) for a,b in EDGES if a == 'I0'] if stage == 'neighbors' else used
    parts = [start(f'HB 三层图，{stage}，本轮累计候选 {len(candidate)}，Full {len(active)}，内部消息 {len(used)}')]
    parts.append(f'<g data-candidates="{len(candidate)}" data-full="{len(active)}" data-messages="{len(used)}">')
    for region, (x,y,w,h,label,ys) in REGIONS.items():
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{BOX}" stroke="#d4dfd9"/>')
        parts.append(text(x+w/2,y+29,label,21,INK,weight=650))
    if stage != 'regions':
        for a,b in EDGES:
            x1,y1=POSITIONS[a]; x2,y2=POSITIONS[b]
            parts.append(f'<path d="M{x1+21} {y1} C{x1+135} {y1} {x2-135} {y2} {x2-23} {y2}" fill="none" stroke="#bbc9c7" stroke-width="1.5" opacity=".58"/>')
        for a,b in highlighted:
            x1,y1=POSITIONS[a]; x2,y2=POSITIONS[b]
            parts.append(f'<path class="message-edge" data-edge="{a}-{b}" d="M{x1+21} {y1} C{x1+135} {y1} {x2-135} {y2} {x2-25} {y2}" fill="none" stroke="{BLUE}" stroke-width="3.5" marker-end="url(#arrow-blue)"/>')
    for node,(x,y) in POSITIONS.items():
        if node in candidate:
            parts.append(f'<circle cx="{x}" cy="{y}" r="27" fill="none" stroke="{BLUE}" stroke-width="2"/>')
        fill = GOLD if node in active else '#fafbf8'
        stroke = GOLD if node in active else '#8caaa5'
        parts.append(f'<circle data-node="{node}" data-active="{str(node in active).lower()}" cx="{x}" cy="{y}" r="20" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
        parts.append(text(x,y+7,node[1],22,'#ffffff' if node in active else INK,weight=650))
        if node in remembered:
            parts.append(f'<rect x="{x+23}" y="{y+17}" width="10" height="10" rx="2" fill="{GREEN}"/>')
        if stage=='memory0' and node=='I1':
            parts.append(f'<circle cx="{x}" cy="{y}" r="29" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    if level >= 1:
        for s in range(3):
            x,y=POSITIONS[f'I{s}']
            parts.append(f'<path d="M10 {y} H{x-32}" fill="none" stroke="{BLUE}" stroke-width="2.6" marker-end="url(#arrow-blue)"/>')
        parts.append(text(138,448,'h₀ = +1' if r==0 else 'h₁ = −1',24,BLUE,weight=650))
    if level >= 5:
        x,y=POSITIONS['E1']
        parts.append(f'<path d="M{x+32} {y} H888" fill="none" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrow-blue)"/>')
        parts.append(text(735,448,'O₀ = +1' if r==0 else 'O₁ = −1',24,BLUE,weight=650))
    parts.append('</g></svg>')
    return ''.join(parts)


def chain():
    p=[start('熟悉的顺序计算：输入、两次计算、输出',1050,220)]
    for i,(label,small) in enumerate([('输入','h'),('计算','f₁'),('计算','f₂'),('输出','y')]):
        x=28+i*270
        p.append(f'<rect x="{x}" y="38" width="185" height="132" rx="18" fill="{BOX}" stroke="#c9d8d2"/>')
        p.append(text(x+92,91,label,27));p.append(text(x+92,136,small,29,BLUE))
        if i<3:p.append(f'<path d="M{x+195} 104H{x+252}" stroke="{INK}" stroke-width="2" marker-end="url(#arrow-ink)"/>')
    return ''.join(p)+'</svg>'


def expansion():
    p=[start('有限入口和出口，经有界邻域逐步扩散与收拢',1000,390)]
    layers=[[195],[110,280],[60,150,240,330],[110,280],[195]]
    for l in range(4):
        for i,y in enumerate(layers[l]):
            targets=[i*2,i*2+1] if l<2 else [i//2]
            for j in targets:
                if j>=len(layers[l+1]):continue
                y2=layers[l+1][j];x=80+l*210
                p.append(f'<path d="M{x+19} {y}C{x+105} {y} {x+105} {y2} {x+191} {y2}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    for l,ys in enumerate(layers):
        for y in ys:
            p.append(f'<circle cx="{80+l*210}" cy="{y}" r="18" fill="{INK if l in (0,4) else "#f7f8f3"}" stroke="{INK}" stroke-width="2"/>')
    p += [text(80,378,'固定入口',21),text(920,378,'固定出口',21),text(500,378,'多跳传播 · 示意图',21,MUTED)]
    return ''.join(p)+'</svg>'


def box(x, y, w, h, title, detail='', color=INK, fill=BOX):
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{color}" stroke-width="1.7"/>']
    p.append(text(x+w/2, y+(h/2+8 if not detail else h/2-3), title, 23, color, weight=650))
    if detail:
        p.append(text(x+w/2, y+h/2+24, detail, 18, MUTED))
    return ''.join(p)


def wire(path, color=BLUE, dashed=False):
    dash = 'stroke-dasharray="6 5"' if dashed else ''
    marker = 'arrow-ink' if color == INK else 'arrow-blue'
    return f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2.5" {dash} marker-end="url(#{marker})"/>'


def transformer():
    p = [start('Pre-norm Transformer block：Norm、Attention、Add、Norm、FFN、Add；两条显式残差旁路', 1320, 420)]
    p.append('<rect x="105" y="40" width="1040" height="300" rx="20" fill="none" stroke="#9bb2ac" stroke-dasharray="8 6"/>')
    p.append(text(625, 73, '一个完整 Transformer block（pre-norm 示意）', 23, MUTED))
    for a,b in [(60,130),(260,310),(490,536),(584,650),(780,830),(1010,1056),(1104,1260)]:
        p.append(wire(f'M{a} 240H{b}'))
    p += [box(130,200,130,80,'Norm'),box(310,200,180,80,'Attention'),
          box(650,200,130,80,'Norm'),box(830,200,180,80,'FFN / MoE')]
    for x in (560,1080):
        p.append(f'<circle cx="{x}" cy="240" r="24" fill="#f7f6f0" stroke="{INK}" stroke-width="2"/>')
        p.append(text(x,248,'+',30))
        p.append(text(x,307,'Add',21,MUTED))
    p.append(wire('M90 240V110H560V214',INK))
    p.append(wire('M615 240V145H1080V214',INK))
    p += [text(40,247,'h',27,BLUE),text(1230,218,'输出',22,BLUE),
          text(615,277,'x',24,BLUE),text(330,132,'保留 h',20,INK),text(910,128,'保留 x',20,INK),
          text(625,395,'节点边界可以覆盖整个 block，也可以继续拆开内部计算。',26,INK)]
    return ''.join(p)+'</svg>'


def number(value):
    return str(value).replace('-', '−')


def moe(stage='roles', trace=None):
    """One stable geometry; route/values are rendered from the checked model."""
    numeric = trace is not None
    mapped = stage != 'roles'
    complete = stage in ('result','history1','history2','phases')
    computed = stage in ('contributions','result','history1','history2','phases')
    selected = set(trace['active']) if numeric else set()
    p = [start('显式 residual MoE：分发、区域选择、专家贡献、加权和、残差相加',900,560)]
    if numeric:
        p.append(f'<g data-example="explicit-residual" data-expert-full="{len(selected) if computed else 0}" data-output="{number(trace["output"]) if complete else "pending"}">')
    else:
        p.append('<g>')
    p.append('<rect x="286" y="50" width="295" height="424" rx="18" fill="#eef2ef" stroke="#b6c8c1"/>')
    p.append(text(434,78,'专家区域 · 最多激活 2 个' if mapped else '三个候选专家',20,INK,weight=650))
    p.append(box(326,96,214,58,'区域选择' if mapped else '选择专家',
                 'SelStep → A、aᵢ' if mapped else '集合 A · 权重 aᵢ',GOLD,'#f4ead8'))
    # Gold dashed control path, separate from blue payload paths.
    p.append(f'<path d="M326 125H303V409" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="5 5"/>')
    for y in (217,307,397):
        p.append(f'<path d="M303 {y}H326" stroke="{GOLD}" stroke-width="2" stroke-dasharray="5 5"/>')
    p.append(box(40,240,154,92,'分发 S' if mapped else '分发输入','x = '+number(trace['input']) if numeric else '当前表示 x'))
    for i,y in enumerate((192,282,372),1):
        node=f'E{i}'
        active = not numeric or node in selected
        color = GOLD if numeric and active else INK if not numeric else MUTED
        detail = f'E{str(i).translate(str.maketrans("123","₁₂₃"))}(x) · 返回贡献'
        if numeric:
            detail = ('变换值 '+number(trace['values'][node])) if computed and active else ('已选 · a = '+number(trace['weights'][node])) if active else '未选 · 跳过 Full'
        p.append(box(326,y,214,68,f'专家 E{str(i).translate(str.maketrans("123","₁₂₃"))}',detail,color,'#f4ead8' if numeric and active else '#fafbf8'))
        p.append(wire(f'M194 286C250 286 255 {y+50} 324 {y+50}'))
        shade = BLUE if active and (computed or not numeric) else '#bcc9c6'
        dash = 'stroke-dasharray="5 5"' if not active else ''
        p.append(f'<path d="M540 {y+36}H622C647 {y+36} 647 {218+i*15} 659 {218+i*15}" fill="none" stroke="{shade}" stroke-width="2.5" {dash}/>')
        if computed and active:
            p.append(text(610,y+22,number(trace['weighted'][node]),21,BLUE,weight=650))
    p.append('<rect x="648" y="170" width="220" height="296" rx="18" fill="none" stroke="#b6c8c1"/>')
    p.append(text(758,197,'合并节点 M' if mapped else '合并贡献与基线',21,INK,weight=650))
    p.append(box(661,220,194,77,'贡献求和 Σ', 'r = '+number(trace['contribution']) if complete else 'r = Σ aᵢ Eᵢ(x)'))
    p.append(wire('M758 298V368'))
    p.append(f'<circle cx="758" cy="395" r="26" fill="#f7f6f0" stroke="{INK}" stroke-width="2"/>')
    p += [text(758,404,'+',32),text(812,377,'Add',20,MUTED)]
    p.append(wire('M116 333V500H758V423',INK))
    p.append(text(400,525,'残差旁路：x'+(' = '+number(trace['input']) if numeric else '')+(' · 时延 2' if mapped else ''),22,INK))
    p.append(wire('M784 395H898'))
    p.append(text(809,447,'y = '+number(trace['output']) if complete else 'y = x + r',24,BLUE,weight=650))
    if mapped:
        p.append(text(124,214,'θ = 1 + 3t',19,MUTED))
        p.append(text(434,465,'θ = 2 + 3t',19,MUTED))
        p.append(text(758,153,'θ = 3 + 3t',19,MUTED))
    p.append('</g></svg>')
    return ''.join(p)


if __name__=='__main__':
    from pathlib import Path
    folder=Path(__file__).resolve().parents[1]/'design-introduction'
    folder.mkdir(exist_ok=True)
    for name in ['regions','neighbors','input0','select0','middle0','exit0','output0','memory0','input1','select1','middle1','output1']:
        (folder/f'hb-{name}.svg').write_text(graph(name))
    (folder/'sequential.svg').write_text(chain())
    (folder/'bounded-propagation.svg').write_text(expansion())


def candidate_address():
    """Only edges pointing into a selected subtree carry a message."""
    p = [start('词项 5 选地址 01。候选内对当前表示打分，第一项获选。')]
    p.append(text(216, 43, '先看词项', 25, INK, weight=700))
    p.append(text(662, 43, '再看当前表示', 25, INK, weight=700))
    p.append(text(216, 80, '5 除以 4 的余数为 1', 20, MUTED))
    p.append(text(662, 80, 'x = 1     ·     只选一项', 20, MUTED))
    p.append(box(12, 249, 92, 82, '入口', '5', BLUE, '#eef6fa'))
    for i, y in enumerate((190, 390)):
        tone = BLUE if not i else '#a7b6b8'
        p.append(wire(f'M104 290 L156 {y}', tone) if not i else
                 f'<path d="M104 290 L156 {y}" stroke="{tone}" stroke-width="2" fill="none"/>')
        p.append(box(160, y-32, 70, 64, str(i), color=tone))
        for bit in (0, 1):
            cy = y-49+98*bit
            hot = i == 0 and bit == 1
            color = BLUE if hot else '#a7b6b8'
            p.append(wire(f'M230 {y} L312 {cy}') if hot else
                     f'<path d="M230 {y} L312 {cy}" stroke="{color}" stroke-width="2" fill="none"/>')
            p.append(box(316, cy-31, 82, 62, f'{i}{bit}', color=color,
                         fill='#deeff8' if hot else '#f7f8f6'))
    p.append(wire('M398 239 H460'))
    p.append('<rect x="465" y="115" width="424" height="360" rx="14" fill="#f3f6f4"/>')
    for col, label in enumerate(('编号','分数','指数','执行')):
        p.append(text(510+108*col, 156, label, 19, MUTED))
    for i, row in enumerate([('1','1','2','是'),('2','−1','1/2','—'),
                             ('3','0','1','—'),('4','0','1','—')]):
        y=221+68*i
        if not i:
            p.append('<rect x="478" y="182" width="398" height="60" rx="10" fill="#faecd6"/>')
        for col, value in enumerate(row):
            p.append(text(510+108*col, y, value, 25, GOLD if not i else INK, weight=650))
    p.append(text(450, 535, '四个分数共用一个分母      2 ÷ (2 + 1/2 + 1 + 1) = 4/9', 26, INK, weight=650))
    return ''.join(p)+'</svg>'


def entrance_memory():
    p = [start('同一个入口持有历史。两次更新得到基础值 4 和负 1。')]
    for step, y in enumerate((128, 394)):
        p.append(text(30, y-84, f'位置 {step}', 22, MUTED, 'start', 650))
        p.append(box(26, y-47, 130, 94, '输入', ('2','−1')[step], BLUE))
        p.append(wire(f'M156 {y} H212'))
        p.append(box(215, y-56, 194, 112, ('q′ = 2','q′ = 0')[step],
                     ('b = 2 + 2','b = −1 + 0')[step], GREEN, '#e3f2e9'))
        p.append(wire(f'M409 {y} H477'))
        p.append(box(480, y-47, 206, 94, ('选第一项','选第二项')[step],
                     ('2 × 4 = 8','−(−1) / 2 = 1/2')[step], GOLD, '#fff3dc'))
        p.append(wire(f'M686 {y} H738'))
        p.append(box(742, y-47, 136, 94, ('12','−1/2')[step],
                     ('4 + 8','−1 + 1/2')[step], INK))
        p.append(wire(f'M375 {y+56} V{y+97} H810 V{y+49}',INK))
        p.append(text(600,y+125,('基础值 4','基础值 −1')[step],19,INK))
    p.append(wire('M270 184 V335',INK))
    p.append(text(249,260,'保留 2',22,GREEN,'end',650))
    p.append(text(249,291,'下次先减半',19,GREEN,'end'))
    return ''.join(p)+'</svg>'


def lane_exchange():
    p = [start('两条通路在两轮之间交换。各自保留本路值，再加一半邻路值。')]
    for x,label in [(110,'第一轮出口'),(487,'第二轮入口'),(680,'第二轮出口')]:
        p.append(text(x,55,label,21,MUTED))
    for i, y in enumerate((175,399)):
        p.append(box(26,y-51,166,102,f'通路 {i}',('2','3')[i],BLUE,'#eaf4fb'))
        p.append(wire(f'M192 {y} H398',INK))
        target = 399 if not i else 175
        p.append(wire(f'M192 {y+(25 if not i else -25)} L398 {target+(-25 if not i else 25)}'))
        p.append(box(400,y-51,174,102,('3.5','4')[i],('2 + 3/2','3 + 2/2')[i],GREEN,'#ebf5ea'))
        p.append(wire(f'M574 {y} H616'))
        p.append(box(620,y-51,120,102,('7','12')[i],('乘 2','乘 3')[i],GOLD,'#fff3dc'))
        p.append(wire(f'M740 {y} H836 V{(243 if not i else 331)}',INK))
    p.append(box(787,246,98,82,'19','合并',INK))
    p.append(text(289,155,'本路',20,INK))
    p.append(text(289,438,'本路',20,INK))
    p.append(text(450,529,'关闭交换时，第二轮输出为 4 和 9，合并得到 13。',23,INK))
    return ''.join(p)+'</svg>'


# The talk uses one board. The older diagrams above remain standalone references.
NAVY, SEA, RUST, LEAF = '#172d48', '#006f98', '#a94816', '#007555'
LIGHT, EMPTY = '#8e9ba8', '#bdc8cf'
POINTS = {'s': (138, 256), 'u': (470, 98), 'v': (470, 414), 'm': (802, 256)}
FIVE = ('su', 'sv', 'sm', 'um', 'vm')


def _tag(x, y, value, size=25, color=NAVY, *, math=False, bold=False):
    family = 'Georgia, DejaVu Serif, serif' if math else 'Noto Sans CJK SC, Microsoft YaHei, sans-serif'
    weight = 700 if bold else 500
    return (f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" '
            f'font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'font-style="{"italic" if math else "normal"}">{escape(value)}</text>')


def _node(x, y, name, chosen=False, radius=42):
    col = RUST if chosen else NAVY
    fill = '#ffdb91' if chosen else '#fff'
    return (f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="{col}" stroke-width="3.5" fill="{fill}"/>'
            + _tag(x, y+radius*.31, name, int(radius*.96), NAVY, math=True, bold=True))


def _edge(start, end, color, kind='send', gap=46):
    x, y = start
    u, v = end
    length = ((u-x)**2 + (v-y)**2)**.5
    a, b = (u-x)/length, (v-y)/length
    x, y, u, v = x+gap*a, y+gap*b, u-gap*a, v-gap*b
    dashed = ' stroke-dasharray="7 9"' if kind == 'off' else ''
    width = 4.5 if kind == 'send' else 3
    part = f'<path d="M{x} {y}L{u-12*a} {v-12*b}" stroke="{color}" stroke-width="{width}"{dashed}/>'
    return part + (f'<path d="M{u} {v}l{-16*a-7*b} {-16*b+7*a}l{14*b} {-14*a}Z" fill="{color}"/>')


def _memory(x, y, label):
    return (f'<rect x="{x-88}" y="{y-27}" width="176" height="48" rx="12" '
            f'stroke="{LEAF}" stroke-width="2" fill="#dcf3e7"/>'
            + _tag(x, y+5, label, 23, LEAF, bold=True))


def _two_layers():
    parts = []
    for dx, name, suffix in [(0, '第一段', ''), (530, '第二段', '′')]:
        pts = {n: (dx+x, y) for n, x, y in (
            ('s', 43, 256), ('u', 205, 125), ('v', 205, 387), ('m', 367, 256))}
        parts += [_tag(dx+205, 45, name, 25, bold=True),
                  f'<rect x="{dx+134}" y="66" width="142" height="380" rx="46" '
                  'fill="#fff2d9" stroke="#cf8a41" stroke-width="2" stroke-dasharray="7 6"/>']
        for edge in FIVE:
            parts.append(_edge(pts[edge[0]], pts[edge[1]],
                               EMPTY if edge == 'vm' else SEA, 'off' if edge == 'vm' else 'send', 34))
        for n, (x, y) in pts.items():
            parts.append(_node(x, y, n+suffix, n == 'u', 31))
        parts += [_tag(dx+205, 232, '2 拍', 21), _tag(dx+205, 494, '支路 1 + 1 拍', 22)]
    return ''.join(parts + [_edge((367, 256), (573, 256), LEAF, gap=34),
                             _tag(470, 229, '连接 1 拍', 22, LEAF, bold=True),
                             _tag(470, 304, '3x', 30, SEA, math=True)])


def _parallel_lanes():
    parts = []
    # Each small diamond abbreviates the same four nodes, before selection.
    for y in (134, 386):
        for x in (185, 755):
            pts = {'s': (x-151, y), 'u': (x, y-82), 'v': (x, y+82), 'm': (x+151, y)}
            parts.append(f'<rect x="{x-48}" y="{y-114}" width="96" height="228" rx="38" '
                         'fill="#fff2d9" stroke="#c77928" stroke-width="2" stroke-dasharray="6 6"/>')
            for edge in FIVE:
                parts.append(_edge(pts[edge[0]], pts[edge[1]], '#648399', 'ready', 29))
            for name, pos in pts.items():
                parts.append(_node(*pos, name, radius=25))
        parts.append(_edge((336, y), (604, y), SEA, gap=29))
    for src, dst in ((134, 386), (386, 134)):
        if src == 386:
            parts.append('<circle cx="470" cy="260" r="10" fill="#fffdf8"/>')
        parts.append(_edge((336, src), (604, dst), LEAF, gap=29))
    parts.extend((_tag(470, 103, '本路 · 结果', 24, SEA, bold=True),
                  _tag(470, 433, '本路 · 结果', 24, SEA, bold=True),
                  _tag(313, 265, '邻路 · 强度与结果', 21, LEAF, bold=True),
                  _tag(627, 265, '邻路 · 强度与结果', 21, LEAF, bold=True)))
    return ''.join(parts)


def _manual(name, *, y=0, first_half=False):
    """The textbook owns these drawings. Embed their original SVG, including the viewBox."""
    svg = (Path(__file__).resolve().parents[1]/'manual'/f'{name}.svg').read_text().strip()
    if first_half:
        upper, marker, _ = svg.partition('<g data-phase="uf">')
        if not marker:
            raise ValueError('Missing boundary between region choice and state adoption')
        svg = upper + '</svg>'
    # The outer image describes what is visible at this step.
    return svg.replace('<svg ', f'<svg y="{y}" aria-hidden="true" ', 1)


def _first_edges(detour):
    parts = [_manual('detour' if detour else 'signal', y=0 if detour else 136),
             '<path d="M138 400H802" fill="none" stroke="#a9b5b9" stroke-width="2"/>']
    for i, (x, what) in enumerate([(138, '发出'), (470, '上路加倍' if detour else '在途中'),
                                    (802, '两份同到' if detour else '收到')]):
        parts += [f'<circle cx="{x}" cy="400" r="7" fill="{SEA}"/>',
                  _tag(x, 374, '时间 '+str(i), 22, '#516278'), _tag(x, 449, what, 24, SEA, bold=True)]
    return ''.join(parts)


def _on_edge(name, value, *, silent=False):
    """Time and packet share a label centred on the edge, including a non-send."""
    x, y = {'su': (282, 187), 'sv': (282, 325), 'um': (659, 188), 'vm': (659, 324)}[name]
    ink = '#55687b' if silent else SEA
    width = 186 if len(value) > 2 else 148 if value else 100
    a = x-width/2
    parts = [f'<g data-label="{name}">',
             f'<rect x="{a}" y="{y-27}" width="{width}" height="54" rx="18" '
             f'fill="{"#f4f6f7" if silent else "#e5f4fa"}" stroke="{ink}" stroke-width="2"/>',
             _tag(a+42 if value else x, y+9, '1 拍', 24, SLATE if silent else NAVY)]
    if value:
        parts += [f'<path d="M{a+83} {y-16}v32" stroke="#9bbac6" stroke-width="2"/>',
                  _tag(x+41, y+9, value, 23 if silent else 27, ink, math=not silent, bold=True)]
    return ''.join(parts)+'</g>'


VIOLET = '#654098'
SLATE = '#415976'
TINT = {SEA: '#e5f4fa', LEAF: '#e0f3e9', RUST: '#fff0d6',
        VIOLET: '#f0eafa', SLATE: '#e9eff3', NAVY: '#eaf0f3'}


def _left(x, y, value, size=25, color=NAVY, *, bold=False):
    return _tag(x, y, value, size, color, bold=bold).replace('anchor="middle"', 'anchor="start"')


def _box(x, y, width, height, color, radius=14):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
            f'fill="{TINT[color]}"/>')


def _track(rows):
    """Match the concrete trace to the same four rows in the evaluator."""
    lines = []
    for i, (color, title, source, result) in enumerate(rows):
        y = 8+126*i
        lines += [_box(18, y, 906, 110, color), _left(47, y+65, title, 30, color, bold=True),
                  _left(252, y+43, source, 24, SLATE),
                  _left(252, y+84, result, 27, NAVY, bold=True)]
    return ''.join(lines)


def _compare_columns(title, left, right, rows):
    items = [_left(20, 54, title, 29, NAVY, bold=True)]
    for j, (name, col) in enumerate(((left, SEA), (right, VIOLET))):
        x = 225+353*j
        items += [_box(x, 90, 337, 75, col), _tag(x+168, 139, name, 27, col, bold=True)]
    for i, (label, a, b) in enumerate(rows):
        y = 220+i*81
        items += [_left(25, y, label, 26, SLATE), _tag(393, y, a, 27, SEA, bold=True),
                  _tag(746, y, b, 27, VIOLET, bold=True),
                  f'<path d="M22 {y+25}H914" stroke="#cdd7dc" stroke-width="2"/>']
    return ''.join(items)


def _payload_record():
    items = [_node(69, 78, 'u', True, 36), _node(866, 78, 'm', radius=36),
             _edge((69, 78), (866, 78), SEA, gap=42),
             _tag(470, 55, '边 u → m   ·   时延 1 拍', 28, NAVY, bold=True),
             _left(32, 157, '一条内部消息', 27, SLATE, bold=True),
             _tag(794, 157, '时间 2 到达', 26, SLATE)]
    for x, width, title, value, color in (
            (26, 220, '发送时间 η', '时间 1', SLATE),
            (260, 210, '边 e', 'u → m', SLATE),
            (484, 430, '载荷', '(w, z)', SEA)):
        items += [_box(x, 182, width, 128, color), _tag(x+width/2, 226, title, 25, color),
                  _tag(x+width/2, 282, value, 34, color, bold=True)]
    for x, what, value in ((493, '强度字段 w', '取控制 cᵤ'), (805, '内容字段 z', '取内容 zᵤ')):
        items += [f'<path d="M698 310V334H{x}V361" stroke="{SEA}" stroke-width="3" fill="none"/>',
                  _box(x-115, 360, 230, 120, SEA), _tag(x, 403, what, 25, SEA),
                  _tag(x, 453, value, 29, SEA, bold=True)]
    items += [_left(30, 400, '评分 ℓ 留在区域内', 26, VIOLET, bold=True),
              _left(30, 449, '边和发送时刻也可查', 26, SEA, bold=True)]
    return ''.join(items)


def _handoff():
    # Keep labels on both sides when a number changes its role.
    entries = [
        (SEA, '到达支路', '两路输入', 'x = 2'),
        (VIOLET, '节点报告', 'dᵤ = 3', 'dᵥ = 1'),
        (VIOLET, '区域评分', 'ℓᵤ = log 3', 'ℓᵥ = 0'),
        (RUST, '激活与控制', 'A = {u}', 'cᵤ = 3/4，cᵥ = 0'),
        (NAVY, '上路加工', 'zᵤ = 2x = 4', '下路不算内容'),
        (SEA, '沿边发送', '强度 w = 3/4', '内容 z = 4'),
    ]
    lines = []
    for i,(color, title, a, b) in enumerate(entries):
        y = 12+i*84
        lines += [_box(20, y, 900, 72, color, 12), _left(48, y+47, title, 27, color, bold=True),
                  _left(334, y+47, a, 27, color), _left(602, y+47, b, 27, color)]
    return ''.join(lines)


def _cut():
    items = [_left(26, 52, '切面 3   ·   时间 3 还没有处理', 31, NAVY, bold=True)]
    for x, label in ((156, '时间 1'), (454, '时间 2'), (814, '时间 3')):
        items.append(_tag(x, 128, label, 26, SLATE))
    items += [f'<path d="M692 96V382" stroke="{LEAF}" stroke-width="3" stroke-dasharray="8 7"/>',
              _node(156, 214, 's', radius=33), _node(454, 337, 'u', True, 33),
              _node(814, 214, 'm', radius=33), _edge((156,214),(814,214),SEA,gap=39),
              _edge((454,337),(814,214),SEA,gap=39),
              _tag(440, 194, '原值 x = 2', 28, SEA, bold=True),
              _tag(305, 355, '带权载荷', 26, SEA),
              _tag(506, 394, '强度 w = 3/4     内容 z = 4', 25, SEA, bold=True),
              _box(22, 428, 894, 74, LEAF),
              _tag(468, 477, '出口旧记忆 q = 0      ·      两条在途消息      ·      区域历史固定', 25, LEAF, bold=True)]
    return ''.join(items)


def _interfaces():
    return _track([
        (SEA, 'P   候选', '本拍到达、节点旧状态',
         'Agg 汇合输入　 Upd 提议更新　 Read 提交报告'),
        (RUST, 'S   区域', '本区报告、区域历史',
         'SelStep 选出节点、分配控制、更新历史'),
        (LEAF, 'U   候选', '先按入选结果和区域规则，从旧状态与提议中取快照',
         'Next 读旧状态、快照、内容、入选与否和控制'),
        (SEA, 'F   入选者', '本次快照、本地内容、自己的控制',
         'Full 逐边、逐端口决定是否给值及给什么值'),
    ])


def _control():
    # Keep the scores and the decision in the region. Only the pair is sent along u → m.
    items = []
    for x, name in ((240, 'u'), (700, 'v')):
        items += [_node(x, 47, name, radius=35),
                  _edge((x, 86), (x, 154), VIOLET, gap=0),
                  _left(x+19, 129, '报告 x', 27, VIOLET, bold=True)]
    items += [_box(44, 155, 852, 138, RUST),
              _tag(470, 206, '区域比较评分　 ℓᵤ > ℓᵥ', 29, VIOLET, bold=True),
              _tag(470, 262, '选 u，按两人的评分分配系数', 29, RUST, bold=True),
              _edge((240, 294), (240, 392), RUST, gap=0),
              _left(260, 354, '控制  cᵤ', 27, RUST, bold=True),
              _node(240, 438, 'u', True), _node(802, 438, 'm'),
              _edge((240, 438), (802, 438), SEA),
              _box(392, 400, 258, 76, SEA, 22),
              _tag(521, 449, '载荷  (cᵤ, 2x)', 30, SEA, bold=True)]
    return ''.join(items)


def _fold():
    items = ['<path d="M470 48V472" stroke="#cad6dc" stroke-width="2"/>']
    for x, name, layered in ((0, '一次收拢', False), (470, '逐步收拢', True)):
        items.append(_tag(x+235, 52, name, 30, NAVY, bold=True))
        left = [(x+61, y) for y in (126, 207, 288, 369)]
        mid = [(x+229, y) for y in (166, 329)]
        out = (x+402, 248)
        for i, pt in enumerate(left):
            items += [_edge(pt, mid[i//2] if layered else out, SEA, gap=33),
                      _node(*pt, 'abcd'[i], radius=27)]
        if layered:
            for i, pt in enumerate(mid):
                items += [_edge(pt, out, LEAF, gap=33), _node(*pt, 'uv'[i], radius=27)]
        items += [_node(*out, 'm', radius=27),
                  _tag(x+235, 464, '4 路 → 2 路 → 1 路' if layered else '4 路 → 1 路',
                       28, LEAF if layered else SEA, bold=True)]
    return ''.join(items)


def _local_choices():
    # The left two regions operate at different locations. Each winner sends
    # to both members of the next region. Dashes indicate available alternatives.
    points = {'s': (58, 256), 'a': (252, 81), 'b': (252, 181),
              'c': (252, 331), 'd': (252, 431), 'u': (606, 197), 'v': (606, 315), 'm': (867, 256)}
    items = []
    for x, y, h in ((252, 16, 230), (252, 266, 230), (606, 129, 254)):
        items.append(f'<rect x="{x-70}" y="{y}" width="140" height="{h}" rx="35" '
                     'fill="#fff2d9" stroke="#c77928" stroke-width="2.5" stroke-dasharray="8 8"/>')
    for key in ('sa','sb','sc','sd','au','av','bu','bv','cu','cv','du','dv','um','vm'):
        on = key[0] in 'sadu'
        items.append(_edge(points[key[0]], points[key[1]], SEA if on else EMPTY,
                           'send' if on else 'off', gap=37))
    for k, point in points.items():
        items.append(_node(*point, k, k in 'adu', radius=32))
    items += [_tag(606, 80, '两路汇入，再选一人', 28, RUST, bold=True),
              _tag(606, 451, '各区只看两份报告', 26, NAVY, bold=True),
              _tag(58, 197, '展开', 23, SEA), _tag(867, 197, '读出', 23, SEA)]
    return ''.join(items)


def _columns():
    items = [_left(30, 45, '出口 m 收到的消息', 30, NAVY, bold=True),
             _box(463, 127, 190, 310, RUST)]
    for i, label in enumerate(('时间 1', '时间 2', '时间 3')):
        items.append(_tag(340+218*i, 111, label, 26, SLATE, bold=True))
    for idx, (title, values, color) in enumerate((
            ('直达边', ('x', 'y', '—'), SEA),
            ('经 u 或 v', ('—', '2x', '−y'), VIOLET),
            ('输出 o', ('x', '2x + y', '−y'), LEAF))):
        y = 188+108*idx
        items.append(_left(48, y, title, 27, color, bold=True))
        for col, value in enumerate(values):
            items.append(_tag(340+218*col, y, value, 32, color if value!='—' else '#81919f',
                              math=value!='—', bold=True))
    items += ['<path d="M30 345H910" stroke="#79919e" stroke-width="2"/>',
              _tag(470, 492, '横线表示这一拍没有这一路的消息', 23, SLATE)]
    return ''.join(items)


def _stream():
    """Unroll only paths reaching m. One tick per arrow, even on a curved path."""
    xs = (70, 270, 470, 670, 870)
    items = [_edge((17, 55), (928, 55), LIGHT, 'ready', gap=0),
             f'<circle cx="{xs[2]}" cy="403" r="48" fill="{TINT[LEAF]}"/>']
    for t, x in enumerate(xs):
        ink = LEAF if t == 2 else SLATE
        items += [_tag(x, 35, f'时间 {t}', 25, ink, bold=True),
                  f'<circle cx="{x}" cy="55" r="6" fill="{ink}"/>']

    items += [_edge((641, 106), (739, 106), SEA, gap=0),
              _left(758, 115, '直达　1 拍', 25, SEA, bold=True),
              _edge((641, 158), (678, 158), VIOLET, gap=0),
              f'<circle cx="690" cy="158" r="9" stroke="{RUST}" stroke-width="2" fill="#ffdb91"/>',
              _edge((702, 158), (739, 158), VIOLET, gap=0),
              _left(758, 167, '经支路　2 拍', 25, VIOLET, bold=True)]

    def signal(x, y, value, color, highlight):
        return (_box(x-30, y-21, 60, 42, color, 12) +
                _tag(x, y+9, value, 27, color, math=True, bold=highlight))

    for t, (h, winner, z) in enumerate((('x', 'u', '2x'), ('y', 'v', '−y'), ('x', 'u', '2x'))):
        x, branch = xs[t], xs[t+1]
        # Slope and colour distinguish s → m from s → winner → m.
        fast = SEA if t == 1 else '#6495ab'
        slow = VIOLET if t == 0 else '#927eb1'
        items += [_edge((x, 153), (branch, 403), fast, gap=34),
                  signal(x+100, 278, h, SEA, t == 1),
                  f'<path d="M{x+34} 156 C{x+108} 156 {x+146} 174 {x+176} 226" '
                  f'stroke="{slow}" stroke-width="4.5" fill="none"/>',
                  _edge((x+176, 226), (branch-14, 247), slow, gap=0),
                  f'<path d="M{branch+13} 309 C{branch+44} 374 {branch+89} 400 {branch+144} 400" '
                  f'stroke="{slow}" stroke-width="4.5" fill="none"/>',
                  _edge((branch+144, 400), (branch+166, 400), slow, gap=0),
                  signal(branch+81, 387, z, VIOLET, t == 0),
                  _node(x, 153, 's', radius=29),
                  _tag(x-20, 102, '输入', 23, SLATE),
                  _tag(x+25, 103, h, 30, NAVY, math=True, bold=True),
                  _node(branch, 278, winner, True, 29)]
    items.append(_tag(72, 487, '出口读数', 24, LEAF, bold=True))
    for t, out in enumerate(('x', '2x+y', 'x−y', '2x'), 1):
        x = xs[t]
        if t == 2:
            items.append(_box(x-72, 454, 144, 51, LEAF))
        items += [_node(x, 403, 'm', radius=29),
                  _tag(x, 489, out, 31, LEAF, math=True, bold=True)]
    return ''.join(items)


def _region_graph():
    # Keep the three regions aligned in both views. Route the direct edge
    # around the pair so that it cannot be mistaken for an edge into {u,v}.
    left, middle, right = 226, 532, 838
    points = {'s': (left, 109), 'u': (middle, 57),
              'v': (middle, 161), 'm': (right, 109)}
    parts = [_tag(72, 119, '节点图', 29, NAVY, bold=True),
             _tag(72, 379, '区域图', 29, NAVY, bold=True),
             '<path d="M18 281H922" stroke="#cad6dc" stroke-width="2"/>']
    for x, height in ((left, 100), (middle, 204), (right, 100)):
        parts.append(f'<rect x="{x-55}" y="{109-height//2}" width="110" height="{height}" '
                     f'rx="44" stroke="#c77928" stroke-width="2.5" stroke-dasharray="8 7" fill="{TINT[RUST]}"/>')
    for edge in ('su', 'sv', 'um', 'vm'):
        parts.append(_edge(points[edge[0]], points[edge[1]], SEA, gap=36))
    for node, pos in points.items():
        parts.append(_node(*pos, node, radius=31))

    for x, name in ((left, '入口区'), (middle, '中间区'), (right, '出口区')):
        parts += [_box(x-78, 326, 156, 86, RUST, 27),
                  _tag(x, 379, name, 29, RUST, bold=True)]
    for x, end in ((left, middle), (middle, right)):
        parts.append(_edge((x+79, 369), (end-79, 369), SEA, gap=0))

    for y, base in ((145, 242), (414, 484)):
        parts += [f'<path d="M{left} {y}V{base-26}q0 26 26 26H{right-26}q26 0 26 -26V{y+12}" '
                  f'stroke="{SEA}" stroke-width="4" fill="none"/>',
                  f'<path d="M{right} {y}l-8 16h16Z" fill="{SEA}"/>',
                  _box(middle-61, base-22, 122, 44, SEA),
                  _tag(middle, base+9, '直达', 24, SEA, bold=True)]
    return ''.join(parts)


def _two_schedules():
    items = []
    for y, heading, shared in ((36, '每段后都合并，再分开', True), (289, '两条通路各走两段，最后合并', False)):
        items.append(_left(34, y, heading, 28, NAVY, bold=True))
        a, b = y+68, y+173
        left, right = (64, y+119), (873, y+119)
        center = (470, y+119)
        for top in (a, b):
            start, end = (244, top), (696, top)
            items.extend((_edge(left, start, SEA, gap=31), _edge(end, right, SEA, gap=31)))
            if shared:
                items.extend((_edge(start, center, RUST, gap=34), _edge(center, end, RUST, gap=34)))
            else:
                items.append(_edge(start, end, LEAF, gap=34))
            items += [_node(*start, 'a' if top==a else 'b', radius=29),
                      _node(*end, 'u' if top==a else 'v', radius=29)]
        items += [_node(*left, 's', radius=28), _node(*right, 'm', radius=28)]
        if shared:
            items.extend((_node(*center, 'g', radius=30), _tag(470, y+53, '公共表示', 24, RUST, bold=True)))
        else:
            items.append(_tag(470, y+128, '分别保留', 25, LEAF, bold=True))
    items.append('<path d="M25 254H915" stroke="#bcc8cf" stroke-width="2"/>')
    return ''.join(items)


def _dependency():
    # The upper row needs only the previous state and this tick's choice.
    # Grouping the two calls to Full must preserve their distinct snapshots.
    items = [_left(30, 48, '先沿时间算出 u 的记忆', 29, NAVY, bold=True),
             _box(22, 353, 896, 143, SEA)]
    for i, (h, active, p) in enumerate((('x', True, 'x'), ('y', False, 'x'), ('x', True, '2x'))):
        x = 151+319*i
        items += [_tag(x, 115, f'时间 {i+1}　收到 {h}', 25, SLATE),
                  _box(x-121, 145, 242, 125, LEAF),
                  _tag(x, 190, '入选，累加' if active else '落选，保留', 25, LEAF, bold=True),
                  _tag(x, 243, 'p = '+p, 33, LEAF, math=True, bold=True)]
        if i < 2:
            items.append(_edge((x+122, 208), (x+195, 208), LEAF, gap=0))
        if active:
            items += [_edge((x, 271), (x, 353), SEA, gap=0),
                      _left(x+19, 321, '快照', 23, SEA),
                      _tag(x, 413, f'时间 {i+1} 发出', 25, SEA),
                      _tag(x, 469, '4x' if i else '2x', 34, SEA, math=True, bold=True)]
    items += [_tag(470, 416, '再一起算两次 F', 27, SEA, bold=True),
              _tag(470, 463, '各自的快照乘 2', 25, SEA)]
    return ''.join(items)


def _explanation(stage):
    if stage == 'paths':
        return _manual('choice')
    if stage == 'parents':
        return _manual('second-parent')
    if stage == 'fold':
        return _fold()
    if stage == 'local':
        return _local_choices()
    if stage == 'test':
        return _two_schedules()
    if stage == 'separate':
        return _dependency()
    if stage in ('prepare', 'states'):
        if stage == 'states':
            return _manual('psuf')
        return (_manual('psuf', first_half=True)
                + _box(33, 302, 874, 84, VIOLET)
                + _tag(470, 355, '两人各自保留本地内容和候选更新', 27, VIOLET, bold=True)
                + _box(33, 411, 874, 84, RUST)
                + _tag(470, 464, '区域留下新历史，把决定和各自的控制交回去', 26, RUST, bold=True))
    if stage == 'recall':
        return _compare_columns('区域记住赢家，节点 v 记住上次的输入', '第一次', '第二次', [
            ('两份报告', 'x 与 x', 'x 与 x'), ('区域选择', '首次选 u', '上次选 u，换 v'),
            ('v 的旧记忆', 'p = 0', 'p = x'), ('v 发给 m', '未发送', '−x + p = 0')])
    if stage == 'tick':
        return _interfaces()
    if stage == 'control':
        return _control()
    if stage == 'overlap':
        return _columns()
    if stage == 'batch':
        return _stream()
    if stage == 'theorem':
        return _region_graph()
    if stage == 'envelope':
        return _payload_record()
    if stage == 'fields':
        return _handoff()
    if stage == 'packing':
        return _compare_columns('同一份控制 cᵤ = 3/4，同一份内容 zᵤ = 4',
                                '保留系数', '先乘再装入', [
                                    ('强度字段 w', 'w = cᵤ = 3/4', 'w = 1'),
                                    ('内容字段 z', 'z = zᵤ = 4', 'z = cᵤzᵤ = 3'),
                                    ('留下的记忆', 'q′ = 3/4', 'q′ = 1'),
                                    ('下一次输出', 'o = 3/4', 'o = 1')])
    if stage == 'bindings':
        return _track([(SEA, '图和端口', '沿哪条边发，何时到达，在哪儿读出', '边 e 时延 δ，时间 η 发，η + δ 到'),
                       (LEAF, '节点', '读取本地到达、自己的状态和本区交给它的控制', '准备报告、确定状态、逐边给值'),
                       (VIOLET, '区域', '读取本区报告与区域历史', '给出入选集合、各人控制和新历史'),
                       (SLATE, '起点与终点', '指定初态、参数、输入日程与读出办法', '区间记录和下一段的起始状态')])
    if stage == 'evaluate':
        return _track([(VIOLET, 'P   准备', '每个候选用本地接收和允许读取的状态', 'Agg 聚合，Upd 提议更新，Read 报告'),
                       (RUST, 'S   选择', '每个非空区域只选一次', 'SelStep 返回激活集合 A、控制和新历史'),
                       (LEAF, 'U   定状态', '为每个候选确定本次快照，再算下一状态', '快照选提议或旧值，Next 留给下次'),
                       (SEA, 'F   加工', '仅对 A 中的节点，用本次快照和控制', 'Full 逐边、逐端口给值，允许缺席')])
    if stage == 'resume':
        return _cut()
    if stage == 'defer':
        return _track([(SEA, '时间 2', '第一项直达，旧记忆 q = 0', '输出 o = 2 + 0，留下 q′ = 0'),
                       (LEAF, '时间 3', '仅支路到达，贡献 wz = 3', '没有输出，留下 q′ = 3'),
                       (SLATE, '时间 4、5', '出口没有收到消息', '记忆 q 保持为 3'),
                       (SEA, '时间 6', '第二项直达，值为零', '输出 o = 0 + 3，留下 q′ = 0')])
    if stage == 'subset':
        return _compare_columns('同一张图，只有入口的发送规则不同', '两边都送', '只送上路', [
            ('实际候选', 'u 与 v', '只有 u'), ('支路准备', '两次', '一次'),
            ('入选集合', 'A = {u}', 'A = {u}'), ('控制的分母', 'dᵤ + dᵥ = 4', 'dᵤ = 3')])
    return None


def four_node(stage):
    """Native SVG, 940 × 520. Keep the original endpoints as the graph expands."""
    explanation = _explanation(stage)
    label = {
        'parents': 's 看不到 r 发给 u 的 y。比较 x+y 与 x，赢家取决于 y 的正负。',
        'fold': '四条通路一次合并或分两层两两合并',
        'local': '两处分别选出 a 与 d，汇合后 u 与 v 再作选择',
        'prepare': 'u 和 v 分别报告收到的和，区域比较后同分选 u',
        'states': 'u 和 v 都确定本次快照与下次状态，只有 u 加工并发送',
        'recall': 'v 落选时记住输入，第二次获选就能使用它',
        'overlap': '时间二，上一项的上路结果与下一项的直达值相遇',
        'batch': '沿时间展开三次输入 x、y、x。第一项经 u 送来的 2x 与第二项直达的 y 在时间 2 汇入 m。出口依次给出 x、2x+y、x−y、2x',
        'theorem': '上图把节点 s、节点对 u 和 v、节点 m 分别圈在三个区域里。下图入口区连向中间区和出口区，中间区连向出口区，沿箭头走不回原处',
        'test': '两条通路在中间汇合后再分开，或保持分开直到最后才合并',
        'separate': '节点 u 入选、落选、入选，记忆依次为 x、x、2x。取两次入选的快照合批加倍，结果为 2x、4x',
        'tick': '每个候选用 Agg、Upd、Read 准备，区域用 SelStep 选择，候选定快照再用 Next 确定下次状态，入选者做 Full',
        'envelope': '一条消息由发送时间、边和载荷决定，带权载荷有强度和内容两个字段',
        'fields': '同一信号从报告到评分、控制和边上载荷的过程',
        'packing': '两个载荷有相同乘积，留下的记忆不同',
        'bindings': '固定图、节点、区域、初始状态和输入输出规则',
        'evaluate': '按准备、区域选择、状态采用和完整输出逐拍求值',
        'resume': '两条消息将在时间三到达，时间三之前都要保存',
        'defer': '直达触发输出，迟到的支路贡献只更新记忆',
        'subset': '同一激活集合，不同候选集合和分母',
        'control': '两份报告都是 x，区域比较评分后选择 u，给它系数。u 把系数和加倍的内容作为数对传给 m',
        'line': '一条从 s 到 m 的直达边',
        'detour': '直达边和经过 u 的支路',
        'layers': '两个四节点图串联',
        'lanes': '并行的两条通路在两段之间交换消息',
    }.get(stage, '入口 s、候选 u 与 v、汇合点 m 的消息图')
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 520" width="940" height="520" '
             f'role="img" aria-label="{label}">']
    if explanation is not None:
        return ''.join(parts)+explanation+'</svg>'
    if stage in ('line', 'detour'):
        return ''.join(parts)+_first_edges(stage == 'detour')+'</svg>'
    if stage == 'lanes':
        return ''.join(parts)+_parallel_lanes()+'</svg>'
    if stage == 'layers':
        return ''.join(parts)+_two_layers()+'</svg>'

    off, chosen, pending = set(), set(), set()
    if stage in ('settle', 'compare', 'play', 'window', 'share', 'scores'):
        pending.update(('um', 'vm'))
        if stage in ('share', 'scores'):
            chosen.add('u')
    elif stage in ('zero', 'adopt', 'joint'):
        off.add('um')
        chosen.add('v')
    elif stage == 'allocation':
        chosen.update('uv')
    elif stage in ('address', 'remember', 'later'):
        off.update(('um', 'vm'))
        if stage == 'address':
            off.update(('su', 'sv'))
    else:
        off.add('vm')
        chosen.add('u')

    # The narrow band groups the two candidates, never the outer endpoints.
    parts.append('<rect x="320" y="12" width="300" height="488" rx="56" fill="#fff2d9" '
                 'stroke="#c77928" stroke-width="2.2" stroke-dasharray="8 8"/>')
    parts.append(_tag(470, 43, '共同选择', 21, RUST, bold=True))
    for edge in FIVE:
        kind = 'off' if edge in off else 'ready' if edge in pending else 'send'
        color = EMPTY if edge in off else LIGHT if edge in pending else SEA
        parts.append(f'<g data-edge="{edge}" data-status="{kind}">'
                     + _edge(POINTS[edge[0]], POINTS[edge[1]], color, kind) + '</g>')

    parts += [_edge((12, 256), (92, 256), SEA, gap=0),
              _edge((848, 256), (928, 256), SEA if not pending or stage == 'play' else LIGHT, gap=0)]
    for name, (x, y) in POINTS.items():
        parts.append(f'<g data-node="{name}">'+_node(x, y, name, name in chosen)+'</g>')
    incoming = 'x'
    parts += [_tag(48, 233, incoming, 32, SEA, math=True), _tag(888, 233, 'o', 32, SEA, math=True)]
    short = stage in ('timing', 'solution', 'later')
    direct = '1' if short else '2'
    reports = {
        'scores': ('ℓᵤ = log(1 + √3)', 'ℓᵥ = 0'),
        'winner': ('选中 u', 'v 落选'), 'zero': ('u 落选', '改选 v'),
        'cost': ('提交报告，再加倍', '只提交报告'),
        'write': ('控制 cᵤ = 3/4', 'v 落选'),
        'share': ('控制 cᵤ = √3 − 1', '控制 cᵥ = 0'),
        'carry': ('控制 cᵤ = √3 − 1', 'v 落选'),
        'remember': ('评分 ℓᵤ = 0', '评分 ℓᵥ = 0'),
        'private': ('选中 u', 'v 提出 p + x'),
        'adopt': ('u 落选', '控制 cᵥ = 3/4'),
        'compare': ('报告 dᵤ = 3，kᵤ = 0', '报告 dᵥ = 1，kᵥ = 2'),
        'joint': ('评分 ℓᵤ = log 3', '评分 ℓᵥ = 2'),
        'later': ('评分 ℓᵤ = 0', '评分 ℓᵥ = 0'),
        'allocation': ('控制 cᵤ = 3/4', '控制 cᵥ = 1/4'),
        'address': ('没有候选', ''), 'settle': ('时刻 4t + 2', '时刻 4t + 2'),
    }
    upper, lower = reports.get(stage, ('', ''))
    for y, value in [(185, upper), (343, lower)]:
        if value:
            color = VIOLET if value.startswith(('评分','报告','ℓ')) else LEAF if stage=='settle' else RUST
            parts.append(_tag(470, y, value, 21 if len(value)>10 else 23, color, bold=True))

    # Only the payload travels on an edge. Name both fields, even at zero.
    values = {
        'winner': ('x', '发 2x', ''), 'zero': ('x', '', '发 −x'), 'cost': ('x', '发 2x', ''),
        'timing': ('x', '发 2x', ''), 'later': ('x = 0', '', ''),
        'feedback': ('x', '发 2x', ''), 'write': ('x = 2', ('3/4', '4'), ''),
        'carry': ('x', '发乘积 cᵤ zᵤ', ''),
        'remember': ('x = 0', '', ''), 'private': ('x = 2', ('3/4', '4'), ''),
        'adopt': ('x = −2', '', ('3/4', '−x + p')),
        'allocation': ('x = 2', ('3/4', '4'), ('1/4', '−2')), 'address': ('x = 2', '', ''),
        'solution': ('x = 2', ('3/4', '4'), ''), 'joint': ('x = 2', '', ('cᵥ', '−2')),
        'inlet': ('x', '发 2x', ''), 'scores': ('x', '', ''),
        'share': ('x', '', ''), 'compare': ('x = 2', '', ''),
    }
    base, top, bottom = values.get(stage, ('', '', ''))
    ink = RUST if short else SEA
    width = 216 if '=' in base else 148 if base else 108
    left = 470-width/2
    parts += [f'<rect x="{left}" y="229" width="{width}" height="54" rx="19" '
              f'fill="{"#fff0d6" if short else "#e5f4fa"}" stroke="{ink}" stroke-width="2"/>',
              '<g data-delay="sm">'+_tag(left+43 if base else 470, 265, direct+' 拍',
                                          25, RUST if short else NAVY, bold=short)+'</g>']
    if base:
        parts += [f'<path d="M{left+85} 239v34" stroke="#94bdce" stroke-width="2"/>',
                  _tag(511, 266, base, 25 if '=' in base else 30, SEA, math=True)]
    for edge in ('su', 'sv'):
        show_x = stage in ('winner', 'zero', 'cost', 'timing', 'scores', 'share', 'feedback')
        parts.append(_on_edge(edge, 'x' if show_x else '', silent=edge in off))
    for edge, value in (('um', top), ('vm', bottom)):
        if isinstance(value, tuple) or value == '发乘积 cᵤ zᵤ':
            # A leader terminates on the sending edge, never on a nearby node.
            x, y = (709, 212) if edge == 'um' else (709, 300)
            y0 = 34 if edge == 'um' else 391
            end = y0+86 if edge == 'um' else y0
            parts += [_on_edge(edge, ''), f'<path d="M{x} {y}L781 {end}" stroke="{SEA}" stroke-width="2.5"/>',
                      f'<circle cx="{x}" cy="{y}" r="5" fill="{SEA}"/>', _box(668, y0, 249, 86, SEA)]
            if isinstance(value, tuple):
                w, z = value
                parts += [_left(687, y0+34, '强度 w = '+w, 23, SEA, bold=True),
                          _left(687, y0+69, '内容 z = '+z, 23, SEA, bold=True)]
            else:
                parts.append(_tag(792, y0+52, value, 26, SEA, bold=True))
        else:
            absent = edge in off
            label = '未发送' if absent else value.removeprefix('发 ')
            parts.append(_on_edge(edge, label, silent=absent))
    if stage == 'play':
        parts += ['<g data-live="x">'+_tag(654, 237, 'x = 2', 26, SEA, bold=True)+'</g>',
                  '<g data-live="p">'+_memory(470, 490, '私有 p')+'</g>',
                  '<g data-live="q">'+_memory(832, 373, '记忆 q')+'</g>']
    if stage == 'feedback':
        parts += [f'<path d="M802 303V470Q802 503 770 503H170Q138 503 138 470V307" '
                  f'stroke="{LEAF}" fill="none" stroke-width="4.5"/>',
                  f'<path d="M130 318L138 301L146 318Z" fill="{LEAF}"/>',
                  _box(172, 452, 258, 52, LEAF), _tag(301, 487, '回边 1 拍　送 3x', 25, LEAF, bold=True)]
    if stage == 'settle':
        parts += [_tag(119, 365, '4t + 1', 27, LEAF, bold=True),
                  _tag(826, 385, '4t + 3', 27, LEAF, bold=True)]
    if stage in ('write', 'remember', 'private', 'adopt', 'solution', 'later'):
        parts.append(_memory(832, 373, {'remember': 'q = 3/4', 'later': 'q = 3/4',
                                         'adopt': 'q = 3/4'}.get(stage, '记忆 q')))
    if stage == 'window':
        parts += [_memory(115, 348, '入口 KV'), _tag(68, 412, '时间 1', 21, LEAF),
                  _tag(177, 412, '时间 5', 21, LEAF), _tag(68, 455, '值 1', 26, LEAF, bold=True),
                  _tag(177, 455, '值 0', 26, LEAF, bold=True)]
    if stage == 'inlet':
        parts.append(_memory(112, 350, '入口的和'))
    if stage in ('private', 'adopt'):
        parts.append(_memory(470, 490, '私有 p'))
    return ''.join(parts)+'</svg>'
