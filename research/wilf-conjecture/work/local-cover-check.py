#!/usr/bin/env python3
"""Check local generator-cover budgets on four fixed, previously stored examples."""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from verify_semigroup import Semigroup


EXAMPLE = (
    (14, 22, 23, 57, 61, 62, 63),
    (73, 74, 177, 322, 948),
    (83, 161, 558, 559, 580, 817, 823),
    (89, 169, 170, 179),
)


def submask(mask: int):
    result = mask
    while result:
        yield result
        result = (result - 1) & mask


def check_one(generators: tuple[int, ...], deadline: float) -> dict:
    s = Semigroup.from_generators(generators)
    assert s.generators == generators
    gap = s.gap_list
    pf = s.pseudofrobenius
    support = {
        x: sum(1 << i for i, f in enumerate(pf) if f - x in s)
        for x in gap
    }
    assert all(support.values())
    size = 1 << s.e
    residue_start: list[list[int] | None] = [None] * size
    common_gap_mask = [0] * size
    first_common = [0] * size
    for mask in range(1, size):
        bit = mask & -mask
        p = generators[bit.bit_length() - 1]
        previous = mask ^ bit
        own = [p + s.apery[(r - p) % s.m] for r in range(s.m)]
        if previous:
            old = residue_start[previous]
            assert old is not None
            own = [max(x, y) for x, y in zip(own, old)]
        residue_start[mask] = own
        first_common[mask] = min(own)
        for value in own:
            common_gap_mask[mask] |= s.gaps >> value
        common_gap_mask[mask] &= s.gaps
        if mask.bit_count() == 2:
            selected = [p for i, p in enumerate(generators) if mask >> i & 1]
            assert max(selected) + s.m <= first_common[mask] <= sum(selected)

    lower = {}
    lambda_lower = {}
    two_sided_lower = {}
    two_sided_upper = {}
    intersection_check_count = 0
    one_vertex_failure = None
    for x in reversed(gap):
        if perf_counter() > deadline:
            raise TimeoutError("The fixed verification exceeded its declared time budget")
        children = {
            i: x + p for i, p in enumerate(generators) if x + p not in s
        }
        eligible = sum(1 << i for i in children)
        if not children:
            assert x in pf and support[x].bit_count() == 1
            lower[x] = lambda_lower[x] = 1
            two_sided_lower[x] = two_sided_upper[x] = 1
            continue
        union = 0
        for y in children.values():
            union |= support[y]
            assert support[y] & ~support[x] == 0
        assert union == support[x]

        cardinality = [0] * size
        child_sum = [0] * size
        lambda_sum = [0] * size
        common_support = [0] * size
        best = 1
        lambda_best = 1
        masks = sorted(submask(eligible))
        for mask in masks:
            bit = mask & -mask
            index = bit.bit_length() - 1
            previous = mask ^ bit
            y = children[index]
            child_sum[mask] = child_sum[previous] + lower[y]
            lambda_sum[mask] = lambda_sum[previous] + lambda_lower[y]
            common_support[mask] = (
                support[y] if not previous else common_support[previous] & support[y]
            )
            common = bool(common_gap_mask[mask] >> x & 1)
            assert common == bool(common_support[mask])
            intersection_check_count += 1
            if common:
                cardinality[mask] = mask.bit_count()
            else:
                cardinality[mask] = max(cardinality[mask ^ b] for b in (
                    1 << j for j in children if mask >> j & 1
                ))
            cap = cardinality[mask]
            assert cap >= 1
            best = max(best, (child_sum[mask] + cap - 1) // cap)

            selected = [j for j in children if mask >> j & 1]
            if all(
                first_common[(1 << i) | (1 << j)] > s.c - 1 - x
                for i in selected for j in selected if i < j
            ):
                lambda_best = max(lambda_best, lambda_sum[mask])
        lower[x] = best
        lambda_lower[x] = lambda_best
        assert 1 <= lambda_best <= best <= support[x].bit_count()

        # Intersections are unions of future gap supports at the minimal
        # residue representatives of the common generator ideal.
        pair_lower = {}
        pair_upper = {}
        child_index = list(children)
        for i in child_index:
            for j in child_index:
                if i >= j:
                    continue
                mask = (1 << i) | (1 << j)
                starts = residue_start[mask]
                assert starts is not None
                minimal = []
                for y in sorted({x + value for value in starts if x + value not in s}):
                    if not any(y - z in s for z in minimal):
                        minimal.append(y)
                represented = 0
                for y in minimal:
                    represented |= support[y]
                assert represented == support[children[i]] & support[children[j]]
                pair_lower[i, j] = max((two_sided_lower[y] for y in minimal), default=0)
                pair_upper[i, j] = min(
                    sum(two_sided_upper[y] for y in minimal),
                    two_sided_upper[children[i]], two_sided_upper[children[j]],
                )
                actual = represented.bit_count()
                assert pair_lower[i, j] <= actual <= pair_upper[i, j]
        enhanced = best
        for mask in masks:
            selected = [i for i in children if mask >> i & 1]
            total = sum(two_sided_lower[children[i]] for i in selected)
            cap = cardinality[mask]
            enhanced = max(enhanced, (total + cap - 1) // cap)
            enhanced = max(enhanced, total - sum(
                pair_upper[i, j] for i in selected for j in selected if i < j
            ))
        reached = {child_index[0]}
        remaining = set(child_index[1:])
        tree = 0
        while remaining:
            weight, target = max(
                (pair_lower[min(i, j), max(i, j)], j)
                for i in reached for j in remaining
            )
            tree += weight
            reached.add(target)
            remaining.remove(target)
        upper = min(
            sum(f >= x for f in pf),
            sum(two_sided_upper[y] for y in children.values()) - tree,
        )
        two_sided_lower[x] = enhanced
        two_sided_upper[x] = upper
        assert enhanced <= support[x].bit_count() <= upper
        if best < support[x].bit_count() and one_vertex_failure is None:
            one_vertex_failure = {
                "gap": x,
                "actual_cover_count": support[x].bit_count(),
                "subset_uniform_lower_bound": best,
                "support": [f for i, f in enumerate(pf) if support[x] >> i & 1],
                "child": [
                    {"generator": generators[i], "gap": y, "lower_bound": lower[y],
                     "support": [f for j, f in enumerate(pf) if support[y] >> j & 1]}
                    for i, y in children.items()
                ],
            }
    overlap = sum(mask.bit_count() - 1 for mask in support.values())
    lower_overlap = sum(value - 1 for value in lower.values())
    lambda_overlap = sum(value - 1 for value in lambda_lower.values())
    two_sided_overlap = sum(value - 1 for value in two_sided_lower.values())
    tail = sum(s.L - sum(a <= f for a in s.left) for f in pf)
    common_term = (s.e - 1 - len(pf)) * s.L + tail
    assert common_term + overlap == s.wilf
    edge_weight = {
        (i, j): sum((mask >> i & 1) and (mask >> j & 1) for mask in support.values())
        for i in range(len(pf)) for j in range(i + 1, len(pf))
    }
    reached = {0}
    remaining = set(range(1, len(pf)))
    terminal_tree = []
    while remaining:
        weight, i, j = max(
            (edge_weight[min(i, j), max(i, j)], i, j)
            for i in reached for j in remaining
        )
        terminal_tree.append((i, j, weight))
        reached.add(j)
        remaining.remove(j)
    tree_weight = sum(weight for _, _, weight in terminal_tree)
    tree_topup = 0
    topup_witness = []
    for x, mask in support.items():
        counted_edge = sum((mask >> i & 1) and (mask >> j & 1) for i, j, _ in terminal_tree)
        assert counted_edge <= mask.bit_count() - 1
        extra = max(0, two_sided_lower[x] - 1 - counted_edge)
        tree_topup += extra
        if extra:
            topup_witness.append({
                "gap": x, "local_lower_bound": two_sided_lower[x],
                "induced_tree_edge_count": counted_edge, "topup": extra,
            })
    assert tree_weight + tree_topup <= overlap
    return {
        "generator": list(generators), "m": s.m, "e": s.e, "c": s.c,
        "g": s.g, "left_count": s.L, "type": len(pf), "pf": list(pf),
        "tail": tail, "overlap": overlap, "wilf": s.wilf,
        "lambda_overlap_lower_bound": lambda_overlap,
        "lambda_wilf_lower_bound": common_term + lambda_overlap,
        "subset_uniform_overlap_lower_bound": lower_overlap,
        "subset_uniform_wilf_lower_bound": common_term + lower_overlap,
        "two_sided_overlap_lower_bound": two_sided_overlap,
        "two_sided_wilf_lower_bound": common_term + two_sided_overlap,
        "terminal_tree_weight": tree_weight,
        "terminal_tree_wilf_lower_bound": common_term + tree_weight,
        "tree_local_topup": tree_topup,
        "tree_local_wilf_lower_bound": common_term + tree_weight + tree_topup,
        "terminal_tree": [
            {"pf_pair": [pf[i], pf[j]], "intersection_count": weight}
            for i, j, weight in terminal_tree
        ],
        "topup_witness": topup_witness,
        "two_sided_exact_gap_count": sum(
            two_sided_lower[x] == two_sided_upper[x] for x in gap
        ),
        "intersection_check_count": intersection_check_count,
        "local_loss_histogram": dict(sorted(Counter(
            support[x].bit_count() - lower[x] for x in gap
        ).items())),
        "largest_gap_with_local_loss": one_vertex_failure,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("local-cover-verification.json"))
    args = parser.parse_args()
    if not 0 < args.seconds <= 15:
        parser.error("--seconds must lie in (0, 15]")
    start = perf_counter()
    result = {
        "status": "passed", "seconds_limit": args.seconds,
        "scope": "Exactly four fixed examples; no random or unbounded search",
        "example": [check_one(generators, start + args.seconds) for generators in EXAMPLE],
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "semigroup_helper_sha256": sha256(Path(__file__).with_name("verify_semigroup.py").read_bytes()).hexdigest(),
    }
    result["elapsed_seconds"] = perf_counter() - start
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"], "elapsed_seconds": result["elapsed_seconds"],
        "example": [{key: row[key] for key in (
            "m", "wilf", "lambda_wilf_lower_bound", "subset_uniform_wilf_lower_bound",
            "two_sided_wilf_lower_bound", "tree_local_wilf_lower_bound"
        )} for row in result["example"]],
    }, indent=2))


if __name__ == "__main__":
    main()
