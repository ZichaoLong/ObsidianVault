"""Independent, position-wise record for conditional-compositions §5.

The oracle uses only data types and the fixed two-round formulas. It does
not call the graph constructor, callbacks, scalar recurrence or scheduler.
"""

from fractions import Fraction as Q
from itertools import product

from conditional_composition_checks import AuxiliaryPair, Case, InputPair, specification
from positive_delay_graph_reference import (
    Continuation, External, Message, Output, SegmentTrace, merge_traces,
    run_partitioned, run_window,
)


def expected_run(xs):
    """Expand the four local computations at their known absolute times."""
    stop = 9 * len(xs)
    trace = SegmentTrace(0, stop)
    owners = {"a0.0": "a0.0", "z0.0": "z0.0"}
    for step, p in product(range(2), repeat=2):
        unit = f"{step}.{p}"
        owners["s"+unit] = "s"+unit
        owners["m"+unit] = "m"+unit
        for branch in (1, 2):
            owners[f"e{unit}.{branch}"] = "bank"+unit
    regions = set(owners.values())
    assert len(owners) == 18 and len(regions) == 14
    inbox = {(v, t): [] for v in owners for t in range(stop)}
    trace.candidates = dict.fromkeys(product(regions, range(stop)), ())
    trace.active = trace.candidates.copy()
    trace.histories = dict.fromkeys(product(regions, range(stop+1)), ())
    arrivals, outputs = {}, []

    def event(v, t, h, sends, report=0, selected=True, state=Q(0), terminal=False):
        region = owners[v]
        trace.candidates[region, t] += (v,)
        trace.contents[v, t] = h
        trace.descriptors[v, t] = report
        trace.proposals[v, t] = trace.comparison_states[v, t] = state
        trace.controls[v, t] = int(selected)
        if not selected:
            assert not sends
            return
        trace.active[region, t] = (v,)
        edges = {v+">"+dest: value for dest, value in sends.items()}
        trace.full_values[v, t] = (edges, {"output": h} if terminal else {})
        if terminal:
            outputs.append(Output(t, "output", h))
        for dest, value in sends.items():
            message = Message(t, v+">"+dest, value)
            delay = 2 if v.startswith("s") and dest.startswith("m") else 1
            arrivals[message] = t+delay
            inbox[dest, t+delay].append(message)

    memory = [Q(0), Q(0)]
    for j, x in enumerate(map(Q, xs)):
        t = 9*j+1
        data = InputPair(0, x)
        inbox["a0.0", t].append(External("input", j, t, data))
        event("a0.0", t, data, {"s0.0": data, "s0.1": data})
        # Derive round two's inputs directly, independently of the messages.
        first = (2*x, 3*x) if x >= 0 else (x/2, x/2)
        second = []
        for step, p in product(range(2), repeat=2):
            unit = f"{step}.{p}"
            start, end = "s"+unit, "m"+unit
            up, down = f"e{unit}.1", f"e{unit}.2"
            time = t+1+3*step
            if step == 0:
                h = b = x
                state = Q(0)
            else:
                y = first[1-p]
                extra = y*min(1, abs(y)/4)
                h = (first[p], extra)
                memory[p] = memory[p]/2 + extra
                state = memory[p]
                b = first[p] + state
            event(start, time, h, {up: b, down: b, end: b}, state=state)
            increment = (p+1)*b if b >= 0 else -b/2
            event(up, time+1, b, {end: increment} if b >= 0 else {}, b, b >= 0)
            event(down, time+1, b, {end: increment} if b < 0 else {}, -b, b < 0)
            result = b + increment
            if step == 0:
                assert result == first[p]
                sends = {f"s1.{p}": result}
                if result:
                    sends[f"s1.{1-p}"] = AuxiliaryPair(min(1, abs(result)/4), result)
            else:
                second.append(result)
                sends = {"z0.0": result}
            event(end, time+2, result, sends)
        event("z0.0", t+7, sum(second), {}, terminal=True)

    # Every mixed-model fiber is either external or entirely internal.
    trace.buckets = {k: tuple(sorted(bucket, key=lambda a: a.edge if isinstance(a, Message) else a.port))
                     for k, bucket in inbox.items()}
    trace.messages = tuple(sorted(arrivals))
    trace.outputs = tuple(outputs)
    states = dict.fromkeys(owners, Q(0))
    cuts = []
    for t in range(stop+1):
        for v in owners:
            trace.states[v, t] = states[v]
        pending = [m for m, arrival in arrivals.items() if m.send < t <= arrival]
        pending.sort(key=lambda m: (arrivals[m], m.edge, m.send))
        cuts.append(Continuation(t, states.copy(), dict.fromkeys(regions, ()), tuple(pending)))
        for v in owners:
            states[v] = trace.proposals.get((v, t), states[v])
    return trace, cuts


def compare(spec, xs, every_cut=False):
    expected, cuts = expected_run(xs)
    events = [External("input", i, 9*i+1, InputPair(0, Q(x))) for i, x in enumerate(xs)]
    trace, right = run_partitioned(spec, events, [0, expected.stop])
    for key, value in vars(expected).items():
        assert getattr(trace, key) == value, (xs, key)
    assert right == cuts[-1], xs
    if every_cut:
        schedule = {"input": [e.time for e in events]}
        for t, cut in enumerate(cuts):
            prefix, actual = run_partitioned(spec, events, [0, t])
            assert actual == cut, (xs, t)
            # Resume the reference graph from the independently derived state.
            tail = [e for e in events if e.time >= t]
            suffix, end = run_window(spec, cut, tail, expected.stop, schedule=schedule)
            assert end == right and merge_traces([prefix, suffix]) == expected, (xs, t)
    return trace


def main():
    spec, period = specification(Case("mixed"))
    assert period == 9
    tr = compare(spec, (1, 0), every_cut=True)
    assert tr.outputs == (Output(8, "output", Q(41, 2)), Output(17, "output", Q(15, 4)))
    assert (len(tr.contents), sum(map(bool, tr.candidates.values())),
            len(tr.comparison_states), len(tr.full_values), len(tr.messages)) == (36, 28, 36, 28, 46)
    for xs in product(range(-2, 3), repeat=3):
        compare(spec, xs)
    print("PASS: independent mixed record, 46 messages, 19 cuts with resume, 125 three-input records")


if __name__ == "__main__":
    main()
