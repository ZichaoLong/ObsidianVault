"""Finite checks for the examples and the two scheduling bounds in the chunk text."""
from dataclasses import replace
from functools import lru_cache
from itertools import combinations, product

from positive_delay_graph_reference import (
    Edge, External, Spec, run_partitioned, run_window, sum_payloads,
)


def check_selection():
    def choose(_region, history, _time, scores):
        winner = min(scores, key=lambda node: (-scores[node], node))
        return (winner,), dict.fromkeys(scores, 1), history

    nodes = ("u", "v")
    spec = Spec(nodes, (), dict(zip(nodes, nodes)), dict(zip(nodes, nodes)),
                {"j": nodes}, {"j": 1}, {"j": False}, dict.fromkeys(nodes, 0),
                {"j": ()}, sum_payloads, lambda v, q, t, x: q + x,
                lambda v, q, proposal, t, x: proposal, choose,
                lambda v, q, t, x, c: ({}, {v: q * q}))
    rows = ((2, 1), (-1, 3), (3, 0))
    external = [External(v, t, t, x) for t, row in enumerate(rows)
                for v, x in zip(nodes, row)]
    trace, right = run_partitioned(spec, external, [0, 3])
    for mid in ([1], [2], [1, 2]):
        assert run_partitioned(spec, external, [0, *mid, 3]) == (trace, right)
    assert [trace.active["j", t] for t in range(3)] == [("u",), ("v",), ("u",)]
    assert [tuple(trace.states[v, t] for v in nodes) for t in range(4)] == [
        (0, 0), (2, 0), (2, 3), (5, 3)]
    assert [o.value for o in trace.outputs] == [4, 9, 25]
    assert sum(row[0] for row in rows) ** 2 == 16


def check_feedback():
    nodes = ("u", "v")
    spec = Spec(nodes, (Edge("a", "u", "v", 1), Edge("c", "v", "u", 2)),
                {"in": "u"}, {}, {v: (v,) for v in nodes}, dict.fromkeys(nodes, 1),
                dict.fromkeys(nodes, True), dict.fromkeys(nodes, 0), dict.fromkeys(nodes, ()),
                sum_payloads, lambda v, q, t, x: q + x if v == "u" else 0,
                lambda *args: 0, lambda v, h, t, scores: ((v,), {v: 0}, h),
                lambda v, q, t, x, c: ({"a": q} if v == "u" else {"c": x}, {}))
    external = [External("in", 0, 0, 2)]
    trace, right = run_partitioned(spec, external, [0, 7])
    assert [trace.states["u", t] for t in range(8)] == [0, 2, 2, 2, 4, 4, 4, 8]
    for cut in range(1, 7):
        assert (trace, right) == run_partitioned(spec, external, [0, cut, 7])
    _, saved = run_partitioned(spec, external, [0, 2])
    lost, _ = run_window(spec, replace(saved, pending=()), [], 4)
    reset, _ = run_window(spec, replace(saved, node_state={"u": 0, "v": 0}), [], 4)
    assert ("u", 3) not in lost.full_values
    assert reset.full_values["u", 3][0]["a"] == 2
    assert trace.full_values["u", 3][0]["a"] == 4


def minimum_rounds(parents):
    """Enumerate all nonempty ready subsets, including deliberately delayed calls."""
    goal = (1 << len(parents)) - 1

    @lru_cache(None)
    def visit(done):
        if done == goal:
            return 0
        ready = sum(1 << v for v, mask in enumerate(parents)
                    if not (done >> v) & 1 and not mask & ~done)
        assert ready
        best = len(parents)
        batch = ready
        while batch:
            best = min(best, 1 + visit(done | batch))
            batch = (batch - 1) & ready
        return best

    return visit(0)


def check_schedules():
    count = 0
    for n in range(6):
        edges = list(combinations(range(n), 2))
        for included in product((False, True), repeat=len(edges)):
            parents = [0] * n
            for (u, v), use in zip(edges, included):
                if use:
                    parents[v] |= 1 << u
            depth = []
            split = []
            for v, mask in enumerate(parents):
                depth.append(1 + max((depth[u] for u in range(v) if mask >> u & 1),
                                     default=0))
                # Region state waits for the parent outputs. Full waits for state.
                split.extend([sum(1 << (2*u + 1) for u in range(v) if mask >> u & 1),
                              1 << (2*v)])
            height = max(depth, default=0)
            assert minimum_rounds(parents) == height
            assert minimum_rounds(split) == 2 * height
            count += 1
    return count


def check_front():
    options = [{1, 2, 3}, {1, 4}, {2, 5}]
    taken = set()
    for block in sorted(options, key=lambda x: (-len(x), sorted(x))):
        if taken.isdisjoint(block):
            taken.update(block)
    assert all(taken & block for block in options)
    assert options[1].isdisjoint(options[2])
    assert len(taken) == 3 < len(options[1] | options[2])


if __name__ == "__main__":
    check_selection()
    check_feedback()
    check_front()
    print(f"PASS: feedback, selection, maximal front, {check_schedules()} ordered DAGs (fused and split)")
