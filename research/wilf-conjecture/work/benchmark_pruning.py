#!/usr/bin/env python3
"""Compare two proved, conditional descendant-pruning criteria exactly."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import platform
from time import perf_counter

from verify_semigroup import Semigroup, verify_invariants


def values(s: Semigroup, cap: int) -> dict:
    left_primitive = (s.generator_mask & ((1 << s.c) - 1)).bit_count()
    surviving = s.e + s.g - cap
    k = max(4, left_primitive, surviving)
    ordinary = s.c == s.m or s.c == 0
    return {"e_l": left_primitive, "surviving_budget": surviving, "K": k,
            "A": not ordinary and 3 * left_primitive >= s.m,
            "B": 3 * surviving >= s.m,
            "C": 3 * s.L >= cap,
            "joint": (k - 1) * s.L >= cap}


def subtree(root: Semigroup, cap: int) -> list[Semigroup]:
    result = []
    pending = [root]
    while pending:
        s = pending.pop()
        result.append(s)
        if s.g < cap:
            pending.extend(s.children())
    return result


def subtree_size(nodes: list[Semigroup], root: Semigroup) -> dict[int, int]:
    sizes = {s.gaps: 1 for s in nodes}
    assert len(sizes) == len(nodes)
    for s in sorted(nodes, key=lambda item: item.g, reverse=True):
        if s.gaps != root.gaps:
            parent = s.gaps ^ (1 << (s.c - 1))
            assert parent in sizes
            sizes[parent] += sizes[s.gaps]
    assert sizes[root.gaps] == len(nodes)
    return sizes


def traverse(root: Semigroup, cap: int, enhanced: bool,
             sizes: dict[int, int]) -> dict:
    started = perf_counter()
    order = ("A", "B", "joint" if enhanced else "C")
    pending = [Semigroup(root.gaps)]
    counters: Counter[str] = Counter()
    hit_count: Counter[str] = Counter()
    eval_count: Counter[str] = Counter()
    saving: Counter[str] = Counter()
    while pending:
        s = pending.pop()
        counters["visited"] += 1
        assert s.wilf >= 0
        if s.g == cap:
            counters["terminal_at_genus_cap"] += 1
            continue
        effective = s.generator_mask & ~((1 << s.c) - 1)
        if not effective:
            counters["terminal_without_child"] += 1
            continue
        v = values(s, cap)
        cut = False
        for certificate in order:
            eval_count[certificate] += 1
            if v[certificate]:
                hit_count[certificate] += 1
                saving[certificate] += sizes[s.gaps] - 1
                cut = True
                break
        if not cut:
            counters["expanded"] += 1
            pending.extend(s.children())
    assert counters["visited"] + sum(saving.values()) == sizes[root.gaps]
    return {"visited": counters["visited"],
            "expanded": counters["expanded"],
            "terminal_at_genus_cap": counters["terminal_at_genus_cap"],
            "terminal_without_child": counters["terminal_without_child"],
            "cut_count": dict(hit_count),
            "certificate_evaluation_count": dict(eval_count),
            "omitted_descendant_count": dict(saving),
            "elapsed_seconds": round(perf_counter() - started, 6)}


def benchmark(root: Semigroup, cap: int, include_records: bool = False) -> dict:
    started = perf_counter()
    nodes = subtree(root, cap)
    sizes = subtree_size(nodes, root)
    distribution: Counter[str] = Counter()
    distribution["joint_only"] = 0
    witnesses = []
    for s in nodes:
        assert s.wilf >= 0
        v = values(s, cap)
        for certificate in ("A", "B", "C", "joint"):
            distribution[certificate] += bool(v[certificate])
        original = v["A"] or v["B"] or v["C"]
        enhanced = v["A"] or v["B"] or v["joint"]
        assert not original or enhanced
        distribution["original_union"] += bool(original)
        distribution["enhanced_union"] += bool(enhanced)
        if enhanced and not original:
            distribution["joint_only"] += 1
            if len(witnesses) < 3:
                witnesses.append(s.record() | v)
    full_elapsed = perf_counter() - started
    original_run = traverse(root, cap, False, sizes)
    enhanced_run = traverse(root, cap, True, sizes)
    assert enhanced_run["visited"] <= original_run["visited"]
    result = {"root": root.record(), "genus_cap": cap,
              "complete_subtree_count": len(nodes),
              "max_observed_genus": max(s.g for s in nodes),
              "full_subtree_enumeration_and_census_seconds": round(full_elapsed, 6),
              "certificate_count_on_complete_subtree": dict(distribution),
              "original_A_or_B_or_C": original_run,
              "enhanced_A_or_B_or_joint": enhanced_run,
              "additional_nodes_omitted": original_run["visited"] - enhanced_run["visited"],
              "joint_only_sample": witnesses}
    if include_records:
        result["all_descendants_including_root"] = [
            s.record() | values(s, cap)
            for s in sorted(nodes, key=lambda item: (item.g, item.gaps))]
    return result


def check_all_descendant_pairs(root: Semigroup, cap: int) -> dict:
    """Directly verify each applicable certificate on every descendant pair."""
    nodes = subtree(root, cap)
    by_mask = {s.gaps: s for s in nodes}
    checks: Counter[str] = Counter()
    for descendant in nodes:
        verify_invariants(descendant)
        ancestor = descendant
        while True:
            v = values(ancestor, cap)
            assert descendant.L >= ancestor.L
            assert descendant.e >= v["e_l"]
            assert descendant.e >= ancestor.e - (descendant.g - ancestor.g)
            checks["ancestor_descendant_pair"] += 1
            for certificate in ("A", "B", "C", "joint"):
                if not v[certificate]:
                    continue
                checks[certificate] += 1
                assert descendant.wilf >= 0
                if certificate in ("A", "B"):
                    assert 3 * descendant.e >= descendant.m
                elif descendant.e >= 4:
                    k = 4 if certificate == "C" else v["K"]
                    bound = (k - 1) * ancestor.L - cap
                    assert bound >= 0
                    assert descendant.wilf >= bound
            if ancestor.gaps == root.gaps:
                break
            parent = ancestor.gaps ^ (1 << (ancestor.c - 1))
            ancestor = by_mask[parent]
    return {"root_generators": list(root.generators), "genus_cap": cap,
            "semigroup_count": len(nodes), "check_count": dict(checks)}


def audit_witness_ancestor_path(witness: Semigroup, cap: int) -> dict:
    path = []
    current = witness
    while True:
        v = values(current, cap)
        assert not (v["A"] or v["B"] or v["C"])
        path.append({"g": current.g, "m": current.m, "e": current.e,
                     "c": current.c, "L": current.L} | v)
        if not current.gaps:
            break
        current = Semigroup(current.gaps ^ (1 << (current.c - 1)))
    path.reverse()
    return {"all_ancestors_fail_original_union": True,
            "ancestor_count_including_N_and_witness": len(path),
            "first_joint_hit_genus": next(row["g"] for row in path if row["joint"]),
            "path_from_N": path}


def check_infinite_family_samples() -> list[dict]:
    result = []
    for a in (5, 6, 10, 20):
        m = 3 * a + 1
        right = (12 * a + 1, 12 * a + 2, 12 * a + 3)
        s = Semigroup.from_generators((*range(m, m + a), *right))
        cap = 9 * a + 1
        v = values(s, cap)
        assert (s.m, s.e, s.c, s.g, s.L, v["e_l"], s.wilf) == (
            m, a + 3, 9 * a + 3, 6 * a + 3, 3 * a, a, 3 * a * a - 3)
        assert not (v["A"] or v["B"] or v["C"]) and v["joint"]
        nodes = subtree(s, cap)
        expected_masks = {s.gaps | sum(1 << right[i] for i in range(3)
                                       if subset & (1 << i))
                          for subset in range(8)}
        assert {t.gaps for t in nodes} == expected_masks
        for t in nodes:
            verify_invariants(t)
        sizes = subtree_size(nodes, s)
        original = traverse(s, cap, False, sizes)
        enhanced = traverse(s, cap, True, sizes)
        assert original["visited"] == 4 and enhanced["visited"] == 1
        result.append({"a": a, "m": m, "e": s.e, "e_l": v["e_l"],
                       "c": s.c, "g": s.g, "L": s.L, "W": s.wilf,
                       "G": cap, "complete_subtree_count": len(nodes),
                       "original_visited": original["visited"],
                       "enhanced_visited": enhanced["visited"]})
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-genus", type=int, default=20)
    parser.add_argument("--audit-genus", type=int, default=12)
    parser.add_argument("--output", type=Path, default=Path("pruning-benchmark.json"))
    args = parser.parse_args()
    if args.max_genus < 0 or args.audit_genus < 0:
        parser.error("genus bounds must be nonnegative")
    ordinary_root = Semigroup(0)
    witness = Semigroup.from_generators([16, 17, 18, 19, 20, 61, 62, 63])
    witness_cap = 46
    v = values(witness, witness_cap)
    assert not (v["A"] or v["B"] or v["C"]) and v["joint"]
    result = {
        "scope": "pruning benchmark with local C/joint proof and input-cited A/B theorem; not general Wilf proof",
        "dependency": {
            "A_and_B": "input-cited theorem: e >= m/3 implies Wilf",
            "C_and_joint": "local proof: modular-proof.md two-dimensional theorem plus apery-route.md D >= R; e <= 3 implies Wilf"},
        "environment": {"python": platform.python_version(),
                        "platform": platform.platform()},
        "small_tree_direct_descendant_audit": [
            check_all_descendant_pairs(ordinary_root, cap)
            for cap in range(args.audit_genus + 1)],
        "from_N": benchmark(ordinary_root, args.max_genus),
        "targeted_nonredundancy": benchmark(witness, witness_cap, include_records=True),
        "targeted_ancestor_path_audit": audit_witness_ancestor_path(witness, witness_cap),
        "targeted_direct_descendant_audit": check_all_descendant_pairs(witness, witness_cap),
        "infinite_nonredundancy_family_sample": check_infinite_family_samples()}
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for label in ("from_N", "targeted_nonredundancy"):
        r = result[label]
        print(label, "complete", r["complete_subtree_count"],
              "original visited", r["original_A_or_B_or_C"]["visited"],
              "enhanced visited", r["enhanced_A_or_B_or_joint"]["visited"],
              "additional omitted", r["additional_nodes_omitted"])
    print("all direct descendant audits and coverage counts passed")


if __name__ == "__main__":
    main()
