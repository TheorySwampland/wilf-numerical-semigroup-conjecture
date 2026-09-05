#!/usr/bin/env python3
"""Independent, fixed membership-DP audit; at most two CPU seconds, no search."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from time import process_time


HERE = Path(__file__).resolve().parent
START = process_time()
DEADLINE = START + 2.0


def check_time():
    if process_time() >= DEADLINE:
        raise TimeoutError("fixed independent audit exceeded two CPU seconds")


def parts(values):
    return [part for size in range(1, len(values) + 1)
            for part in combinations(values, size)]


def connected(vertices, edges):
    if not vertices:
        return True
    reached = {vertices[0]}
    while True:
        enlarged = reached | {b for a, b in edges if a in reached}
        enlarged |= {a for a, b in edges if b in reached}
        if enlarged == reached:
            return len(reached) == len(vertices)
        reached = enlarged


LOCAL_TREES = {
    count: [edges for edges in combinations(tuple(combinations(range(count), 2)), count - 1)
            if connected(tuple(range(count)), edges)]
    for count in range(1, 5)
}


def reconstruct(generators):
    """Find the conductor and PF directly from additive membership recursion."""
    m = min(generators)
    member_table, run = [True], 0
    while run < m:
        check_time()
        value = len(member_table)
        present = any(value >= p and member_table[value - p] for p in generators)
        member_table.append(present)
        run = run + 1 if present else 0
    conductor = len(member_table) - m

    def member(value):
        return value >= 0 and (value >= conductor or member_table[value])

    assert not member(conductor - 1)
    assert all(not any(member(a) and member(p - a) for a in range(1, p))
               for p in generators)
    gaps = tuple(value for value in range(conductor) if not member(value))
    gap_set = set(gaps)
    pf = tuple(x for x in gaps if all(member(x + p) for p in generators))
    support = {x: frozenset(f for f in pf if member(f - x)) for x in gaps}
    apery = [next(value for value in range(r, conductor + m, m) if member(value))
             for r in range(m)]
    pair_start = {(p, q): {max(p + apery[(r-p) % m], q + apery[(r-q) % m])
                          for r in range(m)} for p, q in combinations(generators, 2)}
    lower, upper = {}, {}
    for x in reversed(gaps):
        check_time()
        children = tuple(p for p in generators if x + p in gap_set)
        if not children:
            assert support[x] == {x}
            lower[x] = upper[x] = 1
            continue
        subsets = parts(children)
        common = {B: frozenset.intersection(*(support[x+p] for p in B))
                  for B in subsets}
        capacity = {B: max(len(Q) for Q in parts(B) if common[Q]) for B in subsets}
        pair_lower, pair_upper = {}, {}
        for p, q in combinations(children, 2):
            future = {x + value for value in pair_start[p, q] if x + value in gap_set}
            minimal = {y for y in future if not any(z != y and member(y-z) for z in future)}
            assert all(y > x+p and y > x+q for y in minimal)
            assert frozenset().union(*(support[y] for y in minimal)) == common[p, q]
            pair_lower[p, q] = max((lower[y] for y in minimal), default=0)
            pair_upper[p, q] = min(sum(upper[y] for y in minimal), upper[x+p], upper[x+q])
        lower[x] = max([1] + [bound for B in subsets for bound in (
            (sum(lower[x+p] for p in B) + capacity[B] - 1) // capacity[B],
            sum(lower[x+p] for p in B) - sum(pair_upper[p, q] for p, q in combinations(B, 2)))])
        best_local_tree = max(sum(pair_lower[children[i], children[j]] for i, j in tree)
                              for tree in LOCAL_TREES[len(children)])
        upper[x] = min(sum(f >= x for f in pf), sum(upper[x+p] for p in children) - best_local_tree)
        assert 1 <= lower[x] <= len(support[x]) <= upper[x]
    return conductor, gaps, pf, support, lower, upper, member, apery


def maximum_weight(pf, weight):
    """Independent Prim traversal, with its own deterministic tie order."""
    reached = {pf[0]}
    total = 0
    while len(reached) < len(pf):
        value, a, b = max((weight[tuple(sorted((a, b)))], a, b)
                          for a in reached for b in pf if b not in reached)
        total += value
        reached.add(b)
    return total


def audit(generators, saved, variant):
    c, gaps, pf, support, lower, upper, member, apery = reconstruct(generators)
    assert list(pf) == saved["pf"]
    n = c - len(gaps)
    W = len(generators) * n - c
    assert W == saved["wilf"]
    inexact = {x: support[x] for x in gaps if lower[x] < len(support[x])}
    assert all(lower[x] == len(support[x]) for x in gaps if len(support[x]) <= 2)
    weights = {(f, h): sum(f in C and h in C for C in inexact.values())
               for f, h in combinations(pf, 2)}
    Q = sum(len(C) - 1 for C in inexact.values())
    M = maximum_weight(pf, weights)
    D = Q - M
    tree_key = "inexact_mst_tree" if variant == "connectivity" else "H_max_tree"
    tree = [tuple(edge) for edge in saved[tree_key]]
    assert len(tree) == len(pf)-1 and connected(pf, tree)
    assert sum(weights[tuple(sorted(edge))] for edge in tree) == M
    loss = sum(min(len(C)-lower[x], len(C)-1-sum(f in C and h in C for f, h in tree))
               for x, C in support.items())
    O = sum(len(C)-1 for C in support.values())
    tail = sum(n - sum(f in C for C in support.values()) for f in pf)
    A = (len(generators)-1-len(pf))*n + tail
    assert W == A + O
    assert (D + len(pf)-3)//(len(pf)-2) <= loss <= D
    assert D == saved["connectivity_defect"]
    if variant == "connectivity":
        assert (Q, M, loss, O, W-loss) == tuple(saved[key] for key in (
            "inexact_tree_demand", "inexact_mst_weight", "inexact_mst_full_loss",
            "actual_overlap", "inexact_mst_wilf_bound"))
        histogram = Counter((tuple(sorted(C)), lower[x]) for x, C in inexact.items())
        assert histogram == Counter({(tuple(row["support"]), row["local_lower"]): row["gap_count"]
                                     for row in saved["inexact_support_histogram"]})
        for row in saved["helly_witness"]["gap"]:
            x = row["gap"]
            assert x in inexact and list(sorted(support[x])) == row["support"]
            assert lower[x] == row["local_lower"]
        triple = [support[row["gap"]] for row in saved["helly_witness"]["gap"]]
        assert all(a & b for a, b in combinations(triple, 2))
        assert not frozenset.intersection(*triple)
        cycle = tuple((pf[i], pf[(i+1) % len(pf)]) for i in range(len(pf)))
        cycle_loss = sum(len(C)-1-max(lower[x]-1,
            sum(a in C and b in C for a, b in cycle)-int(len(C) == len(pf)))
            for x, C in support.items())
        assert cycle_loss == saved["fixed_ascending_cycle_loss"]
        joint = sum(len(C) == len(pf) for C in support.values())
        anchor, m = pf[0], min(generators)
        threshold = [max(apery[(r+f-anchor) % m]-(f-anchor) for f in pf) for r in range(m)]
        assert joint == sum(max(0, (anchor-1-v)//m+1) for v in threshold)
        assert joint == saved["all_terminal_joint_overlap"]
    else:
        assert (Q, M, loss, W-loss, A) == tuple(saved[key] for key in (
            "Q", "H_max_tree_weight", "selected_tree_loss", "selected_tree_wilf_bound", "constant"))
        assert [[x, lower[x], upper[x], sum(1 << i for i, f in enumerate(pf) if f in C)]
                for x, C in inexact.items()] == saved["inexact_gap_bound"]
    result = {"generator": generators, "c": c, "g": len(gaps), "L": n,
              "type": len(pf), "wilf": W, "inexact_gap_count": len(inexact),
              "Q": Q, "H_maximum_tree_weight": M, "connectivity_defect": D,
              "saved_tree_loss": loss, "saved_tree_wilf_bound": W-loss,
              "universal_tree_loss_lower_bound": (D+len(pf)-3)//(len(pf)-2)}
    if variant == "connectivity":
        result["helly_gap"] = [{"gap": row["gap"], "lower": lower[row["gap"]],
            "support": sorted(support[row["gap"]]),
            "first_gap_with_this_support": min(x for x in gaps if support[x] == support[row["gap"]]),
            "first_inexact_gap_with_this_support": min(x for x in inexact if support[x] == support[row["gap"]])}
            for row in saved["helly_witness"]["gap"]]
        result["ascending_cycle_loss"] = cycle_loss
        result["all_terminal_joint_overlap"] = joint
    return result


def main():
    connectivity = json.loads((HERE / "cover-connectivity-verification.json").read_text())
    finite = json.loads((HERE / "optimized-cover-boundary.json").read_text())
    row89 = next(row for row in connectivity["fixed"] if row["generator"] == [89, 169, 170, 179])
    row72 = next(row for row in finite["high_type_connectivity_postprocess"]["record"]
                 if row["generator"] == [72, 136, 137, 145])
    record = [audit((89, 169, 170, 179), row89, "connectivity"),
              audit((72, 136, 137, 145), row72, "finite")]
    for name, expected in connectivity["source_sha256"].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == expected
    assert sha256((HERE / "optimized-cover-boundary.py").read_bytes()).hexdigest() == finite["source_sha256"]
    check_time()
    output = {"scope": "Two fixed semigroups; independent membership DP; no search or full-tree optimization",
              "cpu_limit_seconds": 2.0, "cpu_seconds": process_time()-START, "passed": True,
              "record": record, "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "reviewed_input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                  for name in ("cover-connectivity-check.py", "cover-connectivity-oracle.py",
                               "cover-connectivity-verification.json", "optimized-cover-boundary.py",
                               "optimized-cover-boundary.json", "verify_semigroup.py")}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
