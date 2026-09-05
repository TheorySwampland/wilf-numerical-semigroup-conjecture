"""Scan cyclic two-sum bases using one explicit canonical positive-cost lift.

This is a finite search, not a proof for all quadratic Apery shapes or weights.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from math import comb
from pathlib import Path
from time import monotonic


def quadratic_case(m: int, residues: tuple[int, ...]) -> dict | None:
    d = len(residues)
    zero = (0,) * d
    representatives = {0: (0, zero)}
    for i, residue in enumerate(residues):
        x = list(zero)
        x[i] = 1
        representatives[residue] = (2 * m + residue, tuple(x))
    for i in range(d):
        for j in range(i, d):
            residue = (residues[i] + residues[j]) % m
            x = list(zero)
            x[i] += 1
            x[j] += 1
            candidate = (4 * m + residues[i] + residues[j], tuple(x))
            if residue not in representatives or candidate < representatives[residue]:
                representatives[residue] = candidate
    if len(representatives) != m:
        return None
    # All selected costs have degree <=2. Any degree >=3 costs more than every
    # selected pair, since each generator is in [2m+1,3m-1].
    degree = [0] * d
    pairs = []
    for value, point in representatives.values():
        if sum(point) == 2:
            pairs.append(point)
            for i in range(d):
                degree[i] += point[i]
    q = len(pairs)
    assert q == m - d - 1
    C = sum(d + 1 - r for r in degree if r)
    masses = [0] + [d + 1 - r for r in degree] + [d + 2] * q
    assert sum(masses) == d * m
    R_sort = sum(i * b for i, b in enumerate(sorted(masses, reverse=True)))
    Q = (d - 1) * m * (m - 1) // 2
    raw_margin = R_sort + m * C - Q
    rounded_margin = C - (Q - R_sort) // m
    maximum = max(value for value, _ in representatives.values())
    histogram = [0] * m
    K = 0
    for residue, (value, point) in representatives.items():
        size = sum(point)
        mass = 0 if size == 0 else d + 2 if size == 2 else d + 1 - degree[point.index(1)]
        histogram[residue] = mass
        K += mass * ((maximum - value) // m)
    R_values = [sum(b * (-r % m) for r, b in enumerate(histogram))]
    for r in range(1, m):
        R_values.append(R_values[-1] + d * m - m * histogram[r])
    assert all((Q - R) % m == 0 for R in R_values)
    actual_R = R_values[maximum % m]
    actual_H = (Q - actual_R) // m
    max_H = (Q - min(R_values)) // m
    assert K >= C
    return {
        "m": m, "dimension": d, "residues": list(residues),
        "weights": [2 * m + u for u in residues], "quadratic_count": q,
        "quadratic_degree": degree, "C": C, "Q": Q, "R_sort": R_sort,
        "raw_sorting_margin": raw_margin, "rounded_sorting_margin": rounded_margin,
        "M": maximum, "R_actual": actual_R, "H_actual": actual_H,
        "H_max": max_H, "K": K, "W": K - actual_H,
        "actual_carry_margin": C - actual_H, "all_target_carry_margin": C - max_H,
        "B": sorted(point for _, point in representatives.values()),
    }


def run(max_dimension: int, seconds: float) -> dict:
    start = monotonic()
    levels = []
    best_raw = None
    best_rounded = None
    first_raw_failure = None
    first_rounded_failure = None
    total_inputs = total_bases = 0
    stop_reason = "completed_requested_range"
    stop = False
    for d in range(2, max_dimension + 1):
        for m in range(comb(d + 2, 2), d + 1, -1):
            if stop:
                break
            level = {"dimension": d, "m": m, "tested_sets": 0, "two_sum_bases": 0,
                     "raw_failure_count": 0, "rounded_failure_count": 0,
                     "actual_C_failure_count": 0, "all_target_C_failure_count": 0,
                     "complete": True}
            levels.append(level)
            for residues in itertools.combinations(range(1, m), d):
                if total_inputs % 256 == 0 and monotonic() - start >= seconds:
                    level["complete"] = False
                    stop_reason = "time_limit"
                    stop = True
                    break
                total_inputs += 1
                level["tested_sets"] += 1
                case = quadratic_case(m, residues)
                if case is None:
                    continue
                total_bases += 1
                level["two_sum_bases"] += 1
                if best_raw is None or case["raw_sorting_margin"] < best_raw["raw_sorting_margin"]:
                    best_raw = case
                if best_rounded is None or case["rounded_sorting_margin"] < best_rounded["rounded_sorting_margin"]:
                    best_rounded = case
                if case["raw_sorting_margin"] < 0:
                    level["raw_failure_count"] += 1
                    if first_raw_failure is None:
                        first_raw_failure = case
                if case["rounded_sorting_margin"] < 0:
                    level["rounded_failure_count"] += 1
                    first_rounded_failure = case
                    level["complete"] = False
                    stop_reason = "first_rounded_sorting_failure"
                    stop = True
                level["actual_C_failure_count"] += int(case["actual_carry_margin"] < 0)
                level["all_target_C_failure_count"] += int(case["all_target_carry_margin"] < 0)
                if stop:
                    break
            print(json.dumps(level), flush=True)
        if stop:
            break
    return {
        "scope": "All unordered d-subsets of nonzero cyclic residues within completed levels, with costs 2m+u and ascending-residue lexicographic order",
        "limitation": "This chooses one cost lift and one canonical factorization order per two-sum basis; it does not exhaust all quadratic Apery weight chambers.",
        "max_dimension_requested": max_dimension, "seconds_limit": seconds,
        "elapsed_seconds": monotonic() - start, "stop_reason": stop_reason,
        "tested_residue_sets": total_inputs, "two_sum_bases": total_bases,
        "level": levels, "best_raw": best_raw, "best_rounded": best_rounded,
        "first_raw_failure": first_raw_failure,
        "first_rounded_failure": first_rounded_failure,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-dimension", type=int, default=6)
    parser.add_argument("--seconds", type=float, default=45)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.max_dimension < 2 or args.seconds <= 0:
        parser.error("positive time and dimension >=2 required")
    result = run(args.max_dimension, args.seconds)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {
        "level", "best_raw", "best_rounded", "first_raw_failure", "first_rounded_failure"}}))
