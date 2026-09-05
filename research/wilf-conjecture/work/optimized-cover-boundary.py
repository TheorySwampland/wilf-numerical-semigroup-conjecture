#!/usr/bin/env python3
"""Bounded exact optimization of the full PF-tree/local-cover objective.

Only the declared four-generator slices are searched. A positive optimal loss
and a negative optimal Wilf certificate are distinct outcomes.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
from time import process_time

from verify_semigroup import Semigroup


def check_time(deadline):
    if process_time() >= deadline:
        raise TimeoutError("declared CPU budget exhausted")


def submasks(mask):
    current = mask
    while current:
        yield current
        current = (current - 1) & mask


def mst(vertices, weights):
    vertices = tuple(vertices)
    if len(vertices) < 2:
        return 0, ()
    reached, remaining = {vertices[0]}, set(vertices[1:])
    total, tree = 0, []
    while remaining:
        value, a, b = max((weights[min(a, b), max(a, b)], a, b)
                          for a in reached for b in remaining)
        total += value
        tree.append(tuple(sorted((a, b))))
        reached.add(b)
        remaining.remove(b)
    return total, tuple(sorted(tree))


def old_bound(s):
    pf = s.pseudofrobenius
    nongap = ((1 << s.c) - 1) & ~s.gaps
    reflected = int(format(nongap, f"0{s.c}b")[::-1], 2)
    ideals = [reflected >> (s.c - 1 - f) for f in pf]
    weights = {(i, j): (ideals[i] & ideals[j]).bit_count()
               for i, j in combinations(range(len(pf)), 2)}
    tail = sum(s.L - mask.bit_count() for mask in ideals)
    constant = (s.e - 1 - len(pf)) * s.L + tail
    weight, tree = mst(range(len(pf)), weights)
    return {"constant": constant, "tail": tail, "old_weight": weight,
            "old_bound": constant + weight, "old_tree": tree}


def local_bounds(s, deadline=float("inf")):
    """Return (lower, upper), computed without consulting true PF supports.

    The only PF information used is the upper bound #{f in PF:f>=x}.
    Supports can be computed after this routine, to audit or optimize trees.
    """
    P, gap, pf = s.generators, s.gap_list, s.pseudofrobenius
    size = 1 << len(P)
    starts = [None] * size
    common = [0] * size
    for mask in range(1, size):
        bit = mask & -mask
        p, previous = P[bit.bit_length() - 1], mask ^ bit
        own = [p + s.apery[(r - p) % s.m] for r in range(s.m)]
        if previous:
            own = [max(a, b) for a, b in zip(own, starts[previous])]
        starts[mask] = own
        for value in own:
            common[mask] |= s.gaps >> value
        common[mask] &= s.gaps
    lower, upper = {}, {}
    for x in reversed(gap):
        check_time(deadline)
        children = {i: x + p for i, p in enumerate(P) if x + p not in s}
        if not children:
            lower[x] = upper[x] = 1
            continue
        eligible = sum(1 << i for i in children)
        masks = sorted(submasks(eligible))
        capacity, total = [0] * size, [0] * size
        pair_lower, pair_upper = {}, {}
        for i, j in combinations(children, 2):
            minimal = []
            for y in sorted({x + value for value in starts[(1 << i) | (1 << j)]
                             if x + value not in s}):
                if not any(y - z in s for z in minimal):
                    minimal.append(y)
            pair_lower[i, j] = max((lower[y] for y in minimal), default=0)
            pair_upper[i, j] = min(sum(upper[y] for y in minimal),
                                    upper[children[i]], upper[children[j]])
        best = 1
        for mask in masks:
            bit = mask & -mask
            previous, i = mask ^ bit, bit.bit_length() - 1
            total[mask] = total[previous] + lower[children[i]]
            chosen = [i for i in children if mask >> i & 1]
            capacity[mask] = (mask.bit_count() if common[mask] >> x & 1 else
                              max(capacity[mask ^ (1 << i)] for i in chosen))
            best = max(best, (total[mask] + capacity[mask] - 1) // capacity[mask],
                       total[mask] - sum(pair_upper[i, j]
                                         for i, j in combinations(chosen, 2)))
        lower[x] = best
        upper[x] = min(sum(f >= x for f in pf),
                       sum(upper[y] for y in children.values()) - mst(children, pair_lower)[0])
    return lower, upper


@lru_cache(None)
def all_trees(t):
    """Each labeled tree occurs once, by its unique Prüfer sequence."""
    pairs = tuple(combinations(range(t), 2))
    edge_bit = {edge: 1 << i for i, edge in enumerate(pairs)}
    result = []
    if t == 1:
        return ((0, ()),)
    for sequence in product(range(t), repeat=t - 2):
        degree = [1] * t
        for vertex in sequence:
            degree[vertex] += 1
        edges = []
        for vertex in sequence:
            leaf = next(i for i, value in enumerate(degree) if value == 1)
            edges.append(tuple(sorted((leaf, vertex))))
            degree[leaf] -= 1
            degree[vertex] -= 1
        edges.append(tuple(i for i, value in enumerate(degree) if value == 1))
        edges = tuple(sorted(edges))
        result.append((sum(edge_bit[edge] for edge in edges), edges))
    assert len(result) == t ** (t - 2)
    assert len({mask for mask, _ in result}) == len(result)
    return tuple(result)


def exact_certificate(s, deadline):
    t = len(s.pseudofrobenius)
    assert 1 <= t <= 6
    lower, upper = local_bounds(s, deadline)
    support = {x: sum(1 << i for i, f in enumerate(s.pseudofrobenius) if f - x in s)
               for x in s.gap_list}
    assert all(1 <= lower[x] <= support[x].bit_count() <= upper[x] for x in support)
    histogram = Counter((mask, lower[x]) for x, mask in support.items())
    overlap = sum(mask.bit_count() - 1 for mask in support.values())
    pairs = tuple(combinations(range(t), 2))
    categories = []
    for (mask, ell), count in sorted(histogram.items()):
        d = mask.bit_count()
        if ell < d:
            edge_mask = sum(1 << k for k, (i, j) in enumerate(pairs)
                            if mask >> i & 1 and mask >> j & 1)
            categories.append((edge_mask, d, ell, count))
    best = None
    optimum_count = 0
    for index, (tree_mask, tree) in enumerate(all_trees(t)):
        if index % 64 == 0:
            check_time(deadline)
        loss = sum(count * min(d - ell, d - (edge_mask & tree_mask).bit_count() - 1)
                   for edge_mask, d, ell, count in categories)
        if best is None or loss < best[0]:
            best = (loss, tree)
            optimum_count = 1
        elif loss == best[0]:
            optimum_count += 1
    old = old_bound(s)
    assert old["constant"] + overlap == s.wilf
    loss, tree = best
    certificate = old["constant"] + overlap - loss
    assert certificate >= old["old_bound"]
    return {"generator": s.generators, "m": s.m, "e": s.e, "type": t,
            "c": s.c, "g": s.g, "L": s.L, "wilf": s.wilf,
            "pf": s.pseudofrobenius, "overlap": overlap, **old,
            "local_overlap": sum(value - 1 for value in lower.values()),
            "optimal_phi": overlap - loss, "optimal_loss": loss,
            "optimal_wilf_bound": certificate,
            "tree_count": len(all_trees(t)), "optimal_tree_count": optimum_count,
            "optimal_tree": [[s.pseudofrobenius[i], s.pseudofrobenius[j]] for i, j in tree],
            "support_lower_histogram": [{"mask": mask, "lower": ell, "count": count}
                                         for (mask, ell), count in sorted(histogram.items())],
            "gap_bound": [[x, lower[x], upper[x], support[x]] for x in s.gap_list]}


def candidates():
    # The diagnostic block is optimized even when its old tree already proves Wilf.
    for k in range(1, 9):
        h = (3*k+1)//2
        yield "cubic_shape_diagnostic", True, (13, 13*h+1, 13*k+3, 13*k+4)
    for r in (3, 4):
        m = r * (r + 1) - 1
        for k, q in product((2, 3, 4), repeat=2):
            yield "low_type_resonance_diagnostic", True, (m, k*m-r, k*m-r+1, q*m+1)
    # Deform only three residue patterns around the known resonance failures.
    for r in (3, 4, 8, 9, 13):
        base = r * (r + 1) - 1
        for offset, k, q, spacing, b in product((-2, -1, 0, 1, 2), (2, 3, 4),
                                               (2, 3, 4), (1, 2), (1, 2)):
            m = base + offset
            yield "resonance_local_deformation", False, (m, k*m-r, k*m-r+spacing, q*m+b)


def independent_reconstruction(record, deadline):
    """Independent membership DP, subset/set recursion, and tree-edge evaluation."""
    P, c, m = tuple(record["generator"]), record["c"], record["m"]
    member_table = [False] * (c + m)
    member_table[0] = True
    for value in range(1, len(member_table)):
        member_table[value] = any(value >= p and member_table[value-p] for p in P)
    assert not member_table[c-1] and all(member_table[c:c+m])
    def member(value):
        return value >= 0 and (value >= c or member_table[value])
    assert all(not any(member(a) and member(p-a) for a in range(1, p)) for p in P)
    gap = tuple(x for x in range(c) if not member(x))
    gap_set = set(gap)
    pf = tuple(x for x in gap if all(member(x+p) for p in P))
    assert list(pf) == list(record["pf"])
    apery = tuple(next(x for x in range(r, c+m, m) if member(x)) for r in range(m))
    def subsets(values):
        return [part for size in range(1, len(values)+1) for part in combinations(values, size)]
    def kruskal(vertices, weights):
        parent = {v: v for v in vertices}
        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v
        total = 0
        for (a, b), weight in sorted(weights.items(), key=lambda item: -item[1]):
            a, b = find(a), find(b)
            if a != b:
                parent[a] = b
                total += weight
        return total
    starts = {B: tuple(max(p+apery[(r-p) % m] for p in B) for r in range(m))
              for B in subsets(P)}
    lower, upper = {}, {}
    for x in reversed(gap):
        check_time(deadline)
        children = tuple(p for p in P if x+p in gap_set)
        if not children:
            lower[x] = upper[x] = 1
            continue
        parts = subsets(children)
        common = {B: any(x+v in gap_set for v in starts[B]) for B in parts}
        capacity = {B: max(len(Q) for Q in subsets(B) if common[Q]) for B in parts}
        pair_lower, pair_upper = {}, {}
        for p, q in combinations(children, 2):
            future = {x+v for v in starts[p, q] if x+v in gap_set}
            minimal = tuple(y for y in future if not any(z != y and member(y-z) for z in future))
            pair_lower[p, q] = max((lower[y] for y in minimal), default=0)
            pair_upper[p, q] = min(sum(upper[y] for y in minimal), upper[x+p], upper[x+q])
        lower[x] = max([1] + [value for B in parts for value in (
            (sum(lower[x+p] for p in B)+capacity[B]-1)//capacity[B],
            sum(lower[x+p] for p in B)-sum(pair_upper[p, q] for p, q in combinations(B, 2)))])
        upper[x] = min(sum(f >= x for f in pf),
                       sum(upper[x+p] for p in children)-kruskal(children, pair_lower))
    support = {x: {f for f in pf if member(f-x)} for x in gap}
    rows = [[x, lower[x], upper[x], sum(1 << i for i, f in enumerate(pf) if f in support[x])]
            for x in gap]
    assert rows == record["gap_bound"]
    t = len(pf)
    pairs = tuple(combinations(pf, 2))
    best_phi, tree_count = -1, 0
    profile = Counter((tuple(sorted(support[x])), lower[x]) for x in gap)
    # For t<=6, independently enumerate all edge subsets of the right size,
    # accepting exactly connected acyclic graphs. This is not Prüfer decoding.
    for edges in combinations(pairs, t-1):
        if tree_count % 64 == 0:
            check_time(deadline)
        adjacency = {f: set() for f in pf}
        for a, b in edges:
            adjacency[a].add(b)
            adjacency[b].add(a)
        reached = {pf[0]}
        pending = [pf[0]]
        for a in pending:
            for b in adjacency[a] - reached:
                reached.add(b)
                pending.append(b)
        if len(reached) != t:
            continue
        tree_count += 1
        phi = sum(count * max(ell-1, sum(a in vertices and b in vertices for a, b in edges))
                  for (vertices, ell), count in profile.items())
        best_phi = max(best_phi, phi)
    assert tree_count == record["tree_count"] and best_phi == record["optimal_phi"]
    n = c - len(gap)
    tail = sum(n-len([x for x in gap if f in support[x]]) for f in pf)
    constant = (len(P)-1-t)*n+tail
    assert constant == record["constant"]
    assert constant+best_phi == record["optimal_wilf_bound"]
    return {"passed": True, "tree_count": tree_count, "gap_count": len(gap),
            "optimal_phi": best_phi, "optimal_wilf_bound": constant+best_phi}


def high_type_postprocess(output_path, cpu_budget):
    """Apply the H-support connectivity criterion only to saved old-negative cases.

    Four examples are reserved to the parallel counting route. Stop at the first
    strictly positive connectivity defect; this does not assert a negative full
    Wilf certificate and does not claim to optimize the nonlinear objective.
    """
    data = json.loads(output_path.read_text())
    reserved = {(73, 74, 177, 322, 948), (83, 161, 558, 559, 580, 817, 823),
                (89, 169, 170, 179), (181, 349, 350, 363)}
    start = process_time()
    deadline = start + cpu_budget
    prepared, skipped = [], []
    records, unfinished = [], None
    stop = "saved_case_scope_exhausted"
    try:
        for old in data["high_type_negative_old_tree_unresolved"]:
            check_time(deadline)
            P = tuple(old["generator"])
            if P in reserved:
                skipped.append(P)
                continue
            s = Semigroup.from_generators(P)
            prepared.append((s.g, P, s))
        prepared.sort(key=lambda entry: (entry[0], entry[1]))
        for _, P, s in prepared:
            unfinished = P
            check_time(deadline)
            lower, upper = local_bounds(s, deadline)
            pf = s.pseudofrobenius
            support = {x: sum(1 << i for i, f in enumerate(pf) if f-x in s)
                       for x in s.gap_list}
            assert all(lower[x] <= support[x].bit_count() <= upper[x] for x in support)
            inexact = {x: mask for x, mask in support.items() if lower[x] < mask.bit_count()}
            weights = {(i, j): sum(mask >> i & 1 and mask >> j & 1 for mask in inexact.values())
                       for i, j in combinations(range(len(pf)), 2)}
            maximum, tree = mst(range(len(pf)), weights)
            Q = sum(mask.bit_count()-1 for mask in inexact.values())
            defect = Q-maximum
            assert defect >= 0
            phi = sum(max(lower[x]-1, sum(mask >> i & 1 and mask >> j & 1 for i, j in tree))
                      for x, mask in support.items())
            overlap = sum(mask.bit_count()-1 for mask in support.values())
            old = old_bound(s)
            loss = overlap-phi
            assert (defect == 0) == (loss == 0)
            assert old["constant"]+overlap == s.wilf
            records.append({"generator": P, "m": s.m, "g": s.g, "c": s.c,
                            "L": s.L, "e": s.e, "type": len(pf), "pf": pf,
                            "wilf": s.wilf, **old, "inexact_gap_count": len(inexact),
                            "Q": Q, "H_max_tree_weight": maximum, "connectivity_defect": defect,
                            "H_max_tree": [[pf[i], pf[j]] for i, j in tree],
                            "overlap": overlap, "selected_tree_phi": phi,
                            "selected_tree_loss": loss, "selected_tree_wilf_bound": old["constant"]+phi,
                            "every_tree_has_positive_loss": defect > 0,
                            "full_objective_optimized": defect == 0,
                            "inexact_gap_bound": [[x, lower[x], upper[x], mask]
                                                  for x, mask in inexact.items()]})
            unfinished = None
            if defect > 0:
                stop = "first_positive_connectivity_defect"
                break
    except TimeoutError:
        stop = "postprocess_cpu_budget"
    result = {"source": "Only the 29 saved high-type old-negative cases; no new semigroups",
              "order": "increasing (genus, generator tuple)", "reserved_other_route": skipped,
              "cpu_budget": cpu_budget, "cpu_seconds": process_time()-start,
              "eligible_count": len(prepared), "processed_count": len(records),
              "stop_reason": stop, "unfinished_candidate": unfinished, "record": records}
    data["high_type_connectivity_postprocess"] = result
    data["claim"] = ("No general theorem. Recorded nonnegative selected-tree bounds verify "
                     "individual high-type certificates; positive connectivity defect proves "
                     "positive optimal loss, not a negative optimal certificate. High-type "
                     "nonlinear optima are uncomputed unless full_objective_optimized is true. "
                     "The original 29-case list is a snapshot before postprocessing.")
    data["source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    output_path.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({key: value for key, value in result.items() if key != "record"}))
    for record in records:
        print(json.dumps({key: record[key] for key in ("generator", "type", "wilf", "Q",
              "H_max_tree_weight", "connectivity_defect", "selected_tree_wilf_bound")}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cpu-budget", type=float, default=20.0)
    parser.add_argument("--reconstruction-budget", type=float, default=3.0)
    parser.add_argument("--postprocess-only", action="store_true")
    parser.add_argument("--postprocess-cpu-budget", type=float, default=5.0)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    if args.postprocess_only:
        high_type_postprocess(args.output, args.postprocess_cpu_budget)
        return
    start = process_time()
    deadline = start + args.cpu_budget
    counts, type_counts, phase_counts = Counter(), Counter(), Counter()
    seen, records, skipped_high_negative = set(), [], []
    stop, unfinished = "declared_finite_scope_exhausted", None
    bestloss = None
    try:
        for phase, diagnostic, generators in candidates():
            check_time(deadline)
            counts["generated"] += 1
            phase_counts[phase] += 1
            generators = tuple(sorted(set(generators)))
            if len(generators) != 4 or gcd(*generators) != 1:
                counts["invalid_tuple"] += 1
                continue
            if generators in seen:
                counts["duplicate_tuple"] += 1
                continue
            seen.add(generators)
            unfinished = {"phase": phase, "generator": generators}
            s = Semigroup.from_generators(generators)
            if s.generators != generators:
                counts["nonprimitive_tuple"] += 1
                unfinished = None
                continue
            counts["canonical_four_generator_semigroup"] += 1
            t = len(s.pseudofrobenius)
            type_counts[t] += 1
            old = old_bound(s)
            if old["old_bound"] >= 0:
                counts["nonnegative_by_old_tree"] += 1
            else:
                counts["negative_old_tree"] += 1
            if t > 6:
                counts["type_above_exact_scope"] += 1
                if old["old_bound"] < 0:
                    skipped_high_negative.append({"generator": generators, "type": t, **old})
            elif diagnostic or old["old_bound"] < 0:
                result = exact_certificate(s, deadline)
                counts["exact_optimized"] += 1
                counts["labeled_trees_evaluated"] += result["tree_count"]
                counts["positive_optimal_loss"] += result["optimal_loss"] > 0
                counts["negative_optimal_certificate"] += result["optimal_wilf_bound"] < 0
                records.append({"phase": phase, **{key: value for key, value in result.items()
                                if key not in ("gap_bound", "support_lower_histogram")}})
                if bestloss is None or (result["optimal_wilf_bound"] < 0,
                    result["optimal_loss"], -result["g"]) > (bestloss["optimal_wilf_bound"] < 0,
                    bestloss["optimal_loss"], -bestloss["g"]):
                    bestloss = result
                if result["optimal_wilf_bound"] < 0:
                    stop = "negative_fully_optimized_certificate_found"
                    unfinished = None
                    break
            else:
                counts["low_type_nonnegative_prefilter_only"] += 1
            unfinished = None
    except TimeoutError:
        stop = "search_cpu_budget"
    search_seconds = process_time() - start
    reconstruction = None
    if bestloss is not None:
        start = process_time()
        reconstruction = independent_reconstruction(bestloss, start+args.reconstruction_budget)
        reconstruction["cpu_seconds"] = process_time()-start
    output = {
        "schema": 1, "scope": {
            "cubic_diagnostic": "k=1,...,8; h=floor((3k+1)/2); P=(13,13h+1,13k+3,13k+4)",
            "diagnostic": "r in {3,4}, m=r(r+1)-1, k,q in {2,3,4}, P=(m,km-r,km-r+1,qm+1)",
            "deformation": "r in {3,4,8,9,13}; m=r(r+1)-1+offset, offset in {-2,-1,0,1,2}; k,q in {2,3,4}; spacing,b in {1,2}; P=(m,km-r,km-r+spacing,qm+b)",
            "exact": "All labeled PF trees whenever type<=6 and (diagnostic or old-tree bound<0)",
            "seed": None, "search_cpu_budget": args.cpu_budget,
            "reconstruction_cpu_budget": args.reconstruction_budget},
        "count": dict(counts), "type_count": dict(sorted(type_counts.items())),
        "phase_generated": dict(phase_counts), "stop_reason": stop,
        "unfinished_candidate": unfinished, "search_cpu_seconds": search_seconds,
        "exact_record": records, "high_type_negative_old_tree_unresolved": skipped_high_negative,
        "saved_exact_diagnostic": bestloss, "independent_reconstruction": reconstruction,
        "claim": "No general theorem; unoptimized high-type cases are unresolved by this computation.",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps({key: output[key] for key in ("count", "type_count", "stop_reason", "search_cpu_seconds")}))
    if bestloss:
        print(json.dumps({key: bestloss[key] for key in ("generator", "type", "wilf", "optimal_loss", "optimal_wilf_bound")}))
    print(json.dumps(reconstruction))


if __name__ == "__main__":
    main()
