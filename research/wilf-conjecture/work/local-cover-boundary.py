#!/usr/bin/env python3
"""Bounded adversarial search for a negative local-cover tree certificate.

This searches failures of a sufficient condition, not counterexamples to Wilf.
Existing verification code and data are imported read-only and never rewritten.
"""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import platform
from random import Random
from time import perf_counter

from verify_semigroup import Semigroup


SEED = (89, 169, 170, 179)


def candidates(seed: int):
    """Five small structural slices, followed by at most 96 local mutations."""
    for d in (10, 11, 12, 13, 14, 15, 16, 17, 9, 8, 7, 6, 5):
        m = d * (d + 1) - 1
        yield "quadratic_resonance", (m, 2*m-d, 2*m-d+1, 2*m+1)
    for m in (65, 73, 81, 89, 97, 105, 113, 121, 137, 153):
        yield "fixed_residue", (m, 2*m-9, 2*m-8, 2*m+1)
    for k in (2, 3, 4):
        for q in (2, 3, 4):
            yield "integer_layer", (89, 89*k-9, 89*k-8, 89*q+1)
    for b in range(1, 8):
        yield "last_residue", (89, 169, 170, 178+b)
    for spacing in range(1, 8):
        yield "adjacent_spacing", (89, 169, 169+spacing, 179)
    random = Random(seed)
    for _ in range(96):
        m = random.choice((73, 81, 89, 97, 105, 113, 127, 149))
        d = random.randrange(5, 16)
        spacing = random.randrange(1, 6)
        b = random.randrange(1, 7)
        yield "seeded_local_mutation", (m, 2*m-d, 2*m-d+spacing, 2*m+b)


def old_tree_bound(s: Semigroup) -> dict:
    """Compute the original PF maximum-tree bound with gap-set bit operations."""
    pf = s.pseudofrobenius
    nongap = ((1 << s.c) - 1) & ~s.gaps
    reflected = int(format(nongap, f"0{s.c}b")[::-1], 2)
    ideals = [reflected >> (s.c - 1 - f) for f in pf]
    assert all(mask & ~s.gaps == 0 for mask in ideals)
    tail = sum(s.L - mask.bit_count() for mask in ideals)
    constant = (s.e - 1 - len(pf)) * s.L + tail
    edges = {(i, j): (ideals[i] & ideals[j]).bit_count()
             for i in range(len(pf)) for j in range(i + 1, len(pf))}
    reached = {0}
    remaining = set(range(1, len(pf)))
    total = 0
    while remaining:
        weight, _, target = max(
            (edges[min(i, j), max(i, j)], i, j)
            for i in reached for j in remaining)
        total += weight
        reached.add(target)
        remaining.remove(target)
    return {"m": s.m, "e": s.e, "g": s.g, "c": s.c, "L": s.L,
            "type": len(pf), "tail": tail, "constant_term": constant,
            "old_tree_weight": total, "old_tree_wilf_bound": constant + total}


