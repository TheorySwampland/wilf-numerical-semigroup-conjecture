#!/usr/bin/env python3
"""Search, with a fixed seed and a time cap, for a gap-cover bound failure."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from math import gcd
from pathlib import Path
from random import Random
from time import perf_counter

from check_gap_cover import gap_cover
from verify_semigroup import Semigroup


def verify_witness(witness: dict) -> dict:
    """Reconstruct from generators by direct recurrence; use Kruskal, not Prim."""
    generators = witness["generators"]
    m = min(generators)
    reachable = [True]
    consecutive = 0
    while consecutive < m:
        value = len(reachable)
        reachable.append(any(value >= a and reachable[value - a] for a in generators))
        consecutive = consecutive + 1 if reachable[-1] else 0
    conductor = len(reachable) - m
    gaps = [value for value in range(conductor) if not reachable[value]]
    left = [value for value in range(conductor) if reachable[value]]
    primitive = [value for value in range(1, conductor + m)
                 if reachable[value] and not any(reachable[a] and reachable[value - a]
                                                for a in range(1, value))]
    assert primitive == generators
    pf = [f for f in gaps if all(f + a >= conductor or reachable[f + a] for a in primitive)]
    covers = [{f - a for a in left if a <= f} for f in pf]
    multiplicity = {x: sum(x in cover for cover in covers) for x in gaps}
    histogram = Counter(multiplicity.values())
    assert min(multiplicity.values()) >= 1
    maximum = max(multiplicity.values())
    tail = sum(len(left) - len(cover) for cover in covers)
    overlap = sum(d - 1 for d in multiplicity.values())
    pair_sum = sum(d * (d - 1) // 2 for d in multiplicity.values())
    edges = sorted(((len(covers[i] & covers[j]), i, j) for i in range(len(pf))
                    for j in range(i + 1, len(pf))), reverse=True)
    parent = list(range(len(pf)))

    def root(vertex: int) -> int:
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    tree_weight = 0
    for weight, i, j in edges:
        a, b = root(i), root(j)
        if a != b:
            parent[a] = b
            tree_weight += weight
    pair_overlap_bound = (2 * pair_sum + maximum - 1) // maximum
    common = (len(primitive) - 1 - len(pf)) * len(left) + tail
    result = {"m": m, "e": len(primitive), "c": conductor, "g": len(gaps),
              "L": len(left), "type": len(pf), "pf": pf, "tail": tail,
              "overlap": overlap, "pair_sum": pair_sum, "max_multiplicity": maximum,
              "tree_weight": tree_weight, "pair_overlap_bound": pair_overlap_bound,
              "wilf": len(primitive) * len(left) - conductor,
              "tree_bound": common + tree_weight,
              "pair_bound": common + pair_overlap_bound,
              "combined_bound": common + max(tree_weight, pair_overlap_bound)}
    assert all(result[key] == witness[key] for key in result)
    assert gaps == witness["gaps"]
    assert {str(f): sorted(cover) for f, cover in zip(pf, covers)} == witness["covers"]
    assert {str(d): count for d, count in histogram.items()} == witness["multiplicity_histogram"]
    return {"method": "direct additive recurrence and maximum Kruskal tree",
            "all_stored_fields_match": True, "result": result,
            "maximum_multiplicity_gaps": [x for x in gaps if multiplicity[x] == maximum]}


def run(seed: int, seconds: float, limit: int, target: str) -> dict:
    rng = Random(seed)
    start = perf_counter()
    seen: set[tuple[int, ...]] = set()
    count = Counter()
    witness = None
    for index in range(limit):
        if perf_counter() - start >= seconds:
            break
        m = rng.randrange(20, 101)
        mode = index % 4
        if mode == 0:
            size = rng.randrange(4, 7)
            proposed = [m, *rng.sample(range(m + 1, 4 * m), size - 1)]
        elif mode == 1:
            a = rng.randrange(2, m - 1)
            b = rng.randrange(1, m)
            proposed = [m, m + a, m + a + 1, 2 * m + b]
        elif mode == 2:
            size = rng.randrange(4, 7)
            proposed = [m, *rng.sample(range(m + 1, 2 * m), size - 1)]
        else:
            # Four generators with one adjacent pair and a displaced fourth.
            a = rng.randrange(1, 2 * m)
            b = rng.randrange(1, 3 * m)
            proposed = [m, m + a, m + a + 1, m + b]
        count["proposals"] += 1
        key = tuple(sorted(set(proposed)))
        if key in seen or gcd(*key) != 1:
            count["duplicate_or_noncofinite"] += 1
            continue
        seen.add(key)
        s = Semigroup.from_generators(key)
        count["semigroups"] += 1
        if s.e < 4 or len(s.pseudofrobenius) <= s.e - 1:
            count["elementary_type_condition"] += 1
            continue
        count["cover_evaluations"] += 1
        data = gap_cover(s)
        assert s.wilf >= 0, s.record()
        if data[f"{target}_bound"] < 0:
            pf = s.pseudofrobenius
            covers = [{f - a for a in s.left if a <= f} for f in pf]
            histogram = Counter(sum(x in cover for cover in covers) for x in s.gap_list)
            witness = {"proposal_index": index, "mode": mode,
                       "proposed_generators": key, **s.record(), **data,
                       "multiplicity_histogram": dict(sorted(histogram.items())),
                       "covers": {f: sorted(cover) for f, cover in zip(pf, covers)}}
            break
    return {"seed": seed, "target": target, "seconds_limit": seconds, "proposal_limit": limit,
            "elapsed_seconds": perf_counter() - start, "count": dict(count),
            "stopped_on_witness": witness is not None, "witness": witness}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20260906)
    parser.add_argument("--seconds", type=float, default=55)
    parser.add_argument("--limit", type=int, default=100000)
    parser.add_argument("--target", choices=("pair", "combined"), default="pair")
    parser.add_argument("--verify", type=Path, help="independently reconstruct an existing result")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.verify:
        result = verify_witness(json.loads(args.verify.read_text())["witness"])
        rendered = json.dumps(result, indent=2) + "\n"
        if args.output:
            args.output.write_text(rendered)
        print(rendered)
        return
    result = run(args.seed, args.seconds, args.limit, args.target)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
        witness = result["witness"]
        summary = {key: value for key, value in result.items() if key != "witness"}
        summary["witness"] = None if witness is None else {
            key: witness[key] for key in ("generators", "m", "e", "c", "g", "L",
                                         "type", "wilf", "pair_bound", "tree_bound",
                                         "combined_bound", "max_multiplicity")}
        print(json.dumps(summary, indent=2))
    else:
        print(rendered)


if __name__ == "__main__":
    main()
