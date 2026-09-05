#!/usr/bin/env python3
"""Exact random-tree budgets for three fixed semigroups; no semigroup search."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import combinations
from math import comb
from pathlib import Path
from time import process_time
import json

from verify_semigroup import Semigroup


HERE = Path(__file__).resolve().parent
FIXED = ((72, 136, 137, 145), (89, 169, 170, 179), (181, 349, 350, 363))


def load_optimized():
    spec = importlib.util.spec_from_file_location("optimized_cover_boundary", HERE / "optimized-cover-boundary.py")
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def rational(value):
    value = Fraction(value)
    return {"numerator": value.numerator, "denominator": value.denominator,
            "decimal": float(value)}


def cayley_loss(t, d, delta):
    assert 1 <= d <= t and 0 <= delta <= d - 1
    return Fraction(sum(min(delta, j) * comb(d - 1, j) * (t - d) ** j
                        * d ** (d - 1 - j) for j in range(d)), t ** (d - 1))


def abstract_distribution_check(optimized):
    t = 5
    trees = optimized.all_trees(t)
    assert len(trees) == t ** (t - 2)
    checks = 0
    for d in range(1, t + 1):
        induced = Counter(sum(i < d and j < d for i, j in tree) for _, tree in trees)
        for k in range(d):
            observed = Fraction(induced[k], len(trees))
            predicted = Fraction(comb(d - 1, k) * d ** k * (t - d) ** (d - 1 - k),
                                 t ** (d - 1))
            assert observed == predicted
        for delta in range(d):
            observed = sum(Fraction(count * min(delta, d - 1 - k), len(trees))
                           for k, count in induced.items())
            assert observed == cayley_loss(t, d, delta)
            assert Fraction(delta * (t - d), t) <= observed
            checks += 1
    return {"fixed_vertex_count": t, "labeled_tree_count": len(trees),
            "support_size_delta_pairs": checks,
            "status": "exact binomial distribution, capped loss, and star comparison passed"}


def fixed_record(P, optimized, deadline):
    s = Semigroup.from_generators(P)
    lower, upper = optimized.local_bounds(s, deadline)
    pf, t = s.pseudofrobenius, len(s.pseudofrobenius)
    support = {x: sum(1 << i for i, f in enumerate(pf) if f - x in s)
               for x in s.gap_list}
    assert all(1 <= lower[x] <= mask.bit_count() <= upper[x] for x, mask in support.items())
    assert all(lower[x] == mask.bit_count() for x, mask in support.items()
               if mask.bit_count() <= 2)
    histogram = Counter((mask.bit_count(), lower[x]) for x, mask in support.items())
    overlap = sum(mask.bit_count() - 1 for mask in support.values())
    local = sum(ell - 1 for ell in lower.values())
    delta_total = overlap - local
    H_count = sum(lower[x] < mask.bit_count() for x, mask in support.items())
    delta_squared = sum((mask.bit_count() - lower[x]) ** 2 for x, mask in support.items())
    weighted_size = sum(mask.bit_count() * (mask.bit_count() - lower[x])
                        for x, mask in support.items())
    tail = t * s.L - sum(mask.bit_count() for mask in support.values())
    constant = (s.e - 1 - t) * s.L + tail
    assert constant + overlap == s.wilf == (s.e - 1) * s.L - s.g
    uniform_star_loss = Fraction(t * delta_total - weighted_size, t)
    uniform_cayley_loss = sum(count * cayley_loss(t, d, d - ell)
                             for (d, ell), count in histogram.items())
    assert uniform_star_loss <= uniform_cayley_loss
    root_loss = [sum(mask.bit_count() - lower[x] for x, mask in support.items()
                     if not mask >> i & 1) for i in range(t)]
    assert uniform_star_loss == Fraction(sum(root_loss), t)
    best_star_loss = min(root_loss)
    assert best_star_loss <= uniform_star_loss
    # Check the actual tree/local objective for every star, without the loss formula.
    for i, loss in enumerate(root_loss):
        phi = sum(max(lower[x] - 1, mask.bit_count() - 1 if mask >> i & 1 else 0)
                  for x, mask in support.items())
        assert overlap - phi == loss
    coarse_loss = Fraction((t - 2) * delta_total - delta_squared, t)
    assert uniform_star_loss <= coarse_loss
    cauchy_loss = (Fraction((t - 2) * delta_total, t)
                   - Fraction(delta_total ** 2, t * H_count)) if H_count else Fraction(0)
    assert coarse_loss <= cauchy_loss
    frobenius = s.c - 1
    assert pf[-1] == frobenius
    paired = {x for x in s.gap_list if frobenius - x not in s}
    assert len(paired) == s.g - s.L
    assert {frobenius - x for x in paired} == paired
    assert all(x + p not in s and x + p in paired or x + p in s
               for x in paired for p in s.generators)
    reflection_fixed_point = frobenius // 2 if frobenius % 2 == 0 else None
    if reflection_fixed_point is not None:
        assert reflection_fixed_point in paired
    paired_demand = sum(1 + support[x].bit_count() - lower[x] for x in paired)
    frobenius_star_bound = (s.e - 2) * s.L - paired_demand
    assert frobenius_star_bound == s.wilf - root_loss[-1]
    inexact = [mask for x, mask in support.items() if lower[x] < mask.bit_count()]
    connectivity_weights = {(i, j): sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                                       for mask in inexact)
                            for i, j in combinations(range(t), 2)}
    demand = sum(mask.bit_count() - 1 for mask in inexact)
    defect = demand - optimized.mst(range(t), connectivity_weights)[0]
    minimum_tree_loss_lower_bound = (defect + t - 3) // (t - 2)
    assert minimum_tree_loss_lower_bound <= best_star_loss
    return {"generator": list(s.generators), "m": s.m, "e": s.e, "g": s.g,
            "n": s.L, "c": s.c, "type": t, "pf": list(pf), "wilf": s.wilf,
            "tail_R": tail, "cover_constant": constant, "actual_overlap": overlap,
            "local_overlap_lower_bound": local, "local_wilf_bound": constant + local,
            "inexact_gap_count": H_count, "total_local_error": delta_total,
            "sum_error_squared": delta_squared, "sum_size_times_error": weighted_size,
            "error_weighted_mean_support_size": rational(Fraction(weighted_size, delta_total)),
            "uniform_star_loss": rational(uniform_star_loss),
            "uniform_star_wilf_bound": rational(s.wilf - uniform_star_loss),
            "uniform_cayley_loss": rational(uniform_cayley_loss),
            "uniform_cayley_wilf_bound": rational(s.wilf - uniform_cayley_loss),
            "best_star_loss": best_star_loss, "best_star_wilf_bound": s.wilf - best_star_loss,
            "best_star_center": [pf[i] for i, value in enumerate(root_loss) if value == best_star_loss],
            "connectivity_defect": defect,
            "full_tree_optimum_interval": [s.wilf - best_star_loss,
                                           s.wilf - minimum_tree_loss_lower_bound],
            "reflection": {"frobenius": frobenius, "residual_gap_count": len(paired),
                           "fixed_point": reflection_fixed_point,
                           "weighted_residual_demand": paired_demand,
                           "primitive_channel_budget": (s.e - 2) * s.L,
                           "frobenius_star_wilf_bound": frobenius_star_bound},
            "star": [{"center": f, "loss": loss, "wilf_bound": s.wilf - loss}
                     for f, loss in zip(pf, root_loss)],
            "second_moment_star_loss_upper_bound": rational(coarse_loss),
            "cauchy_star_loss_upper_bound": rational(cauchy_loss),
            "size_lower_histogram": [{"support_size": d, "local_lower": ell, "gap_count": count}
                                     for (d, ell), count in sorted(histogram.items())]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=10)
    parser.add_argument("--output", type=Path, default=HERE / "cover-average-verification.json")
    args = parser.parse_args()
    if not __debug__:
        parser.error("this verification requires enabled assertions")
    if not 0 < args.seconds <= 10:
        parser.error("CPU budget must lie in (0, 10]")
    started = process_time()
    deadline = started + args.seconds
    optimized = load_optimized()
    result = {"scope": "three declared fixed semigroups and one abstract five-vertex check; no search",
              "cpu_limit_seconds": args.seconds,
              "abstract_distribution": abstract_distribution_check(optimized),
              "fixed": [fixed_record(P, optimized, deadline) for P in FIXED],
              "source_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                                for name in (Path(__file__).name, "optimized-cover-boundary.py",
                                             "verify_semigroup.py")}}
    result["cpu_seconds"] = process_time() - started
    assert result["cpu_seconds"] <= args.seconds
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": result["cpu_seconds"],
                      "fixed": [{key: row[key] for key in (
                          "generator", "wilf", "cover_constant", "total_local_error",
                          "uniform_star_wilf_bound", "uniform_cayley_wilf_bound",
                          "best_star_wilf_bound", "best_star_center")}
                                for row in result["fixed"]]}, indent=2))


if __name__ == "__main__":
    main()
