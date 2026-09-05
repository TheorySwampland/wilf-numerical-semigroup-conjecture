#!/usr/bin/env python3
"""Fixed support-tree diagnostics and a cycle-correction audit; no search."""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
from time import process_time

from verify_semigroup import Semigroup


HERE = Path(__file__).resolve().parent
FIXED = (
    (73, 74, 177, 322, 948),
    (83, 161, 558, 559, 580, 817, 823),
    (89, 169, 170, 179),
    (181, 349, 350, 363),
)


def module(filename):
    spec = importlib.util.spec_from_file_location(filename.replace("-", "_"), HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def maximum_tree(t, weights):
    parent = list(range(t))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    result, total = [], 0
    for (i, j), weight in sorted(weights.items(), key=lambda row: (-row[1], row[0])):
        a, b = root(i), root(j)
        if a != b:
            parent[a] = b
            result.append((i, j))
            total += weight
    assert len(result) == t - 1
    return total, result


def threshold_rank_sum(t, weights):
    total, previous = 0, 0
    for level in sorted(set(weights.values()) - {0}):
        parent = list(range(t))

        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i

        rank = 0
        for (i, j), weight in weights.items():
            if weight >= level:
                a, b = root(i), root(j)
                if a != b:
                    parent[a] = b
                    rank += 1
        total += (level - previous) * rank
        previous = level
    return total


def joint_overlap_from_apery(s, terminals):
    anchor = min(terminals)
    shift = [f - anchor for f in terminals]
    start = [max(s.apery[(r + delta) % s.m] - delta for delta in shift)
             for r in range(s.m)]
    return sum(max(0, 1 + (anchor - 1 - value) // s.m) for value in start)


def fixed_record(generators, bounds, peel, deadline):
    s = Semigroup.from_generators(generators)
    lower, upper = bounds(s, deadline)
    pf, t = s.pseudofrobenius, len(s.pseudofrobenius)
    support = {x: sum(1 << i for i, f in enumerate(pf) if f - x in s)
               for x in s.gap_list}
    assert all(1 <= lower[x] <= mask.bit_count() <= upper[x]
               for x, mask in support.items())
    assert all(lower[x] == mask.bit_count() for x, mask in support.items()
               if mask.bit_count() <= 2)
    inexact = {x: mask for x, mask in support.items() if lower[x] < mask.bit_count()}
    weights = {(i, j): sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                          for mask in inexact.values()) for i, j in combinations(range(t), 2)}
    demand = sum(mask.bit_count() - 1 for mask in inexact.values())
    best_weight, tree = maximum_tree(t, weights)
    assert best_weight == threshold_rank_sum(t, weights)
    defect = demand - best_weight
    peeled = peel(inexact.values(), pf)
    assert peeled["success"] == (defect == 0)
    overlap = sum(mask.bit_count() - 1 for mask in support.values())
    loss = sum(min(mask.bit_count() - lower[x], mask.bit_count() - 1 - sum(
        bool(mask >> i & 1) and bool(mask >> j & 1) for i, j in tree))
        for x, mask in support.items())
    assert 0 <= loss <= defect
    lower_loss = (defect + t - 3) // (t - 2) if t >= 4 else 0
    assert lower_loss <= loss
    core_witness = []
    remaining = sum(1 << pf.index(f) for f in peeled["remaining"])
    if not peeled["success"]:
        for f in peeled["remaining"]:
            for h in peeled["remaining"]:
                if f == h:
                    continue
                i, j = pf.index(f), pf.index(h)
                x = next(x for x, mask in inexact.items()
                         if mask >> i & 1 and not mask >> j & 1
                         and (mask & remaining).bit_count() >= 2)
                core_witness.append({"leaf_candidate": f, "attachment_candidate": h,
                                     "witness_gap": x})
    # This single fixed cycle is a diagnostic, not a Hamiltonian-cycle search.
    cycle_edges = [(i, (i + 1) % t) for i in range(t)]
    cycle_loss = None
    cycle_overlap = None
    if t >= 3:
        all_mask = (1 << t) - 1
        cycle_overlap = sum(mask == all_mask for mask in support.values())
        assert cycle_overlap == joint_overlap_from_apery(s, pf)
        cycle_loss = 0
        for x, mask in support.items():
            edge_count = sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                             for i, j in cycle_edges)
            rank = edge_count - (mask == all_mask)
            assert 0 <= rank <= mask.bit_count() - 1
            cycle_loss += mask.bit_count() - 1 - max(lower[x] - 1, rank)
        if t <= 4:
            assert cycle_loss == 0
    histogram = Counter((mask, lower[x]) for x, mask in inexact.items())
    helly_witness = None
    if generators == (89, 169, 170, 179):
        prescribed_supports = (
            {1280, 1289, 1298, 1307, 1316},
            {1280, 1343, 1438, 1439, 1440},
            {1307, 1316, 1325, 1334, 1343, 1433, 1434},
        )
        prescribed_masks = [sum(1 << pf.index(f) for f in values)
                            for values in prescribed_supports]
        witness_gaps = tuple(next(x for x, mask in inexact.items() if mask == target)
                             for target in prescribed_masks)
        witness_masks = [inexact[x] for x in witness_gaps]
        assert [lower[x] for x in witness_gaps] == [4, 4, 6]
        assert all(a & b for a, b in combinations(witness_masks, 2))
        assert witness_masks[0] & witness_masks[1] & witness_masks[2] == 0
        assert not peel(witness_masks, pf)["success"]
        helly_witness = {
            "gap": [{"gap": x, "local_lower": lower[x],
                     "support": [pf[i] for i in range(t) if support[x] >> i & 1]}
                    for x in witness_gaps],
            "pair_intersection": [[pf[i] for i in range(t) if a & b & (1 << i)]
                                  for a, b in combinations(witness_masks, 2)],
            "triple_intersection": [],
            "universal_tree_loss_lower_bound": 1,
        }
    return {"generator": list(s.generators), "pf": list(pf), "type": t,
            "wilf": s.wilf, "actual_overlap": overlap,
            "local_overlap_lower_bound": sum(ell - 1 for ell in lower.values()),
            "inexact_gap_count": len(inexact), "inexact_support_count": len(set(inexact.values())),
            "inexact_tree_demand": demand, "inexact_mst_weight": best_weight,
            "connectivity_defect": defect, "minimum_full_loss_lower_bound": lower_loss,
            "inexact_mst_full_loss": loss, "inexact_mst_wilf_bound": s.wilf - loss,
            "inexact_mst_tree": [[pf[i], pf[j]] for i, j in tree],
            "leaf_peeling": peeled, "core_witness": core_witness,
            "helly_witness": helly_witness,
            "fixed_ascending_cycle_loss": cycle_loss,
            "all_terminal_joint_overlap": cycle_overlap,
            "inexact_support_histogram": [
                {"support": [pf[i] for i in range(t) if mask >> i & 1],
                 "local_lower": ell, "gap_count": count}
                for (mask, ell), count in sorted(histogram.items())]}


def abstract_four_cycle_audit():
    # A declared abstract obstruction, not an assertion of semigroup realization.
    family = [15 ^ (1 << i) for i in range(4)]
    tree_weight, _ = maximum_tree(4, {
        (i, j): sum(bool(mask >> i & 1) and bool(mask >> j & 1) for mask in family)
        for i, j in combinations(range(4), 2)})
    assert sum(mask.bit_count() - 1 for mask in family) - tree_weight == 2
    star = [(0, 1), (0, 2), (0, 3)]
    star_loss = sum(min(1, mask.bit_count() - 1 - sum(
        bool(mask >> i & 1) and bool(mask >> j & 1) for i, j in star))
        for mask in family)
    assert star_loss == 1
    cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
    for mask in range(1, 16):
        d = mask.bit_count()
        ell = d if d <= 2 else 2
        rank = sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                   for i, j in cycle) - (mask == 15)
        assert max(ell - 1, rank) == d - 1
    return {"scope": "abstract four triple complements; no semigroup realization claimed",
            "connectivity_defect": 2, "minimum_tree_full_loss": 1,
            "four_cycle_full_loss": 0, "nonempty_subsets_checked": 15}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--output", type=Path, default=HERE / "cover-connectivity-verification.json")
    args = parser.parse_args()
    if not 0 < args.seconds <= 15:
        parser.error("fixed verification CPU limit must be in (0, 15]")
    started = process_time()
    deadline = started + args.seconds
    optimized = module("optimized-cover-boundary.py")
    oracle = module("cover-connectivity-oracle.py")
    result = {"status": "fixed verification; no semigroup search",
              "cpu_limit_seconds": args.seconds,
              "abstract_cycle": abstract_four_cycle_audit(),
              "fixed": [fixed_record(P, optimized.local_bounds, oracle.peel_support, deadline)
                        for P in FIXED],
              "source_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                                for name in (Path(__file__).name, "optimized-cover-boundary.py",
                                             "cover-connectivity-oracle.py", "verify_semigroup.py")}}
    result["cpu_seconds"] = process_time() - started
    assert result["cpu_seconds"] <= args.seconds
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["cpu_seconds"],
                      "fixed": [{key: row[key] for key in (
                          "generator", "type", "wilf", "inexact_gap_count",
                          "inexact_support_count", "connectivity_defect",
                          "inexact_mst_full_loss", "inexact_mst_wilf_bound",
                          "fixed_ascending_cycle_loss")} for row in result["fixed"]]}, indent=2))


if __name__ == "__main__":
    main()
