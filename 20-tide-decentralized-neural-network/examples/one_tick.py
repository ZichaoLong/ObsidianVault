"""共同篇 §5–8 的教学实现。复用 Spec，返回继续状态和端口输出。

前提是合法规格、完整切面、恰属本拍的全部外部输入、无副作用的局部函数。
省去规格校验和完整事件记录。需要完整记录时用参考程序 run_window。
"""

from positive_delay_graph_reference import (
    Continuation, Message, Output, atom_key, initial_continuation, run_window,
)


def tick(spec, left, external):
    t = left.cut
    q = left.node_state
    next_q, history = q.copy(), left.selector_history.copy()
    edges = spec.edge_map()
    inbox = {v: [] for v in spec.nodes}
    pending, outputs = [], []

    # 按本拍到达归组。时间未到的留在路上，载荷为零的照收。
    for item in external:
        inbox[spec.input_target[item.port]].append(item)
    for msg in left.pending:
        edge = edges[msg.edge]
        if msg.send + edge.delay == t:
            inbox[edge.target].append(msg)
        else:
            pending.append(msg)

    for region, members in spec.region_nodes.items():
        # P  节点只用自己的输入和状态，按声明的模式报告。
        h, proposal, reports = {}, {}, {}
        for v in members:
            if inbox[v]:
                arrivals = tuple(sorted(inbox[v], key=atom_key))
                h[v] = spec.agg(v, t, arrivals)
                proposal[v] = spec.update(v, q[v], t, h[v])
                reports[v] = spec.read(v, q[v], proposal[v], t, h[v])

        # S  区域只拿到报告。空区域沿用原来的历史。
        if not reports:
            continue
        active, control, history[region] = spec.select(region, history[region], t, reports)

        for v in reports:
            # U  本次用哪个状态，下一次留下什么，分开计算。
            chosen = v in active
            use_new = spec.observe_all[region] or chosen
            now = proposal[v] if use_new else q[v]
            next_q[v] = spec.next_state(v, q[v], now, t, h[v], chosen, control[v])

            # F  只给获选者求完整输出。缺席坐标不出现在字典里。
            if chosen:
                sent, readout = spec.full(v, now, t, h[v], control[v])
                pending.extend(Message(t, e, value) for e, value in sent.items())
                outputs.extend(Output(t, p, value) for p, value in readout.items())

    pending.sort(key=lambda m: (m.send + edges[m.edge].delay, m.edge, m.send))
    right = Continuation(t+1, next_q, history, tuple(pending))
    return right, tuple(sorted(outputs))


def check_steps(spec, external, stop):
    """相同规格、相同局部函数，两种逐拍程序逐切面比较。"""
    state = reference = initial_continuation(spec)
    for t in range(stop):
        this_tick = [e for e in external if e.time == t]
        trace, reference = run_window(spec, reference, this_tick, t+1)
        state, outputs = tick(spec, state, this_tick)
        assert state == reference and outputs == trace.outputs, (t, state, outputs)


def early_output():
    """拓展例子。沿用一拍直达图，只换出口。"""
    from dataclasses import replace
    from four_node_checks import network

    base = network(delay=1)

    def agg(v, t, arrivals):
        if v != "m":
            return base.agg(v, t, arrivals)
        direct = [a.value for a in arrivals if a.edge == "sm" and not isinstance(a.value, tuple)]
        pairs = [a.value for a in arrivals if a.edge in ("um", "vm") and isinstance(a.value, tuple)]
        branch = sum(w*z for w, z in pairs)
        return bool(direct), sum(direct), branch

    def next_state(v, old, now, t, h, chosen, control):
        return h[2] if v == "m" else base.next_state(v, old, now, t, h, chosen, control)

    def full(v, now, t, h, control):
        if v != "m":
            return base.full(v, now, t, h, control)
        has_direct, value, _ = h
        return {}, {"out": value + now} if has_direct else {}

    return replace(base, agg=agg, next_state=next_state, full=full)


def check_early_output():
    from fractions import Fraction
    from four_node_checks import inputs
    from positive_delay_graph_reference import run_partitioned

    spec = early_output()
    external = inputs([Fraction(2), Fraction(0), Fraction(0)])
    check_steps(spec, external, 12)
    trace, right = run_partitioned(spec, external, (0, 3, 4, 6, 8, 12))
    assert trace.outputs == (Output(2, "out", 2), Output(6, "out", 3), Output(10, "out", 0))
    assert trace.full_values["m", 3] == ({}, {})
    assert [trace.states["m", t] for t in (3, 4, 6, 7)] == [0, 3, 3, 0]
    assert not right.pending


def example():
    from fractions import Fraction
    from four_node_checks import network, inputs

    spec = network()
    external = inputs([Fraction(2), Fraction(0)])
    state = initial_continuation(spec)
    for t in range(8):
        arriving = [e for e in external if e.time == t]
        state, outputs = tick(spec, state, arriving)
        if state.cut == 3:
            print("时间 3 前的在途消息", state.pending)
        for out in outputs:
            print("时间", t, "输出", out.value, "留下 q =", state.node_state["m"])


if __name__ == "__main__":
    from four_node_checks import introductory
    from positive_delay_graph_reference import External, gated_reset_spec

    example()
    check_early_output()
    check_steps(introductory(feedback=True), [External("in", 0, 0, 2)], 10)
    for keep in (False, True):
        sample = gated_reset_spec(observe_all=keep)
        port = next(iter(sample.input_target))
        check_steps(sample, [External(port, i, 2*i, n) for i, n in enumerate((2, 0, -1))], 8)
