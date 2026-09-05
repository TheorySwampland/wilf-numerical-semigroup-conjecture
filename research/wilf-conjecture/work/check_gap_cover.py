#!/usr/bin/env python3
"""Check the gap-cover identity and maximum-spanning-tree lower bound."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from verify_semigroup import Semigroup, iter_semigroups


def gap_cover(s: Semigroup) -> dict:
    if not s.g:
        return {"type": 0, "tail": 0, "overlap": 0, "tree_weight": 0,
                "tree_bound": 0, "tree": [], "max_multiplicity": 0,
                "pair_sum": 0, "pair_overlap_bound": 0, "pair_bound": 0,
                "combined_bound": 0}
    pf = s.pseudofrobenius
    covers = [frozenset(f - a for a in s.left if a <= f) for f in pf]
    gaps = frozenset(s.gap_list)
    assert frozenset().union(*covers) == gaps
    assert all(f in covers[i] and all(f not in covers[j]
               for j in range(len(pf)) if j != i) for i, f in enumerate(pf))
    tail = sum(s.L - len(cover) for cover in covers)
    multiplicities = [sum(x in cover for cover in covers) for x in gaps]
    overlap = sum(d - 1 for d in multiplicities)
    weights = [[len(a & b) for b in covers] for a in covers]
    for i, f in enumerate(pf):
        for j in range(i + 1, len(pf)):
            h = pf[j]
            assert weights[i][j] == sum(a + h - f in s for a in s.left if a <= f)
    # Prim's algorithm for a maximum spanning tree of the complete graph.
    reached = {0}
    remaining = set(range(1, len(pf)))
    tree = []
    while remaining:
        weight, i, j = max((weights[i][j], i, j)
                           for i in reached for j in remaining)
        tree.append([pf[i], pf[j], weight])
        reached.add(j)
        remaining.remove(j)
    tree_weight = sum(edge[2] for edge in tree)
    bound = (s.e - 1 - len(pf)) * s.L + tail + tree_weight
    max_multiplicity = max(multiplicities)
    pair_sum = sum(weights[i][j] for i in range(len(pf))
                   for j in range(i + 1, len(pf)))
    assert pair_sum == sum(d * (d - 1) // 2 for d in multiplicities)
    pair_overlap_bound = (2 * pair_sum + max_multiplicity - 1) // max_multiplicity
    pair_bound = (s.e - 1 - len(pf)) * s.L + tail + pair_overlap_bound
    assert tree_weight <= overlap
    assert pair_overlap_bound <= overlap
    if max_multiplicity <= 2:
        assert pair_overlap_bound == overlap
    assert s.wilf == (s.e - 1 - len(pf)) * s.L + tail + overlap
    assert bound <= s.wilf
    return {"type": len(pf), "pf": list(pf), "tail": tail,
            "overlap": overlap, "tree_weight": tree_weight,
            "tree_bound": bound, "tree": tree,
            "max_multiplicity": max_multiplicity, "pair_sum": pair_sum,
            "pair_overlap_bound": pair_overlap_bound, "pair_bound": pair_bound,
            "combined_bound": max(bound, pair_bound)}


def scan(max_genus: int) -> dict:
    counts = {"total": 0, "positive_genus": 0, "type_condition": 0,
              "tree_certificate": 0, "tree_extends_type": 0,
              "tree_exact": 0, "tree_inconclusive": 0,
              "pair_certificate": 0, "combined_certificate": 0,
              "pair_rescues_tree": 0, "combined_inconclusive": 0}
    witnesses: dict[str, dict] = {}

    def remember(name: str, s: Semigroup, data: dict) -> None:
        candidate = {**s.record(), **data}
        previous = witnesses.get(name)
        if previous is None or (s.g, s.generators) < (previous["g"], tuple(previous["generators"])):
            witnesses[name] = candidate

    for s in iter_semigroups(max_genus):
        counts["total"] += 1
        data = gap_cover(s)
        if not s.g:
            continue
        counts["positive_genus"] += 1
        type_ok = data["type"] <= s.e - 1
        tree_ok = data["tree_bound"] >= 0
        counts["type_condition"] += type_ok
        counts["tree_certificate"] += tree_ok
        counts["tree_extends_type"] += tree_ok and not type_ok
        counts["tree_exact"] += data["tree_bound"] == s.wilf
        counts["tree_inconclusive"] += not tree_ok
        pair_ok = data["pair_bound"] >= 0
        counts["pair_certificate"] += pair_ok
        counts["combined_certificate"] += tree_ok or pair_ok
        counts["pair_rescues_tree"] += pair_ok and not tree_ok
        counts["combined_inconclusive"] += not (tree_ok or pair_ok)
        if tree_ok and not type_ok:
            remember("tree_extends_type", s, data)
        if not tree_ok:
            remember("tree_inconclusive", s, data)
        if data["tree_bound"] < s.wilf:
            remember("strict_tree_loss", s, data)
        if not (tree_ok or pair_ok):
            remember("combined_inconclusive", s, data)
    return {"scope": {"max_genus": max_genus, "arithmetic": "exact integer",
                       "purpose": "formula check and certificate coverage; not a general proof"},
            "count": counts, "witness": witnesses}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-genus", type=int, default=18)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.max_genus < 0:
        parser.error("--max-genus must be nonnegative")
    result = scan(args.max_genus)
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)


if __name__ == "__main__":
    main()
