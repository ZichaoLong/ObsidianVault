"""Common chapter and construction course, including counterexamples to replacements."""
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
from math import exp, isclose, log, sqrt

from positive_delay_graph_reference import Edge, External, Message, Output, Spec, run_partitioned
from region_allocation_checks import face_oracle, quad_alloc


def network(*, packed=False, private=False, adopt=True, delay=2, rule="winner",
            distribute=True, remember=True):
    """The graph definition. Use 0 for singleton states and () for histories."""
    nodes = tuple("suvm")
    regions = {"entry": ("s",), "pair": ("u", "v"), "exit": ("m",)}
    keys = ("sm", "su", "sv", "um", "vm")
    edges = tuple(Edge(k, k[0], k[1], delay if k == "sm" else 1) for k in keys)

    def agg(v, theta, atoms):
        if v != "m":
            return sum((e.value for e in atoms if not isinstance(e.value, tuple)), Q())
        base = sum((e.value for e in atoms if e.edge == "sm" and not isinstance(e.value, tuple)), Q())
        pairs = [e.value for e in atoms if e.edge != "sm" and isinstance(e.value, tuple)]
        return base + sum((c*z for c, z in pairs), Q()), sum((c for c, z in pairs), Q())

    def update(v, q, theta, h):
        return q+h if v == "v" and private else q

    def read(v, old, proposal, theta, h):
        # Read^0. In particular neither snapshot enters the scores.
        if v not in ("u", "v"):
            return 0
        d = 1 + max(h if v == "u" else -h, Q())
        return (d, 0 if v == "u" else 2) if rule == "joint" else d

    def select(group, history, theta, reports):
        if group != "pair" or not reports:
            return tuple(reports), dict.fromkeys(reports, 1), history
        if rule in ("joint", "centered"):
            if rule == "joint":
                query = sum(k for d, k in reports.values()) / len(reports)
                scores = {v: log(d) + query*k for v, (d, k) in reports.items()}
            else:
                avg = sum(map(log, reports.values()))/len(reports)
                scores = {v: log(d)-avg for v, d in reports.items()}
            i = min(scores, key=lambda v: (-scores[v], v))
            c = dict.fromkeys(scores, 0)
            if scores[i] <= 0:
                return (), c, history
            c[i] = exp(scores[i])/sum(map(exp, scores.values()))
            return (i,), c, history
        if rule == "quad":
            order = tuple(sorted(reports))
            scores = tuple(log(reports[v]) for v in order)
            args = scores, (1.,)*len(order), 1., 1., 2*log(3)
            values = quad_alloc(*args)
            assert all(isclose(v, w, abs_tol=1e-10) for v, w in zip(values, face_oracle(*args)))
            c = dict(zip(order, values))
            return tuple(v for v in order if c[v] > 0), c, history
        threshold = {"winner": 1, "reject": 3}[rule]
        allowed = [v for v in reports if reports[v] > threshold]
        c = dict.fromkeys(reports, Q())
        if not allowed:
            return (), c, history
        i = min(allowed, key=lambda v: (-reports[v], v))
        c[i] = reports[i]/sum(reports.values())
        return (i,), c, history

    def next_state(v, old, snapshot, theta, h, active, control):
        return old/2+h[1] if v == "m" and remember else snapshot

    def full(v, snapshot, theta, h, c):
        if v == "s":
            return dict.fromkeys(("su", "sv", "sm") if distribute else ("sm",), h), {}
        if v == "m":
            out = h[0]+snapshot
            return {}, {"out": out}
        z = 2*h if v == "u" else -h+snapshot
        pair = (1, c*z) if packed else (c, z)
        return {v+"m": pair}, {}

    spec = Spec(nodes, edges, {"in": "s"}, {"out": "m"}, regions,
                {"entry": 1, "pair": 2 if rule == "quad" else 1, "exit": 1},
                {"entry": True, "pair": adopt, "exit": True},
                dict.fromkeys(nodes, Q()), dict.fromkeys(regions, ()),
                agg, update, read, select, full, next_state)
    return spec


def introductory(*, scaled=False, feedback=False, delay=2):
    """Common §5.6. Scalar edges, log reports, tie to u even at zero."""
    spec = network(remember=False, delay=delay)

    def read(v, old, proposal, theta, h):
        if v in ("u", "v"):
            return log(1 + max(h if v == "u" else -h, 0))
        return 0

    def select(group, history, theta, reports):
        if group != "pair" or not reports:
            return tuple(reports), dict.fromkeys(reports, 1), history
        winner = min(reports, key=lambda v: (-reports[v], v))
        controls = dict.fromkeys(reports, 1)  # singleton control
        if scaled:
            controls = dict.fromkeys(reports, 0)
            controls[winner] = exp(reports[winner])/sum(map(exp, reports.values()))
        return (winner,), controls, history

    def full(v, snapshot, theta, h, c):
        if v == "m":
            return ({"ms": h} if feedback else {}), {"out": h}
        if v == "s":
            return dict.fromkeys(("su", "sv", "sm"), h), {}
        return {v+"m": c*(2*h if v == "u" else -h)}, {}

    return replace(spec, edges=spec.edges + ((Edge("ms", "m", "s", 1),) if feedback else ()),
                   agg=lambda v, t, atoms: sum((e.value for e in atoms), Q()),
                   read=read, select=select, full=full)


