"""Finite exact checks for local content, addressed lanes and mixed messages.

Compare the graph with a direct scalar recurrence. For the independent
position-wise check of the mixed binding, see mixed_record_checks.py.
No tensor library, device, model weights, training or external input required.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from fractions import Fraction as Q
from itertools import product
from math import exp, isclose, log, sqrt
from random import Random

from positive_delay_graph_reference import (
    Edge, External, Message, Output, Spec, run_partitioned, run_window, message_time, sum_payloads,
)


@dataclass(frozen=True)
class InputPair:
    term: int
    x: Q

    def __post_init__(self):
        if type(self.term) is not int or self.term < 0:
            raise ValueError("term must be a nonnegative integer")


@dataclass(frozen=True)
class AuxiliaryPair:
    weight: Q
    z: Q

    def __post_init__(self):
        if not 0 <= self.weight <= 1:
            raise ValueError("auxiliary weight must lie in [0,1]")


@dataclass(frozen=True)
class Case:
    kind: str
    private: str = "none"
    exchange: bool = True
    zero_packet: bool = False
    neutral: bool = False

    @property
    def shape(self):
        # Tree height, number of rounds and content nodes per bank.
        return {"address": (2, 1, 4), "memory": (0, 1, 2),
                "lanes": (1, 2, 2), "mixed": (1, 2, 2)}[self.kind]


def lane_graph(h, rounds, n, exchange=True):
    """Build nodes and their ranks independently of inputs and scoring."""
    labels, ranks, regions, edges = {}, {}, defaultdict(list), []

    def node(name, rank, kind, *args, region=None):
        assert name not in labels
        labels[name] = (kind, *args)
        ranks[name] = rank
        regions[region or name].append(name)
        return name

    def link(a, b):
        edges.append(Edge(f"{a}>{b}", a, b, ranks[b] - ranks[a]))

    starts, ends = {}, {}
    for step in range(rounds):
        for p in range(2 ** h):
            key = f"{step}.{p}"
            rank = 1 + h + 3 * step
            start = node("s"+key, rank, "start", step, p)
            end = node("m"+key, rank+2, "end", step, p)
            starts[step, p], ends[step, p] = start, end
            link(start, end)
            for i in range(1, n+1):
                e = node(f"e{key}.{i}", rank+1, "content", step, p, i,
                         region="bank"+key)
                link(start, e)
                link(e, end)
            if step:
                link(ends[step-1, p], start)
                if h and exchange:
                    neighbor = p ^ (1 << ((step-1) % h))
                    link(ends[step-1, neighbor], start)

    def tree(prefix, depth):
        if depth == h:
            return starts[0, prefix], ends[rounds-1, prefix]
        root = node(f"a{depth}.{prefix}", 1+depth, "split", depth, prefix)
        merge = node(f"z{depth}.{prefix}", 2*h+3*rounds-depth, "sum")
        for bit in (0, 1):
            a, z = tree(2*prefix+bit, depth+1)
            link(root, a)
            link(z, merge)
        return root, merge

    source, sink = tree(0, 0)
    return labels, ranks, regions, edges, source, sink


def specification(case):
    h, rounds, n = case.shape
    labels, ranks, regions, edges, source, sink = lane_graph(
        h, rounds, n, case.exchange)
    outgoing = defaultdict(list)
    by_name = {}
    for e in edges:
        outgoing[e.source].append(e)
        by_name[e.name] = e

    def agg(v, theta, atoms):
        kind, *coords = labels[v]
        # Filter by tag before counting. Two equal payloads on distinct
        # atoms do not form a unique value. Scalars represent the base tag.
        if kind == "split" or (kind == "start" and coords[0] == 0):
            pairs = [a.value for a in atoms if isinstance(a.value, InputPair)]
            pair = pairs[0] if len(pairs) == 1 else InputPair(0, Q(0))
            # Integer and Fraction inputs denote the same rational. Convert
            # before any division so -x/2 cannot become an untagged float.
            return pair if kind == "split" else Q(pair.x)
        scalars = [a for a in atoms if isinstance(a.value, (int, Q))]
        if kind == "content":
            return Q(scalars[0].value) if len(scalars) == 1 else Q(0)
        if kind != "start":
            return sum((a.value for a in scalars), Q(0))

        step, p = coords
        def local(atom):
            return labels[by_name[atom.edge].source][2] == p

        base = sum((a.value for a in scalars if local(a)), Q(0))
        if case.kind == "mixed":
            extra = sum((a.value.weight * a.value.z for a in atoms
                         if isinstance(a.value, AuxiliaryPair) and not local(a)), Q(0))
            return base, extra
        return base + sum((a.value for a in scalars if not local(a)), Q(0))/2

    def update(v, q, theta, x):
        kind, *coords = labels[v]
        if kind == "content" and case.private in ("all", "chosen"):
            return q + x
        if kind == "start":
            if case.kind == "memory" or case.private == "entrances":
                return Q(q) / 2 + x
            if case.kind == "mixed" and coords[0]:
                return Q(q) / 2 + x[1]
        return q

    def read(v, old, proposal, theta, x):
        if labels[v][0] != "content":
            return 0
        return {1: x, 2: -x}.get(labels[v][-1], 0)

    def select(region, history, theta, scores):
        if not scores:
            return (), {}, history
        winner = min(scores, key=lambda v: (-scores[v], v))
        gate = Q(1)
        if region.startswith("bank") and case.kind == "address":
            # Only integral exponents are exact in this rational graph check.
            if any(Q(a).denominator != 1 for a in scores.values()):
                raise ValueError("the exact addressed graph requires integer scores")
            powers = {v: Q(2)**a for v, a in scores.items()}
            gate = powers[winner] / sum(powers.values())
        return (winner,), {v: gate if v == winner else Q(0)
                           for v in scores}, history

    def full(v, state, theta, x, gate):
        kind, *coords = labels[v]
        outputs = {}
        if kind == "start":
            if case.kind == "memory" or case.private == "entrances":
                x = x + state
            elif case.kind == "mixed" and coords[0]:
                x = x[0] + state
        if kind == "content":
            step, p, i = coords
            if case.kind == "address":
                y = (4*p+i) * x
            elif case.kind == "memory":
                y = 2*x if i == 1 else -x/2
            else:
                y = (p+1)*x if i == 1 else -x/2
            x = Q(0) if case.neutral else gate * (y+state)
        for edge in outgoing[v]:
            target = labels[edge.target]
            if kind == "split" and case.kind == "address":
                depth, prefix = coords
                address = x.term % (1 << h)
                if target[2] != address >> (h-depth-1):
                    continue
            if (case.kind == "mixed" and kind == "end" and
                    target[0] == "start" and coords[1] != target[2]):
                w = min(Q(1), abs(x)/4)
                if w or case.zero_packet:
                    outputs[edge.name] = AuxiliaryPair(w, x)
            else:
                outputs[edge.name] = x
        return outputs, {"output": x} if v == sink else {}

    return Spec(tuple(labels), tuple(edges), {"input": source}, {"output": sink},
                {r: tuple(ns) for r, ns in regions.items()},
                {r: 1 for r in regions},
                {r: not (case.private == "chosen" and r.startswith("bank"))
                 for r in regions},
                {v: Q(0) for v in labels}, {r: () for r in regions},
                agg, update, read, select, full), max(ranks.values()) + 1


def direct(case, inputs):
    """Separate scalar recurrence. No graph calls or message machinery."""
    left = right = memory = Q(0)
    history = [Q(0)]*2
    entrances = [[Q(0), Q(0)] for _ in range(2)]

    def lane(step, p, value):
        if case.private == "entrances":
            entrances[step][p] = entrances[step][p]/2 + value
            value += entrances[step][p]
        return (p+2)*value if value >= 0 else value/2

    for u, x in inputs:
        x = Q(x)
        if case.kind == "address":
            factor = 4*(u % 4) + (1 if x >= 0 else 2)
            gate = 1 / (1 + Q(2)**(-abs(x)))**2
            yield x * (1 + factor*gate)
        elif case.kind == "memory":
            memory = memory/2 + x
            b = x + memory
            winner = 0 if b >= 0 else 1
            if case.private == "all":
                history = [z+b for z in history]
            elif case.private == "chosen":
                history[winner] += b
            yield b if case.neutral else (3*b if b >= 0 else b/2) + history[winner]
        else:
            a, b = lane(0, 0, x), lane(0, 1, x)
            if case.kind == "mixed":
                left = left/2 + b * min(Q(1), abs(b)/4)
                right = right/2 + a * min(Q(1), abs(a)/4)
                a, b = a+left, b+right
            elif case.exchange:
                a, b = a+b/2, b+a/2
            yield lane(1, 0, a) + lane(1, 1, b)


def evaluate(case, inputs, expected=None):
    spec, period = specification(case)
    ext = [External("input", i, period*i+1, InputPair(u, Q(x)))
           for i, (u, x) in enumerate(inputs)]
    stop = len(inputs)*period
    trace, state = run_partitioned(spec, ext, (0, stop))
    # Cut immediately before and after each arrival, including empty intervals.
    cuts = [0, *range(stop+1), stop]
    assert (trace, state) == run_partitioned(spec, ext, cuts)
    assert not state.pending
    values = tuple(direct(case, inputs))
    if expected is not None:
        assert values == tuple(expected), (case, values, expected)
    assert trace.outputs == tuple(Output((i+1)*period-1, "output", value)
                                  for i, value in enumerate(values)), (case, values, trace.outputs)
    if case.kind == "address":
        assert len(trace.messages) == 10 * len(inputs)
        assert len(trace.contents) == 10 * len(inputs)
        assert len(trace.full_values) == 7 * len(inputs)
        for i, (u, x) in enumerate(inputs):
            key = (f"bank0.{u%4}", i*period+4)
            assert len(trace.candidates[key]) == 4
            winner = f"e0.{u%4}.{1 if x>=0 else 2}"
            assert trace.active[key] == (winner,)
            assert trace.controls[winner, key[1]] > 0
            assert sum(trace.controls[v, key[1]] for v in trace.candidates[key]) < 1
    return trace


def common_example_checks():
    """Common text §§5.6 and 8.6. Two consecutive inputs overlap in flight."""
    nodes = ("s", "u", "v", "m")
    edges = tuple(Edge(a+b, a, b, delay) for a, b, delay in
                  (("s", "u", 1), ("s", "v", 1), ("s", "m", 2),
                   ("u", "m", 1), ("v", "m", 1)))
    groups = {"entry": ("s",), "pair": ("u", "v"), "exit": ("m",)}

    def describe(v, old, proposal, theta, x):
        return {"u": x, "v": -x}.get(v, 0)

    def choose(group, history, theta, scores):
        winner = min(scores, key=lambda v: (-scores[v], v))
        return (winner,), dict.fromkeys(scores, 0), history

    def send(v, q, theta, x, control):
        if v == "s":
            return {"su": x, "sv": x, "sm": x}, {}
        if v == "m":
            return {}, {"out": x}
        return {v+"m": 2*x if v == "u" else -x}, {}

    spec = Spec(nodes, edges, {"in": "s"}, {"out": "m"}, groups,
                dict.fromkeys(groups, 1), dict.fromkeys(groups, True),
                dict.fromkeys(nodes, 0), dict.fromkeys(groups, ()),
                sum_payloads, lambda v, q, t, x: q, describe, choose, send)
    ext = [External("in", 0, 0, 3), External("in", 1, 1, -2)]
    trace, state = run_partitioned(spec, ext, [0, 4])
    assert trace.outputs == (Output(2, "out", 9), Output(3, "out", 0))
    assert trace.active["pair", 2] == ("v",) and not state.pending

    spec = replace(spec, update=lambda v, q, t, x: q+x if v == "s" else q,
                   full=lambda v, q, t, x, c: send(v, q, t, q if v == "s" else x, c))
    trace, state = run_partitioned(spec, ext, [0, 4])
    assert (trace, state) == run_partitioned(spec, ext, [0, 1, 2, 2, 3, 4])
    assert trace.outputs == (Output(2, "out", 9), Output(3, "out", 3))
    assert trace.active["pair", 2] == ("u",) and not state.pending
    _, cut = run_partitioned(spec, ext, [0, 2])
    assert cut.node_state["s"] == 1
    arrivals = sorted((message_time(spec, m), m.edge, m.value) for m in cut.pending)
    assert arrivals == [(2, "sm", 3), (2, "su", 1), (2, "sv", 1),
                        (2, "um", 6), (3, "sm", 1)]
    _, next_cut = run_window(spec, cut, [], 3)
    assert sorted(m.value for m in next_cut.pending) == [1, 2]
    # The incorrect strict inequality loses both boundary deliveries to m
    # and both branch inputs. The second direct message survives.
    lost = replace(cut, pending=tuple(m for m in cut.pending
                                      if message_time(spec, m) > cut.cut))
    assert run_window(spec, lost, [], 4)[0].outputs == (Output(3, "out", 1),)


def structural_checks():
    for h in range(6):
        for n in (1, 4, 16):
            rounds = h+1
            labels, ranks, regions, edges, first, last = lane_graph(h, rounds, n)
            assert len(labels) == 2*(2**h-1)+rounds*2**h*(n+2)
            assert len(regions) == 2*(2**h-1)+rounds*2**h*3
            assert ranks[first] == 1 and ranks[last] == 2*h+3*rounds
            assert len({e.name for e in edges}) == len(edges)
            assert all(len({ranks[v] for v in vs}) == 1 for vs in regions.values())
            assert all(e.delay == ranks[e.target]-ranks[e.source] > 0 for e in edges)
            assert all(e.delay == (2 if e.source[0]=='s' and e.target[0]=='m' else 1)
                       for e in edges)
            for side in ("source", "target"):
                degrees = Counter(getattr(e, side) for e in edges)
                assert max(degrees.values()) <= max(2, n+1)
            for p in range(2**h):
                active = {p}
                for j in range(h):
                    active = {labels[e.target][2] for e in edges
                              if labels[e.source][0:2] == ("end", j)
                              and labels[e.source][2] in active}
                    assert len(active) == 2**(j+1)
    for mask in range(1, 256):
        targets = {format(p, "03b") for p in range(8) if mask & (1<<p)}
        sent = {s[:d] for s in targets for d in range(1, 4)}
        assert len(sent) <= min(14, 3*len(targets))
    # Private content capacity vs. a shared matrix and multiple calls.
    for q, k in product(range(5), range(1, 5)):
        for tied in (False, True):
            used = [(r, 0 if tied else i, w)
                    for r in range(q) for i in range(k) for w in range(7)]
            assert len(set(used)) == q*(1 if tied else k)*7
            assert len(used) == q*k*7


def schedule_and_state_checks():
    """Common §6.7 and the three-step opening of the chunking text."""
    spec = Spec(("s",), (), {"in": "s"}, {"out": "s"}, {"j": ("s",)},
                {"j": 1}, {"j": True}, {"s": 0}, {"j": ()}, sum_payloads,
                lambda v, q, t, x: q + x, lambda *args: 0,
                lambda j, h, t, scores: (("s",), {"s": 0}, h),
                lambda v, q, t, x, c: ({}, {"out": q*q}))
    # The evaluator stores the time derived from the schedule alongside
    # the common text's (external, port, position, value) record.
    times = [External("in", 0, t, 3) for t in (0, 1)]
    assert len({(e.port, e.position, e.value) for e in times}) == 1
    traces = [run_partitioned(spec, [e], [0, 2])[0] for e in times]
    assert [len(t.buckets["s", 0]) for t in traces] == [1, 0]
    ext = [External("in", t, t, x) for t, x in enumerate((2, -1, 3))]
    trace, right = run_partitioned(spec, ext, [0, 3])
    assert (trace, right) == run_partitioned(spec, ext, [0, 1, 2, 3])
    assert [trace.states["s", t] for t in range(4)] == [0, 2, 1, 4]
    assert [o.value for o in trace.outputs] == [4, 1, 16]
    # Full can skip a snapshot. A state block cannot discard its update.
    assert [trace.comparison_states["s", t]**2 for t in (0, 2)] == [4, 16]
    sparse = [ext[0], External("in", 1, 2, 3)]
    gap, _ = run_partitioned(spec, sparse, [0, 1, 2, 3])
    assert [gap.states["s", t] for t in range(4)] == [0, 2, 2, 5]
    assert [o.value for o in gap.outputs] == [4, 25]


def gate_checks():
    """Conditional content §§1.3, 2: the loser changes the denominator, not the winner."""
    def value(loser, all_candidates):
        scores = (log(3), loser)
        winner = max(range(2), key=scores.__getitem__)
        assert winner == 0 and min(scores) > -1
        normalizer = scores if all_candidates else (scores[winner],)
        return 3 + 6 * exp(scores[winner]) / sum(map(exp, normalizer))

    step = 1e-5
    for use_all, expected, slope in ((True, 7.5, -9/8), (False, 9, 0)):
        assert isclose(value(0, use_all), expected)
        derivative = (value(step, use_all) - value(-step, use_all)) / (2 * step)
        assert isclose(derivative, slope, abs_tol=1e-9)

    # Check the real-valued formula separately from the exact graph's domain.
    address = Case("address")
    for sign, factor in ((1, 5), (-1, 6)):
        sample = [(5, Q(sign, 2))]
        gate = sqrt(2) / (sqrt(2) + 1/sqrt(2) + 2)
        assert isclose(next(direct(address, sample)), sign/2 * (1 + factor*gate))
        try:
            evaluate(address, sample)
        except ValueError as exc:
            assert "integer scores" in str(exc)
        else:
            raise AssertionError("fractional scores accepted by the exact graph")


def weighted_history_checks():
    """Weighted architecture §1.2: distinguish an unselected write from a zero input."""
    nodes = ("a", "b", "c")

    def aggregate(node, theta, atoms):
        entries = [(max(0, item.value[0]), item.value[1]) for item in atoms]
        total = sum(w for w, _ in entries)
        return total, sum(w * z for w, z in entries) / total if total else 0

    def choose(group, history, time, reports):
        positive = [v for v in reports if reports[v][1] > 0]
        if not positive:
            return (), dict.fromkeys(reports, 0), history
        first = min(positive, key=lambda v: (-reports[v][0], v))
        controls = {v: reports[v][1] if v == first else 0 for v in reports}
        return (first,), controls, history

    ports = {"a": "a", "a2": "a", "b": "b", "c": "c"}
    spec = Spec(nodes, (), ports, {"out_" + v: v for v in nodes},
                {"j": nodes}, {"j": 1}, {"j": True}, dict.fromkeys(nodes, 0), {"j": ()},
                aggregate, lambda v, q, t, x: q + min(1, x[0]) * x[1],
                lambda v, q, proposal, t, x: (proposal, min(1, x[0])), choose,
                lambda v, q, t, x, c: ({}, {"out_" + v: (c, q + x[1])}))
    ext = [External(port, 0, 0, (Q(1, 2), 1)) for port in ("a", "a2")]
    ext += [External("b", 0, 0, (Q(1), -1)), External("c", 0, 0, (Q(0), 9)),
            External("a", 1, 1, (Q(1), 0)), External("b", 1, 1, (Q(1), 3))]
    trace, right = run_partitioned(spec, ext, [0, 2])
    assert (trace, right) == run_partitioned(spec, ext, [0, 1, 2])
    assert tuple(trace.states[v, 1] for v in nodes) == (1, -1, 0)
    assert trace.outputs == (Output(0, "out_a", (1, 2)), Output(1, "out_b", (1, 5)))
    reduced, _ = run_partitioned(spec, [e for e in ext if e.port != "c"], [0, 2])
    assert trace.buckets != reduced.buckets and trace.states == reduced.states
    assert trace.outputs == reduced.outputs
    changed = replace(spec, next_state=lambda v, q, cmp, t, x, active, c: cmp if active else q)
    other, _ = run_partitioned(changed, ext, [0, 2])
    assert other.outputs == (Output(0, "out_a", (1, 2)), Output(1, "out_b", (1, 6)))


def branch_checks():
    """The two independent branch histories in conditional content §3.2."""
    nodes = ("s", "u", "v", "m")
    edges = tuple(Edge(a+b, a, b, 2 if a+b == "sm" else 1)
                  for a, b in ("sm", "su", "sv", "um", "vm"))
    groups = {"entry": ("s",), "pair": ("u", "v"), "exit": ("m",)}

    def select(group, history, theta, scores):
        winner = max(scores, key=scores.get)
        return (winner,), {v: int(v == winner) for v in scores}, history

    def send(v, q, t, x, c):
        if v == "s":
            return {"sm": x, "su": x, "sv": x}, {}
        if v == "m":
            return {}, {"out": x}
        return {v+"m": c*q}, {}

    ext = [External("in", i, 4*i+1, x) for i, x in enumerate((2, 1))]
    for keep, second in [(False, 2), (True, 4)]:
        spec = Spec(nodes, edges, {"in": "s"}, {"out": "m"}, groups,
                    dict.fromkeys(groups, 1), dict.fromkeys(groups, True) | {"pair": keep},
                    dict.fromkeys(nodes, 0), dict.fromkeys(groups, ()), sum_payloads,
                    lambda v, q, t, x: q+x if v in ("u", "v") else q,
                    lambda v, q, p, t, x: Q(3, 2) if v == "v" else x, select, send)
        trace, _ = run_partitioned(spec, ext, [0, 3, 4, 6, 8])
        assert trace.active["pair", 2] == ("u",) and trace.active["pair", 6] == ("v",)
        assert trace.states["v", 4] == (2 if keep else 0)
        assert trace.outputs == (Output(3, "out", 4), Output(7, "out", second))


def control_checks():
    # The first worked example of the local textbook, with both denominators.
    def route(xs, selected):
        if not xs:
            return 2
        winner = max(xs, key=xs.get)
        mass = xs[winner] if selected else sum(xs.values())
        return 2 + Q(xs[winner], mass)*[4, -2][winner]

    assert route({0: 3, 1: 1}, False) == 5
    assert route({0: 3, 1: 1}, True) == 6
    assert route({}, False) == 2
    # A zero-valued expert is not neutral in the presence of competition.
    def model(scores):
        return 2 + [4, 0][max(range(len(scores)), key=scores.__getitem__)]
    assert model([1]) == 6 and model([1, 2]) == 2
    # Numerical smallness of individual messages does not bound support.
    for n in (1, 2, 8, 64):
        gates = [Q(1, n)] * n
        assert sum(gates) == 1 and sum(g > 0 for g in gates) == n
    # An equal product loses strength information.
    assert 1*1 == Q(1, 2)*2 and 1 != Q(1, 2)


def tag_checks():
    spec, _ = specification(Case("mixed"))
    for v in spec.nodes:
        empty = (InputPair(0, Q(0)) if v == "a0.0" else
                 (Q(0), Q(0)) if v.startswith("s1.") else Q(0))
        assert spec.agg(v, 0, ()) == empty
    for region in spec.region_nodes:
        assert spec.select(region, (), 0, {}) == ((), {}, ())

    pair, auxiliary = InputPair(1, Q(2)), AuxiliaryPair(Q(1), Q(2))
    assert pair != auxiliary
    first = Message(1, "a0.0>s0.0", pair)
    assert spec.agg("s0.0", 2, (first, replace(first, value=Q(3)))) == 2
    assert spec.agg("s0.0", 2, (first, replace(first, send=0))) == 0
    assert spec.agg("s0.0", 2, (replace(first, value=Q(3)),)) == 0
    scalar = Message(2, "s0.0>e0.0.1", Q(3))
    assert spec.agg("e0.0.1", 3, (scalar, replace(scalar, send=1))) == 0
    assert spec.agg("e0.0.1", 3, (scalar, replace(scalar, value=pair))) == 3
    local = Message(4, "m0.0>s1.0", Q(3))
    other = Message(4, "m0.1>s1.0", auxiliary)
    assert spec.agg("s1.0", 5, (local, other)) == (3, 2)
    assert spec.agg("s1.0", 5, (local, replace(other, value=pair))) == (3, 0)
    assert spec.agg("s1.0", 5, (replace(local, value=auxiliary),
                                replace(other, value=Q(3)))) == (0, 0)
    assert spec.agg("s1.0", 5, (other,)) == (0, 2)
    # Exercise the raw port, bypassing evaluate()'s conversion to Q.
    for kind in ("address", "memory", "lanes", "mixed"):
        binding, period = specification(Case(kind))
        raw = [External("input", 0, 1, InputPair(0, -1))]
        exact = [External("input", 0, 1, InputPair(0, Q(-1)))]
        actual = run_partitioned(binding, raw, (0, period))
        assert actual == run_partitioned(binding, exact, (0, period)), kind
        if kind == "mixed":
            assert actual[0].outputs == (Output(8, "output", Q(-9, 16)),)
    wrong = External("input", 0, 1, auxiliary)
    tr, _ = run_partitioned(spec, [wrong], [0, 9])
    assert tr.contents["a0.0", 1] == InputPair(0, Q(0))
    assert tr.outputs == (Output(8, "output", 0),)


def mixed_cuts():
    """All crossing messages and the two memory owners in the worked example."""
    spec, period = specification(Case("mixed"))
    assert period == 9
    ext = [External("input", i, 1+i*period, InputPair(0, Q(x))) for i, x in enumerate((1, 0))]
    first = (Message(4, "m0.0>s1.0", 2), Message(4, "m0.0>s1.1", AuxiliaryPair(Q(1, 2), 2)),
             Message(4, "m0.1>s1.0", AuxiliaryPair(Q(3, 4), 3)), Message(4, "m0.1>s1.1", 3))
    second = (Message(13, "m0.0>s1.0", 0), Message(13, "m0.1>s1.1", 0))
    for b, pending, states in ((5, first, (0, 0)), (9, (), (Q(9, 4), 1)),
                               (14, second, (Q(9, 4), 1)), (18, (), (Q(9, 8), Q(1, 2)))):
        _, cut = run_partitioned(spec, ext, (0, b))
        assert cut.pending == pending
        assert (cut.node_state["s1.0"], cut.node_state["s1.1"]) == states


def main():
    tag_checks()
    mixed_cuts()
    common_example_checks()
    gate_checks()
    weighted_history_checks()
    schedule_and_state_checks()
    branch_checks()
    control_checks()
    structural_checks()
    evaluate(Case("address"), [(5, 1), (5, -1), (5, 0)], [Q(29,9), Q(-11,3), 0])
    seq = [(0, 2), (0, -1)]
    for mode, second in [("none", Q(-1,2)), ("all", Q(5,2)), ("chosen", Q(-3,2))]:
        tr = evaluate(Case("memory", mode), seq)
        assert tr.outputs[-1].value == second
        assert tr.states["e0.0.2", 4] == (4 if mode == "all" else 0)
    evaluate(Case("memory", neutral=True), seq, [4, -1])
    evaluate(Case("lanes"), [(0, 1)], [19])
    evaluate(Case("lanes", exchange=False), [(0, 1)], [13])
    entrances = Case("lanes", "entrances")
    tr = evaluate(entrances, [(0, 1), (0, 0)], [76, 38])
    # Each input spans nine ticks. Check the four states at both cuts.
    starts = ("s0.0", "s0.1", "s1.0", "s1.1")
    assert tuple(tr.states[v, 9] for v in starts) == (1, 1, 7, 8)
    assert tuple(tr.states[v, 18] for v in starts) == (Q(1, 2), Q(1, 2), Q(21, 4), 6)
    for xs in product(range(-2, 3), repeat=3):
        evaluate(entrances, [(0, x) for x in xs])
    tr = evaluate(Case("mixed"), [(0, 1), (0, 0)], [Q(41,2), Q(15,4)])
    zeros = evaluate(Case("mixed", zero_packet=True), [(0, 1), (0, 0)])
    assert tr.outputs == zeros.outputs and tr.states == zeros.states
    assert len(zeros.messages) == len(tr.messages)+2 and zeros.buckets != tr.buckets
    # The bypass survives an empty candidate set, even with no positive gate.
    spec, period = specification(Case("memory"))
    original = spec.full

    def absent(v, q, theta, x, g):
        edges, out = original(v, q, theta, x, g)
        return {e: z for e, z in edges.items() if not e.startswith("s0.0>e")}, out

    # The other way to receive no increment is to reject all *present*
    # candidates. Here the best score equals the strict threshold.
    ext = [External("input", 0, 1, InputPair(0, Q(2)))]
    def threshold(region, history, theta, scores):
        if scores and region.startswith("bank") and max(scores.values()) <= 4:
            return (), dict.fromkeys(scores, 0), history
        return spec.select(region, history, theta, scores)

    rejected = replace(spec, select=threshold)
    tr, _ = run_partitioned(rejected, ext, [0, period])
    assert len(tr.candidates["bank0.0", 2]) == 2 and not tr.active["bank0.0", 2]
    assert tr.outputs == (Output(3, "output", 4),)
    spec = replace(spec, full=absent)
    tr, state = run_partitioned(spec, ext, [0, 3])
    assert len(state.pending) == 1 and message_time(spec, state.pending[0]) == 3
    assert not tr.candidates["bank0.0", 2]
    assert run_partitioned(spec, ext, [0, 3, period])[0].outputs[0].value == 4
    rng = Random(1228)
    cases = [Case("address"), Case("memory"), Case("memory","chosen"),
             Case("memory","all"), Case("lanes"), entrances, Case("mixed")]
    for case in cases:
        for _ in range(12):
            evaluate(case, [(rng.randrange(32), rng.randrange(-4, 5)) for _ in range(4)])
    print("PASS: two gate denominators and slopes, simultaneous ports and retained writes")
    print("PASS: five in-flight messages, addressed, shared/private memory, exchange, weighted links, "
          "neutral and empty branches, every cut, 125 entrance histories and "
          f"{len(cases)*12} seeded sequences")


if __name__ == "__main__":
    main()
