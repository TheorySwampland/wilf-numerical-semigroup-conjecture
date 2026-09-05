"""Reproduce the bounded checks in counting-route.md using the standard library."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations_with_replacement
import json
from pathlib import Path


def require(condition: bool, claim: str, example: dict) -> None:
    """Keep mathematical checks enabled even when Python uses optimization."""
    if not condition:
        raise AssertionError(f"{claim}: {example}")


def subsets(values: list[int]):
    for mask in range(1 << len(values)):
        yield {value for index, value in enumerate(values) if mask >> index & 1}


def check_semigroup(m: int, c: int, left: set[int]) -> set[int]:
    """Check the full-tail semigroup and compute primitives independently."""
    example = {"m": m, "c": c, "left": sorted(left)}
    require(0 in left and all(0 <= s < c for s in left), "left interval", example)
    require(c - 1 not in left, "exact conductor", example)
    window = left | set(range(c, c + m))
    require(min(window - {0}) == m, "exact multiplicity", example)
    require(
        all(x + y >= c or x + y in left for x in left for y in left),
        "addition closure below conductor",
        example,
    )
    # Every element >= c + m splits as m + (s - m), so this is the full
    # primitive set. Both terms of a decomposition below c + m lie here.
    primitive = {
        s
        for s in window - {0}
        if not any(s - t in window for t in window if 0 < t < s)
    }
    positive_left = sorted(left - {0})
    pair_count = Counter(x + y for x, y in combinations_with_replacement(positive_left, 2))
    sum_set = {total for total in pair_count if total < c + m}
    overflow = sum(count for total, count in pair_count.items() if total >= c + m)
    collision = sum(count - 1 for total, count in pair_count.items() if total < c + m)
    a = len(positive_left)
    e = len(primitive)
    require(e == m + a - len(sum_set), "pair identity (1)", example)
    require(e == m - a * (a - 1) // 2 + overflow + collision, "pair identity (2)", example)
    require(e * len(left) >= c, "Wilf inequality", example)
    return primitive


def check_two_layer() -> dict:
    count_by_m = Counter()
    equality_case = []
    for m in range(2, 13):
        for c in range(m, 2 * m + 1):
            if c == m + 1:
                # m belongs to S, whereas an exact conductor c needs c - 1 absent.
                continue
            free = list(range(m + 1, c - 1))
            for chosen in subsets(free):
                left = {0} if c == m else {0, m} | chosen
                primitive = check_semigroup(m, c, left)
                e = len(primitive)
                actual_equality = e * len(left) == c
                predicted_equality = c == m or (
                    c == 2 * m and (len(left) == 2 or (m == 3 and left == {0, 3, 4}))
                )
                example = {"m": m, "c": c, "left": sorted(left), "e": e}
                require(actual_equality == predicted_equality, "complete equality classification", example)
                require(c == m or e * len(left) >= 2 * m, "two-layer stronger bound", example)
                count_by_m[m] += 1
                if actual_equality:
                    equality_case.append(example)
        require(count_by_m[m] == 2 ** (m - 1), "two-layer enumeration count", {"m": m})
    count = sum(count_by_m.values())
    require(count == 4094 and len(equality_case) == 23, "two-layer expected total", {"count": count})
    return {
        "multiplicity_min": 2,
        "multiplicity_max": 12,
        "conductor_range": "m <= c <= 2*m",
        "semigroup_count": count,
        "count_by_multiplicity": dict(count_by_m),
        "equality_count": len(equality_case),
        "equality_case": equality_case,
        "check": [
            "exact multiplicity and conductor",
            "addition closure",
            "pair identity (1)",
            "pair identity (2)",
            "Wilf inequality",
            "e*|L| >= 2*m when c > m",
            "complete two-layer equality classification",
            "exhaustive enumeration count 2**(m-1) for each m",
        ],
    }


def check_sparse_three_layer() -> dict:
    count_by_m = Counter()
    below_three_m = []
    for m in range(2, 11):
        for h in range(2, m + 1):
            c = 2 * m + h
            for x in [None, *range(1, m)]:
                first_layer = {m} if x is None else {m, m + x}
                needed = {
                    u + v - 2 * m
                    for u in first_layer
                    for v in first_layer
                    if u + v < c
                }
                if h - 1 in needed:
                    continue
                free = [j for j in range(h - 1) if j not in needed]
                for chosen in subsets(free):
                    offset = needed | chosen
                    second_layer = {2 * m + j for j in offset}
                    left = {0} | first_layer | second_layer
                    primitive = check_semigroup(m, c, left)
                    b = len(second_layer)
                    e = len(primitive)
                    example = {"m": m, "c": c, "left": sorted(left), "e": e}
                    if x is None:
                        require(e == m, "singleton first layer has e=m", example)
                    else:
                        t = len({0, x, 2 * x} & set(range(h)))
                        lower_bound = m - 1 if t == 1 else max(b + 2 - t, m - b + t - 2)
                        require(e >= lower_bound, "sparse three-layer branch bound (4)", example)
                        require(len(primitive & left) == b + 2 - t, "left primitive count", example)
                    count_by_m[m] += 1
                    if e * len(left) < 3 * m:
                        below_three_m.append(example)
    count = sum(count_by_m.values())
    require(count == 4126, "sparse three-layer expected total", {"count": count})
    require(
        below_three_m == [{"m": 3, "c": 8, "left": [0, 3, 5, 6], "e": 2}],
        "unique exception to stronger three-layer bound",
        {"example": below_three_m},
    )
    return {
        "multiplicity_min": 2,
        "multiplicity_max": 10,
        "conductor_range": "2*m < c <= 3*m",
        "first_layer_cardinality_max": 2,
        "semigroup_count": count,
        "count_by_multiplicity": dict(count_by_m),
        "e_times_left_below_three_m": below_three_m,
        "check": [
            "exact multiplicity and conductor",
            "addition closure",
            "pair identity (1)",
            "pair identity (2)",
            "Wilf inequality",
            "singleton first layer has e=m",
            "two-point first layer branch bound (4)",
            "two-point first layer left primitive count",
            "unique exception to e*|L| >= 3*m is <3,5>",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("layer-count-verification.json"))
    args = parser.parse_args()
    result = {
        "schema_version": 1,
        "status": "passed",
        "script": "check_layer_count.py",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "two_layer": check_two_layer(),
        "sparse_three_layer": check_sparse_three_layer(),
        "scope_note": "Finite checks only; S=N is excluded and satisfies Wilf trivially.",
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Passed: 4094 two-layer and 4126 sparse-three-layer semigroups. Wrote {args.output}")


if __name__ == "__main__":
    main()