def check_inlet_kv():
    """KV §5.3, the only nontrivial state is at s. Exact on inputs 1 and 0."""
    spec = network(remember=False)

    def agg(v, theta, atoms):
        value = spec.agg(v, theta, atoms)
        return (int(bool(atoms)), value) if v == "s" else value

    def update(v, q, theta, h):
        if v != "s" or not h[0]:
            return q
        x = h[1]
        assert x in (0, 1)
        # sqrt(2)*x/sqrt(1+x*x) = x on this domain. Zero key and summary.
        assert isclose(sqrt(2)*x/sqrt(1+x*x), x)
        return tuple(e for e in q if 0 <= theta-e[0] < window) + ((theta, 0, x, 0, 1),)

    def full(v, q, theta, h, c):
        if v != "s":
            return spec.full(v, q, theta, h, c)
        # Equal logits, one unit of weight per visible write.
        value = h[1]+sum(e[2] for e in q)/len(q)
        return dict.fromkeys(("su", "sv", "sm"), value), {}

    for window, expected in ((4, 0), (5, Q(11, 10))):
        kv = replace(spec, initial_state={**spec.initial_state, "s": ()},
                     agg=agg, update=update, full=full)
        ext = inputs((Q(1), Q()))
        tr, end = run_partitioned(kv, ext, (0, 8))
        assert (tr, end) == run_partitioned(kv, ext, (0, 4, 5, 6, 8))
        assert tr.outputs == (Output(3, "out", 5), Output(7, "out", expected))
        assert tuple(e[0] for e in end.node_state["s"]) == ((1, 5) if window == 5 else (5,))
        assert tr.controls["u", 6] == (Q(3, 5) if window == 5 else 0)


def direct(xs, packed, private, adopt):
    """Independent position recurrence for the two encodings, without event operations."""
    q = p = Q()
    for x in xs:
        g = (1+abs(x))/(2+abs(x)) if x else Q()
        if private and (adopt or x < 0):
            p += x
        out = x + g*(2*x if x > 0 else p-x) + q
        q = q/2 + (int(bool(x)) if packed else g)
        yield out, q, p


def inputs(xs):
    return [External("in", i, 1+4*i, x) for i, x in enumerate(xs)]


def check_recurrence():
    count = 0
    for packed, (private, adopt) in product((False, True), ((False, True), (True, True), (True, False))):
        spec = network(packed=packed, private=private, adopt=adopt)
        for xs in product(map(Q, range(-2, 3)), repeat=3):
            run = run_partitioned(spec, inputs(xs), (0, 12))
            assert run == run_partitioned(spec, inputs(xs), (0, *range(13), 12))
            trace, right = run
            assert not right.pending
            expected = list(direct(xs, packed, private, adopt))
            assert trace.outputs == tuple(Output(3+4*i, "out", out)
                                          for i, (out, q, p) in enumerate(expected))
            for i, (_, q, p) in enumerate(expected):
                assert trace.states["m", 4*i+4] == q
                assert trace.states["v", 4*i+4] == p
            count += 1
    return count


def check_arrival_examples():
    """Two distinct positive signals on the paths in sections 2–4 of the talk."""
    x, y = Q(5, 3), Q(7, 4)
    first = External("in", 0, 0, x)
    second = External("in", 1, 1, y)
    tr, _ = run_partitioned(introductory(delay=1), [first, second], (0, 2, 4))
    assert tr.outputs == (Output(1, "out", x), Output(2, "out", 2*x+y), Output(3, "out", 2*y))
    base = introductory()
    tr, _ = run_partitioned(base, inputs((x, y)), (0, 4, 8))
    assert tr.outputs == (Output(3, "out", 3*x), Output(7, "out", 3*y))

    # Feed the first output to a fresh copy after one additional tick.
    tr, _ = run_partitioned(base, [first], (0, 3))
    (out,) = tr.outputs
    assert out == Output(2, "out", 3*x)
    tr, _ = run_partitioned(base, [External("in", 0, out.time+1, out.value)], (0, 6))
    assert tr.outputs == (Output(5, "out", 9*x),)

    # Only s accumulates. Its current snapshot, including this item, is copied.
    accumulator = replace(
        base,
        update=lambda v, q, t, h: q+h if v == "s" else q,
        full=lambda v, q, t, h, c: base.full(v, q, t, q if v == "s" else h, c),
    )
    tr, end = run_partitioned(accumulator, [first, replace(second, value=Q())], (0, 1, 4))
    assert tr.outputs == (Output(2, "out", 3*x), Output(3, "out", 3*x))
    assert end.node_state == {"s": x, "u": 0, "v": 0, "m": 0}


