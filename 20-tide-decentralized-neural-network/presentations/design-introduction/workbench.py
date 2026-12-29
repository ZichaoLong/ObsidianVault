"""Finite choices for the offline presentation, evaluated by the four-node reference."""

from dataclasses import replace
from fractions import Fraction
from itertools import product
from math import exp, isclose

from four_node_checks import inputs, network
from positive_delay_graph_reference import run_partitioned
from one_tick import check_steps


# Default values reproduce §2.3 of the construction course (message A).
FIELDS = (
    ('xs', '输入顺序', (('zero', '2，0'), ('negative', '2，−2'))),
    ('delay', '直达边', (('2', '2 拍'), ('1', '1 拍'))),
    ('rule', '分发与选择', (('winner', '独立打分，选一人或全退'), ('joint', '共同查询，选一人或全退'),
                         ('quad', '二次分配，总量 1'), ('skip', '入口只发直达'),
                         ('upper', '只给上路，独立打分'))),
    ('payload', '支路发送', (('pair', '保留系数 (c, z)'), ('packed', '先乘 (1, cz)'))),
    ('private', 'v 的记忆', (('none', '不保存'), ('all', '每次收到都写'), ('active', '仅获选时写'))),
    ('remember', 'm 的记忆', (('on', '保留 q'), ('off', '不保存'))),
)


def number(value):
    """Show exact small rationals and mark non-rational approximations."""
    if isinstance(value, float):
        nearest = Fraction(value).limit_denominator(64)
        if not isclose(value, nearest, abs_tol=1e-10, rel_tol=0):
            return f'≈{value:.3f}'.replace('-', '−')
        value = nearest
    return str(value).replace('-', '−')


def trial(xs, delay, rule, payload, private, remember):
    values = (Fraction(2), Fraction(-2 if xs == 'negative' else 0))
    spec = network(delay=int(delay), rule='winner' if rule in ('skip', 'upper') else rule,
                   distribute=rule != 'skip', packed=payload == 'packed',
                   private=private != 'none', adopt=private != 'active',
                   remember=remember == 'on')
    if rule == 'upper':
        original = spec.full

        def upper_only(v, state, time, h, control):
            sent, outputs = original(v, state, time, h, control)
            if v == 's':
                sent.pop('sv')
            return sent, outputs

        spec = replace(spec, full=upper_only)
    check_steps(spec, inputs(values), 8)
    whole = run_partitioned(spec, inputs(values), (0, 8))
    # Includes the cut just before a direct arrival, plus an empty segment.
    assert whole == run_partitioned(spec, inputs(values), (0, 2, 3, 4, 4, 6, 8))
    trace, right = whole
    assert not right.pending
    entries = []
    for i, t in enumerate((2, 6)):
        controls = [number(trace.controls[v, t]) if (v, t) in trace.controls else '—'
                    for v in ('u', 'v')]
        # Reconstruct the score used in this example from the actual reports.
        reports, scores = {}, {}
        candidates = trace.candidates['pair', t]
        for v in candidates:
            datum = trace.descriptors[v, t]
            if rule == 'joint':
                d, k = datum
                query = Fraction(sum(trace.descriptors[n, t][1] for n in candidates), len(candidates))
                reports[v] = f'd = {number(d)}, k = {k}'
                scores[v] = f'log {number(d)}' if d != 1 else '0'
                if query*k:
                    scores[v] = (scores[v]+' + ' if d != 1 else '') + number(query*k)
            else:
                d = datum
                reports[v] = 'd = '+number(d)
                scores[v] = 'log '+number(d) if d != 1 else '0'
        packets = {msg.edge[0]: list(map(number, msg.value))
                   for msg in trace.messages if msg.send == t and msg.edge in ('um', 'vm')}
        active = trace.active.get(('pair', t), ())
        assert set(packets) == set(active)
        arrivals = []
        for output in trace.outputs:
            b = output.time
            if b not in (t, t+1):
                continue
            a, r = trace.contents['m', b]
            q, next_q = trace.states['m', b], trace.states['m', b+1]
            assert isclose(output.value, a+q)
            assert isclose(next_q, q/2+r if remember == 'on' else 0)
            arrivals.append([b, *map(number, (a, r, q, output.value, next_q))])
        entries.append(dict(x=number(values[i]), active=active, controls=controls, packets=packets,
                            reports=reports, scores=scores,
                            p=number(trace.states['v', t+1]), arrivals=arrivals))
    return entries


def cases():
    grid = {','.join(k): trial(*k) for k in product(*([v for v, _ in items] for _, _, items in FIELDS))}

    def readings(options):
        return [(t, out) for row in grid[options] for t, _, _, _, out, _ in row['arrivals']]

    assert readings('zero,2,winner,pair,none,on') == [(3, '5'), (7, '3/4')]
    assert readings('zero,2,winner,packed,none,on') == [(3, '5'), (7, '1')]
    assert readings('zero,1,winner,pair,none,on') == [(2, '2'), (3, '3'), (6, '3/4')]
    assert readings('negative,2,winner,pair,all,on')[-1] == (7, '1/4')
    assert readings('negative,2,winner,pair,active,on')[-1] == (7, '−5/4')
    assert readings('zero,2,quad,pair,none,on')[0] == (3, '9/2')
    assert readings('zero,2,joint,pair,none,on')[0] == (3, number(6/(3+exp(2))))
    assert readings('zero,2,skip,pair,all,on') == [(3, '2'), (7, '0')]
    assert readings('zero,2,upper,pair,none,on') == [(3, '6'), (7, '1')]
    return grid
