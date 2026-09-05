#!/usr/bin/env python3
"""All-center star checks on explicitly listed frozen semigroup records.

No generator grid, random candidate, internet access, or subprocess is used.
Primary membership is ordinary dynamic programming. The saved certificate is
independently rebuilt using the earlier Dijkstra and bit-subset implementation.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from math import gcd
from pathlib import Path
from time import process_time


HERE = Path(__file__).resolve().parent
ENTRY = HERE.parent / "ENTRY.md"
OUTPUT = HERE / "frobenius-star-boundary.json"
SOURCE = (
    "local-cover-verification.json",
    "local-cover-boundary.json",
    "pair-cover-boundary.json",
    "pair-cover-combined-boundary.json",
    "optimized-cover-boundary.json",
)
DEPENDENCY = ("verify_semigroup.py", "optimized-cover-boundary.py")
RESERVED = {
    (72, 136, 137, 145),
    (89, 169, 170, 179),
    (181, 349, 350, 363),
}
FIRST = ((19, 39, 53, 54), (19, 58, 72, 73),
         (14, 22, 23, 57, 61, 62, 63),
         (73, 74, 177, 322, 948), (83, 161, 558, 559, 580, 817, 823))


def check_time(deadline):
    if process_time() >= deadline:
        raise TimeoutError("declared single-process CPU budget")


def subsets(items):
    return tuple(B for size in range(1, len(items)+1) for B in combinations(items, size))


@dataclass
class DynamicSemigroup:
    """Membership rebuilt directly from the supplied generators."""

    P: tuple[int, ...]
    table: list[bool]
    c: int
    gap: tuple[int, ...]
    apery: tuple[int, ...]
    pf: tuple[int, ...]

    def member(self, value):
        return value >= 0 and (value >= self.c or self.table[value])

    @classmethod
    def build(cls, proposed, deadline):
        P = tuple(sorted(set(proposed)))
        assert len(P) == len(proposed) and min(P) > 1 and gcd(*P) == 1
        m = P[0]
        table, run = [True], 0
        while run < m:
            value = len(table)
            if value % 64 == 0:
                check_time(deadline)
            member = any(value >= p and table[value-p] for p in P)
            table.append(member)
            run = run+1 if member else 0
        c = len(table)-m
        def member(value):
            return value >= 0 and (value >= c or table[value])
        assert c > 0 and not member(c-1)
        assert all(member(value) for value in range(c, c+m))
        # Every decomposition contains at least one supplied primitive.
        assert all(not any(q < p and member(p-q) for q in P) for p in P)
        gap = tuple(x for x in range(c) if not member(x))
        apery = tuple(next(x for x in range(r, c+m, m) if member(x)) for r in range(m))
        pf = tuple(x for x in gap if all(member(x+p) for p in P))
        assert pf and pf[-1] == c-1
        return cls(P, table, c, gap, apery, pf)


def kruskal(vertices, weights):
    parent = {v: v for v in vertices}
    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    total = 0
    for (p, q), value in sorted(weights.items(), key=lambda item: (-item[1], item[0])):
        p, q = find(p), find(q)
        if p != q:
            parent[p] = q
            total += value
    return total


def set_recursion(s, deadline):
    """Subset/set form of the two-sided recursion; no true supports are read."""
    P, m, gap_set = s.P, s.P[0], set(s.gap)
    all_parts = subsets(P)
    parts_of = {B: subsets(B) for B in all_parts}
    minimal_start = {}
    for B in all_parts:
        check_time(deadline)
        starts = sorted({max(p+s.apery[(r-p) % m] for p in B) for r in range(m)})
        keep = []
        for value in starts:
            if not any(s.member(value-previous) for previous in keep):
                keep.append(value)
        # If v-w belongs to S, x+v being a gap forces x+w to be a gap,
        # and C(x+v) is contained in C(x+w). Thus this global ideal pruning
        # preserves both nonempty intersections and all future-support unions.
        minimal_start[B] = tuple(keep)
    lower, upper = {}, {}
    for x in reversed(s.gap):
        check_time(deadline)
        children = tuple(p for p in P if x+p in gap_set)
        if not children:
            lower[x] = upper[x] = 1
            continue
        parts = parts_of[children]
        common = {B: any(x+value in gap_set for value in minimal_start[B]) for B in parts}
        capacity = {B: max(len(Q) for Q in parts_of[B] if common[Q]) for B in parts}
        pair_lower, pair_upper = {}, {}
        for p, q in combinations(children, 2):
            future = [x+value for value in minimal_start[p, q] if x+value in gap_set]
            assert all(y > x+max(p, q) for y in future)
            pair_lower[p, q] = max((lower[y] for y in future), default=0)
            pair_upper[p, q] = min(sum(upper[y] for y in future), upper[x+p], upper[x+q])
        values = [1]
        for B in parts:
            total = sum(lower[x+p] for p in B)
            values.append((total+capacity[B]-1)//capacity[B])
            values.append(total-sum(pair_upper[p, q] for p, q in combinations(B, 2)))
        lower[x] = max(values)
        upper[x] = min(sum(f >= x for f in s.pf),
                       sum(upper[x+p] for p in children)-kruskal(children, pair_lower))
    return lower, upper


def star_record(s, deadline):
    lower, upper = set_recursion(s, deadline)
    support = {x: tuple(f for f in s.pf if s.member(f-x)) for x in s.gap}
    assert all(1 <= lower[x] <= len(C) <= upper[x] for x, C in support.items())
    delta = {x: len(C)-lower[x] for x, C in support.items()}
    n, g, t, e, F = s.c-len(s.gap), len(s.gap), len(s.pf), len(s.P), s.c-1
    W = e*n-s.c
    overlap = sum(len(C)-1 for C in support.values())
    local = sum(ell-1 for ell in lower.values())
    total_error = sum(delta.values())
    assert overlap-local == total_error
    tail = t*n-sum(len(C) for C in support.values())
    constant = (e-1-t)*n+tail
    assert constant+overlap == W
    star = []
    for f in s.pf:
        check_time(deadline)
        loss = sum(delta[x] for x, C in support.items() if f not in C)
        saving = total_error-loss
        phi = sum(max(lower[x]-1, len(C)-1 if f in C else 0) for x, C in support.items())
        assert overlap-phi == loss and phi == local+saving
        star.append({"center": f, "loss": loss, "saving": saving,
                     "phi": phi, "wilf_bound": W-loss})
    assert sum(row["saving"] for row in star) == sum(len(support[x])*delta[x] for x in s.gap)
    best = max(row["wilf_bound"] for row in star)
    frobenius = star[-1]
    B = tuple(x for x in s.gap if not s.member(F-x))
    assert len(B) == g-n
    assert all(F-x in B for x in B)
    assert frobenius["loss"] == sum(delta[x] for x in B)
    assert frobenius["wilf_bound"] == (e-2)*n-sum(1+delta[x] for x in B)
    if F % 2 == 0:
        assert F//2 in B
    return {
        "generator": s.P, "m": s.P[0], "e": e, "c": s.c, "g": g, "n": n,
        "type": t, "pf": s.pf, "F": F, "wilf": W, "tail": tail, "constant": constant,
        "overlap": overlap, "local_overlap": local, "total_local_error": total_error,
        "inexact_gap_count": sum(value > 0 for value in delta.values()),
        "star": star, "F_star_loss": frobenius["loss"],
        "F_star_wilf_bound": frobenius["wilf_bound"],
        "best_star_wilf_bound": best,
        "best_star_center": [row["center"] for row in star if row["wilf_bound"] == best],
        "F_is_best_center": frobenius["wilf_bound"] == best,
        "F_star_negative": frobenius["wilf_bound"] < 0,
        "best_center_advantage_over_F": best-frobenius["wilf_bound"],
        "double_gap_count": len(B), "double_gap_error": sum(delta[x] for x in B),
        "gap_bound": [[x, lower[x], upper[x], list(support[x]), delta[x]] for x in s.gap],
    }


def read_scope(payload):
    occurrences = []
    def add(name, path, P):
        occurrences.append({"source": name, "record": path, "generator": tuple(P)})
    for index, row in enumerate(payload[SOURCE[0]]["example"]):
        add(SOURCE[0], f"example[{index}]", row["generator"])
    for index, row in enumerate(payload[SOURCE[1]]["full_local_evaluation"]):
        add(SOURCE[1], f"full_local_evaluation[{index}]", row["generator"])
    for name in SOURCE[2:4]:
        add(name, "witness", payload[name]["witness"]["generators"])
    for field in ("high_type_negative_old_tree_unresolved", "exact_record"):
        for index, row in enumerate(payload[SOURCE[4]][field]):
            add(SOURCE[4], f"{field}[{index}]", row["generator"])
    source_of = {}
    for row in occurrences:
        P = row["generator"]
        assert P == tuple(sorted(set(P)))
        source_of.setdefault(P, []).append({k: v for k, v in row.items() if k != "generator"})
    rank = {P: i for i, P in enumerate(FIRST)}
    order = sorted((P for P in source_of if P not in RESERVED),
                   key=lambda P: (rank.get(P, len(FIRST)), P[0], P))
    return {"selection": "Only the listed frozen JSON records; no regenerated candidate grid",
            "source_selector": {
                SOURCE[0]: "example[*].generator",
                SOURCE[1]: "full_local_evaluation[*].generator",
                SOURCE[2]: "witness.generators", SOURCE[3]: "witness.generators",
                SOURCE[4]: "high_type_negative_old_tree_unresolved[*].generator and exact_record[*].generator"},
            "input_occurrence_count": len(occurrences), "unique_input_count": len(source_of),
            "reserved_previously_checked": [P for P in sorted(source_of) if P in RESERVED],
            "reserved_reason": "Parallel counting route already checked every star center for these three semigroups",
            "eligible_count": len(order), "eligible_order": order,
            "input": [{"generator": P, "origin": source_of[P]} for P in sorted(source_of)]}


def independent_check(record, deadline):
    """Dijkstra membership and bit-subset recursion independently rebuild one record."""
    from verify_semigroup import Semigroup
    spec = importlib.util.spec_from_file_location("star_independent_optimized", HERE / DEPENDENCY[1])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    s = Semigroup.from_generators(tuple(record["generator"]))
    assert s.generators == tuple(record["generator"])
    assert (s.c, s.g, s.L, s.pseudofrobenius) == (
        record["c"], record["g"], record["n"], tuple(record["pf"]))
    lower, upper = module.local_bounds(s, deadline)
    rows = []
    for x in s.gap_list:
        C = [f for f in s.pseudofrobenius if f-x in s]
        rows.append([x, lower[x], upper[x], C, len(C)-lower[x]])
    assert rows == record["gap_bound"]
    center_bounds = []
    for f in s.pseudofrobenius:
        check_time(deadline)
        edges = [(f, h) for h in s.pseudofrobenius if h != f]
        phi = sum(max(lower[x]-1, sum(a-x in s and b-x in s for a, b in edges))
                  for x in s.gap_list)
        center_bounds.append(record["constant"]+phi)
    assert center_bounds == [row["wilf_bound"] for row in record["star"]]
    F = s.c-1
    paired = [x for x in s.gap_list if F-x not in s]
    error = sum(len([f for f in s.pseudofrobenius if f-x in s])-lower[x] for x in paired)
    assert s.wilf-error == record["F_star_wilf_bound"]
    return {"passed": True, "generator": s.generators, "gap_count": s.g,
            "star_center_count": len(center_bounds), "center_wilf_bound": center_bounds,
            "F_star_wilf_bound": center_bounds[-1],
            "method": "Dijkstra membership, bit-subset recursion, explicit star-edge objective"}


def selection_key(record):
    return (record["F_star_negative"], not record["F_is_best_center"],
            record["best_center_advantage_over_F"],
            Fraction(record["F_star_loss"], max(1, record["wilf"])), -record["g"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=20.0)
    args = parser.parse_args()
    if not __debug__:
        parser.error("enabled assertions are required; do not use python -O")
    if not 0 < args.seconds <= 20:
        parser.error("single-process CPU budget must lie in (0,20]")
    started = process_time()
    deadline = started+args.seconds
    reserve = min(3.0, args.seconds/4)
    search_deadline = deadline-reserve
    paths = {name: HERE/name for name in (*SOURCE, *DEPENDENCY)}
    paths["../ENTRY.md"] = ENTRY
    raw = {name: path.read_bytes() for name, path in paths.items()}
    input_hash = {name: sha256(content).hexdigest() for name, content in raw.items()}
    payload = {name: json.loads(raw[name]) for name in SOURCE}
    scope = read_scope(payload)
    count, records = Counter(), []
    selected, first_nonbest, unfinished = None, None, None
    stop = "declared_frozen_scope_exhausted"
    try:
        for P in scope["eligible_order"]:
            check_time(search_deadline)
            unfinished = P
            count["attempted"] += 1
            s = DynamicSemigroup.build(P, search_deadline)
            count["membership_reconstructed"] += 1
            result = star_record(s, search_deadline)
            count["completed_semigroup"] += 1
            count["star_centers_evaluated"] += len(result["star"])
            count["F_not_best_center"] += not result["F_is_best_center"]
            count["negative_F_star_certificate"] += result["F_star_negative"]
            records.append({key: value for key, value in result.items() if key != "gap_bound"})
            if selected is None or selection_key(result) > selection_key(selected):
                selected = result
            if not result["F_is_best_center"] and first_nonbest is None:
                first_nonbest = result
            unfinished = None
            if result["F_star_negative"]:
                stop = "first_negative_F_star_certificate"
                break
    except TimeoutError:
        stop = "search_cpu_budget_with_independent_check_reserved"
    search_seconds = process_time()-started
    verification = None
    if selected is not None:
        verification_started = process_time()
        try:
            verification = independent_check(selected, deadline)
        except TimeoutError:
            verification = {"passed": False, "status": "independent_check_cpu_budget"}
        verification["cpu_seconds"] = process_time()-verification_started
    assert all(sha256(path.read_bytes()).hexdigest() == input_hash[name] for name, path in paths.items())
    result = {
        "schema": 1, "scope": scope, "guard": {"assertions_enabled": __debug__,
            "single_process_cpu_limit": args.seconds, "independent_check_reserved_seconds": reserve,
            "stop_on_first_negative_F_star": True, "continue_after_nonbest_F_center": True},
        "input_sha256": input_hash, "input_integrity_after_run": "unchanged",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "count": dict(count), "stop_reason": stop, "unfinished_candidate": unfinished,
        "search_cpu_seconds": search_seconds, "record": records,
        "first_F_not_best_center": first_nonbest, "saved_diagnostic": selected,
        "independent_fixed_check": verification,
        "claim": "Finite frozen-input checks only. Nonoptimal F center and negative F-star certificate are separate claims. Neither is a counterexample to Wilf.",
    }
    result["total_cpu_seconds"] = process_time()-started
    assert result["total_cpu_seconds"] <= args.seconds
    OUTPUT.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({key: result[key] for key in ("count", "stop_reason", "search_cpu_seconds", "total_cpu_seconds")}))
    if selected:
        print(json.dumps({key: selected[key] for key in ("generator", "wilf", "F_star_wilf_bound",
              "best_star_wilf_bound", "best_star_center", "F_is_best_center")}))
    print(json.dumps(verification))


if __name__ == "__main__":
    main()