def check():
    x = sqrt(3)
    check_arrival_examples()
    check_inlet_kv()
    for scaled, expected in ((False, 3*x), (True, 6-x)):
        tr, _ = run_partitioned(introductory(scaled=scaled), [External("in", 0, 0, x)], (0, 3))
        assert isclose(tr.outputs[0].value, expected)
        assert tr.active["pair", 1] == ("u",)
        assert tr.descriptors["u", 1] == log(1+x) and tr.descriptors["v", 1] == 0
        assert isclose(tr.controls["u", 1], x-1 if scaled else 1)
        assert any(m.edge == "um" and isclose(m.value, expected-x) for m in tr.messages)
    events = [External("in", i, i, v) for i, v in enumerate((Q(3), Q(-2), Q()))]
    tr, _ = run_partitioned(introductory(), events, (0, 5))
    assert tuple(y.value for y in tr.outputs) == (9, 0, 0)
    assert tr.active["pair", 3] == ("u",)
    tr, _ = run_partitioned(introductory(delay=1), events, (0, 4))
    assert tr.outputs[:2] == (Output(1, "out", 3), Output(2, "out", 4))
    # §3.5: changing only Next leaves the first two outputs invariant.
    spec = network()
    recent = replace(spec, next_state=lambda v, q, snapshot, t, h, active, c:
                     h[1] if v == "m" else snapshot)
    for variant, third in ((spec, Q(3, 8)), (recent, 0)):
        tr, _ = run_partitioned(variant, inputs((Q(2), Q(), Q())), (0, 8, 12))
        assert tuple(y.value for y in tr.outputs) == (5, Q(3, 4), third)
        assert tr.states["m", 8] == third
    ext = inputs((Q(2), Q()))
    for packed, r in ((False, Q(3, 4)), (True, Q(1))):
        spec = network(packed=packed)
        run = run_partitioned(spec, ext, (0, 8))
        tr, final = run
        assert tr.outputs == (Output(3, "out", 5), Output(7, "out", r))
        assert not tr.active["pair", 6] and final.node_state["m"] == r/2
        _, mid = run_partitioned(spec, ext, (0, 3))
        assert set(mid.pending) == {Message(1, "sm", 2), Message(2, "um", (r, 3/r))}
        for cut in range(9):
            assert run == run_partitioned(spec, ext, (0, cut, cut, 8))
    for options, counts, out in (({"distribute": False}, (2, 2, 1), 2),
                                 ({"rule": "reject"}, (4, 2, 3), 2),
                                 ({}, (4, 3, 4), 5),
                                 ({"rule": "quad"}, (4, 4, 5), 4.5)):
        tr, _ = run_partitioned(network(**options), ext, (0, 4))
        assert (len(tr.contents), len(tr.full_values), len(tr.messages)) == counts
        assert isclose(tr.outputs[0].value, out)
    for rule, chosen in (("centered", ("u",)), ("joint", ("v",))):
        spec = network(rule=rule)
        tr, _ = run_partitioned(spec, ext, (0, 4))
        assert tr.active["pair", 2] == chosen
        assert isclose(tr.outputs[0].value, 5 if rule == "centered" else 6/(3+exp(2)))
        assert spec.select("pair", (), 2, {}) == ((), {}, ())
    assert network().select("pair", (), 2, {"u": 3})[0] == ("u",)
    assert network(rule="centered").select("pair", (), 2, {"u": 3})[0] == ()
    spec = network(rule="quad")
    try:
        run_partitioned(replace(spec, budget=dict.fromkeys(spec.budget, 1)), ext, (0, 4))
    except ValueError as exc:
        assert "exceeded the region budget" in str(exc)
    else:
        raise AssertionError("a budget of one cannot cover both active branches")
    for adopt, out in ((True, Q(1, 4)), (False, Q(-5, 4))):
        tr, _ = run_partitioned(network(private=True, adopt=adopt), inputs((Q(2), Q(-2))), (0, 8))
        assert tr.outputs[-1].value == out
    tr, _ = run_partitioned(network(delay=1, remember=False), ext, (0, 4))
    assert tr.outputs == (Output(2, "out", 2), Output(3, "out", 3))
    loop = introductory(feedback=True)
    first = [External("in", 0, 0, Q(2))]
    tr, end = run_partitioned(loop, first, (0, 9))
    assert (tr, end) == run_partitioned(loop, first, (0, 2, 3, 5, 9))
    assert tr.outputs == tuple(Output(2+3*i, "out", 2*3**(i+1)) for i in range(3))
    assert end.pending == (Message(8, "ms", 54),)
    return "PASS: four-node example, cuts, inlet KV, private writes, scoring, allocation, timing and feedback"


if __name__ == "__main__":
    print(check())
    print(f"PASS: {check_recurrence()} exact recurrence and continuation comparisons")