def reconstruct_and_exchange(witness: dict, deadline: float) -> dict:
    """Rebuild the fixed witness independently, then try improving tree swaps."""
    original = witness["full_local_certificate"]
    P = tuple(original["generator"])
    m, c = min(P), original["c"]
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
    assert list(gap) == witness["gap"] and list(pf) == original["pf"]
    apery = tuple(next(x for x in range(r, c+m, m) if member(x)) for r in range(m))
    assert list(apery) == witness["apery"]
    def subsets(items):
        return [B for count in range(1, len(items)+1) for B in combinations(items, count)]
    def tree_weight(vertices, weights):
        if len(vertices) <= 1:
            return 0
        parent = {v: v for v in vertices}
        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v
        answer = 0
        for (a, b), weight in sorted(weights.items(), key=lambda item: (-item[1], item[0])):
            left, right = find(a), find(b)
            if left != right:
                parent[left] = right
                answer += weight
        assert len({find(v) for v in vertices}) == 1
        return answer
    starts = {B: tuple(max(p+apery[(r-p) % m] for p in B) for r in range(m))
              for B in subsets(P)}
    lower, upper = {}, {}
    for x in reversed(gap):
        if perf_counter() >= deadline:
            raise TimeoutError("independent fixed-witness reconstruction deadline")
        children = tuple(p for p in P if x+p in gap_set)
        if not children:
            lower[x] = upper[x] = 1
            continue
        parts = subsets(children)
        common = {B: any(x+v in gap_set for v in starts[B]) for B in parts}
        capacity = {B: max(len(Q) for Q in subsets(B) if common[Q]) for B in parts}
        pair_lower, pair_upper = {}, {}
        for p, q in combinations(children, 2):
            Y = {x+v for v in starts[p, q] if x+v in gap_set}
            minimal = tuple(y for y in Y if not any(z != y and member(y-z) for z in Y))
            assert all(y > x+p and y > x+q for y in minimal)
            pair_lower[p, q] = max((lower[y] for y in minimal), default=0)
            pair_upper[p, q] = min(sum(upper[y] for y in minimal), upper[x+p], upper[x+q])
        values = [1]
        for B in parts:
            total = sum(lower[x+p] for p in B)
            values.append((total+capacity[B]-1)//capacity[B])
            values.append(total-sum(pair_upper[p, q] for p, q in combinations(B, 2)))
        lower[x] = max(values)
        upper[x] = min(sum(f >= x for f in pf),
                       sum(upper[x+p] for p in children)-tree_weight(children, pair_lower))
    assert sum(value-1 for value in lower.values()) == original["two_sided_overlap_lower_bound"]

    # Only after the recursion, independently audit true cover sizes and build
    # the pair-incidence sets used by both the given tree and tree exchanges.
    ideals = {f: sum(1 << x for x in gap if member(f-x)) for f in pf}
    actual_count = {x: sum(member(f-x) for f in pf) for x in gap}
    assert all(lower[x] <= actual_count[x] <= upper[x] for x in gap)
    edge_mask = {(f, h): ideals[f] & ideals[h] for f, h in combinations(pf, 2)}
    weights = {edge: mask.bit_count() for edge, mask in edge_mask.items()}
    current = {tuple(sorted(edge["pf_pair"])) for edge in original["terminal_tree"]}
    assert len(current) == len(pf)-1
    assert tree_weight(pf, {edge: 1 for edge in current}) == len(pf)-1
    assert sum(weights[edge] for edge in current) == tree_weight(pf, weights)
    left = tuple(x for x in range(c) if member(x))
    tail = sum(len(left)-ideals[f].bit_count() for f in pf)
    constant = (len(P)-1-len(pf))*len(left)+tail
    assert constant+sum(actual_count[x]-1 for x in gap) == original["wilf"]
    def counts_for(tree):
        result = [0] * c
        for edge in tree:
            mask = edge_mask[edge]
            while mask:
                bit = mask & -mask
                result[bit.bit_length()-1] += 1
                mask ^= bit
        return result
    def evaluate(tree, counts):
        return constant+sum(max(counts[x], lower[x]-1) for x in gap)
    k = counts_for(current)
    score = evaluate(current, k)
    assert score == original["tree_local_wilf_lower_bound"]
    reconstructed_topup = [
        {"gap": x, "local_lower_bound": lower[x], "induced_tree_edge_count": k[x],
         "topup": lower[x]-1-k[x]}
        for x in gap if lower[x]-1 > k[x]]
    assert reconstructed_topup == original["topup_witness"]
    exact_loss = sum(min(actual_count[x]-lower[x], actual_count[x]-k[x]-1) for x in gap)
    assert exact_loss == original["wilf"] - score
    starting_score = score
    steps = []
    evaluated = 0
    stop = "nonnegative_certificate_reached" if score >= 0 else "step_limit"
    for _ in range(48):
        if score >= 0:
            stop = "nonnegative_certificate_reached"
            break
        if perf_counter() >= deadline:
            stop = "postprocess_time_budget"
            break
        add_capacity = sum(1 << x for x in gap if k[x] >= lower[x]-1)
        remove_capacity = sum(1 << x for x in gap if k[x] > lower[x]-1)
        adjacent = {f: [] for f in pf}
        for f, h in current:
            adjacent[f].append(h)
            adjacent[h].append(f)
        best = None
        for new_edge, new_mask in edge_mask.items():
            if new_edge in current:
                continue
            start, target = new_edge
            parent = {start: None}
            queue = [start]
            for vertex in queue:
                if target in parent:
                    break
                for other in adjacent[vertex]:
                    if other not in parent:
                        parent[other] = vertex
                        queue.append(other)
            assert target in parent
            vertex = target
            while vertex != start:
                previous = parent[vertex]
                old_edge = tuple(sorted((vertex, previous)))
                old_mask = edge_mask[old_edge]
                gain = ((new_mask & ~old_mask) & add_capacity).bit_count()
                gain -= ((old_mask & ~new_mask) & remove_capacity).bit_count()
                choice = (gain, new_edge, old_edge)
                if best is None or choice > best:
                    best = choice
                evaluated += 1
                vertex = previous
        if best is None or best[0] <= 0:
            stop = "no_improving_single_edge_exchange"
            break
        gain, added, removed = best
        current.remove(removed)
        current.add(added)
        k = counts_for(current)
        next_score = evaluate(current, k)
        assert next_score == score+gain
        score = next_score
        steps.append({"added_pf_pair": added, "removed_pf_pair": removed,
                      "gain": gain, "new_wilf_bound": score,
                      "tree_weight": sum(weights[edge] for edge in current)})
    final_tree_weight = sum(weights[edge] for edge in current)
    final_topup = sum(max(0, lower[x]-1-k[x]) for x in gap)
    assert constant+final_tree_weight+final_topup == score
    assert score <= original["wilf"]
    return {"independent_member_closure_and_recursion": "passed",
            "initial_certificate": starting_score,
            "initial_exact_loss_identity": exact_loss,
            "starting_topup_witness_matches_exactly": True,
            "stop_reason": stop, "exchange_candidates_evaluated": evaluated,
            "exchange": steps, "final_wilf_bound": score,
            "final_tree_weight": final_tree_weight, "final_local_topup": final_topup,
            "final_terminal_tree": [
                {"pf_pair": edge, "intersection_count": weights[edge]} for edge in sorted(current)],
            "claim": "Only greedy single-edge exchanges on this stored witness; no global optimality claim"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=20)
    parser.add_argument("--seed", type=int, default=2026090610)
    parser.add_argument("--optimize-stored", action="store_true",
                        help="reconstruct the saved witness and try tree exchanges, without any search")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("local-cover-boundary.json"))
    args = parser.parse_args()
    if not __debug__:
        parser.error("Python -O disables assertions in the existing checker")
    if not 2 < args.seconds <= 20:
        parser.error("--seconds must lie in (2, 20]")
    if args.optimize_stored:
        result = json.loads(args.output.read_text())
        witness = result["counterexample_to_certificate"]
        if witness is None:
            parser.error("the saved output contains no default-tree failure")
        start = perf_counter()
        post_limit = min(12.0, 20.0-result["elapsed_seconds"]-0.5)
        if post_limit <= 0:
            parser.error("no original compute budget remains for postprocessing")
        result["fixed_witness_tree_exchange"] = reconstruct_and_exchange(witness, start+post_limit)
        result["postprocess_elapsed_seconds"] = round(perf_counter()-start, 6)
        result["combined_compute_seconds"] = round(result["elapsed_seconds"]
                                                   + result["postprocess_elapsed_seconds"], 6)
        result["certificate_definition"] = (
            "Existing checker maximizes old B_T with its fixed tie rule, then adds local topup; "
            "not optimization over the combined tree objective")
        result["source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
        args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        summary = result["fixed_witness_tree_exchange"]
        print(json.dumps({key: summary[key] for key in (
            "independent_member_closure_and_recursion", "initial_certificate", "stop_reason",
            "exchange_candidates_evaluated", "exchange", "final_wilf_bound",
            "final_tree_weight", "final_local_topup")}, indent=2))
        print("combined_compute_seconds", result["combined_compute_seconds"])
        return
    started = perf_counter()
    # Leave two seconds for a finishing certificate and serialization. The
    # existing checker tests this earlier deadline at every descending gap.
    deadline = started + args.seconds - 2
    directory = Path(__file__).resolve().parent
    check_path = directory / "local-cover-check.py"
    spec = importlib.util.spec_from_file_location("local_cover_existing_checker", check_path)
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    counts: Counter[str] = Counter()
    seen = {SEED}
    evaluated = []
    best = None
    witness = None
    unfinished = None
    stop_reason = "candidate_list_exhausted"
    seed_prefilter = old_tree_bound(Semigroup.from_generators(SEED))
    assert seed_prefilter["old_tree_wilf_bound"] == -17
    for family, raw in candidates(args.seed):
        if perf_counter() >= deadline:
            stop_reason = "time_budget"
            break
        counts["candidate_generated"] += 1
        generators = tuple(sorted(set(raw)))
        if generators in seen:
            counts["duplicate_or_known_seed"] += 1
            continue
        seen.add(generators)
        if len(generators) != 4 or gcd(*generators) != 1:
            counts["invalid_or_wrong_candidate_size"] += 1
            continue
        s = Semigroup.from_generators(generators)
        counts["semigroup_constructed"] += 1
        if s.e != 4:
            counts["embedding_dimension_not_four"] += 1
            continue
        if s.m > 320 or s.g > 5000:
            counts["resource_size_filter"] += 1
            continue
        pf = s.pseudofrobenius
        if len(pf) <= 3:
            counts["type_at_most_e_minus_one"] += 1
            continue
        if len(pf) > 48:
            counts["resource_type_filter"] += 1
            continue
        old = old_tree_bound(s)
        counts["old_tree_evaluated"] += 1
        if old["old_tree_wilf_bound"] >= 0:
            counts["nonnegative_old_tree_skipped"] += 1
            continue
        counts["negative_old_tree"] += 1
        try:
            full = checker.check_one(generators, deadline)
        except TimeoutError:
            unfinished = {"family": family, "generator": generators, "old_bound": old}
            stop_reason = "time_budget_during_local_recursion"
            break
        counts["full_local_recursion_completed"] += 1
        assert full["terminal_tree_wilf_lower_bound"] == old["old_tree_wilf_bound"]
        assert full["tree_local_wilf_lower_bound"] >= old["old_tree_wilf_bound"]
        concise = {"family": family, "generator": list(generators), **old,
                   "local_topup": full["tree_local_topup"],
                   "new_wilf_bound": full["tree_local_wilf_lower_bound"],
                   "actual_W": full["wilf"]}
        evaluated.append(concise)
        if best is None or concise["new_wilf_bound"] < best["new_wilf_bound"]:
            best = concise
        if full["tree_local_wilf_lower_bound"] < 0:
            witness = {"family": family, "prefilter": old, "full_local_certificate": full,
                       "apery": list(s.apery), "gap": list(s.gap_list)}
            stop_reason = "negative_certificate_found"
            break
    result = {
        "status": "negative_sufficient_certificate_found" if witness else "bounded_search_stopped",
        "stop_reason": stop_reason, "seconds_limit": args.seconds,
        "active_deadline_seconds": args.seconds - 2, "seed": args.seed,
        "scope": "Targeted e=4, type>3 mutations; not an exhaustive range or a Wilf counterexample search",
        "certificate_definition": "Existing checker maximizes old B_T with its fixed tie rule, then adds local topup; not optimization over the combined tree objective",
        "resource_filter": {"max_m": 320, "max_g": 5000, "max_type": 48},
        "known_seed_prefilter_check": seed_prefilter,
        "count": dict(counts), "full_local_evaluation": evaluated,
        "minimum_observed_new_bound": best, "unfinished_candidate": unfinished,
        "counterexample_to_certificate": witness,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "dependency_sha256": {name: sha256((directory / name).read_bytes()).hexdigest()
                               for name in ("local-cover-check.py", "verify_semigroup.py")},
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "elapsed_seconds": round(perf_counter() - started, 6),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("status", "stop_reason", "count",
                                                  "minimum_observed_new_bound", "elapsed_seconds")}, indent=2))


if __name__ == "__main__":
    main()
