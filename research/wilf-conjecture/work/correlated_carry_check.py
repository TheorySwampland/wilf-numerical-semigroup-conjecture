#!/usr/bin/env python3
"""Independently check correlated carries on seven stored exact Apéry cases.

Uses only the Python standard library, exact integers, and existing local data.
It performs no random search and imports no earlier verification implementation.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from heapq import heappop, heappush
import json
from math import gcd
from pathlib import Path
import platform
from time import perf_counter


Point = tuple[int, ...]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def quotient(numerator: int, denominator: int, message: str) -> int:
    value, remainder = divmod(numerator, denominator)
    require(remainder == 0, message)
    return value


@dataclass(frozen=True)
class Case:
    name: str
    m: int
    weights: tuple[int, ...]
    points: tuple[Point, ...]
    source: dict


def read_cases(directory: Path) -> tuple[list[Case], dict[str, str]]:
    filenames = ("cubic-bound-verification.json", "higher-degree-bound-verification.json",
                 "modular-adversary.json", "shifted-boundary-verification.json")
    contents = {name: (directory / name).read_bytes() for name in filenames}
    data = {name: json.loads(content) for name, content in contents.items()}
    hashes = {name: sha256(content).hexdigest() for name, content in contents.items()}
    result = []
    cubic = data[filenames[0]]
    for index in (0, 1):
        weights = tuple(cubic["realizer"][index]["weights_in_coordinate_order"])
        result.append(Case(
            "m13_" + "_".join(map(str, weights)), 13, weights,
            tuple(map(tuple, cubic["counterexample"]["B"])),
            {"file": filenames[0], "point_key": "counterexample.B",
             "weight_key": f"realizer[{index}].weights_in_coordinate_order"}))
    higher = data[filenames[1]]
    for name, record, key in (
            ("m14", higher["known_shape"][0], "known_shape[0]"),
            ("m20", higher["compressed_counterexample"], "compressed_counterexample")):
        result.append(Case(name, record["m"], tuple(record["weights"]),
                           tuple(map(tuple, record["point"])),
                           {"file": filenames[1], "point_key": key + ".point",
                            "weight_key": key + ".weights"}))
    shifted = data[filenames[3]]["case"][1]
    n = shifted["parameter"]
    require(n == 9 and shifted["m"] == 42, "unexpected shifted-family stored case")
    points = {(x, y) for y in range(3) for x in range(n + 1)}
    points.update((x, y) for y in range(3, n) for x in range(2))
    result.append(Case(
        "m42_simple", 42, tuple(shifted["weights_in_coordinate_order"]),
        tuple(sorted(points)),
        {"file": filenames[3], "weight_key": "case[1].weights_in_coordinate_order",
         "point_definition": "0<=y<=2,0<=x<=n; or 3<=y<=n-1,0<=x<=1",
         "parameter_key": "case[1].parameter", "parameter": n}))
    large = higher["known_shape"][2]
    result.append(Case("m73", large["m"], tuple(large["weights"]),
                       tuple(map(tuple, large["point"])),
                       {"file": filenames[1], "point_key": "known_shape[2].point",
                        "weight_key": "known_shape[2].weights"}))
    modular = data[filenames[2]]["batches"][1]["counterexample"]
    result.append(Case("m83", len(modular["B"]), tuple(modular["cost"]),
                       tuple(map(tuple, modular["B"])),
                       {"file": filenames[2], "point_key": "batches[1].counterexample.B",
                        "weight_key": "batches[1].counterexample.cost"}))
    return result, hashes


def canonical_apery(m: int, weights: tuple[int, ...]) -> tuple[list[int], set[Point]]:
    """Independent residue Dijkstra, breaking equal weights lexicographically."""
    require(all(weight > m for weight in weights), "multiplicity is not least generator")
    require(gcd(m, *weights) == 1, "generators do not define a numerical semigroup")
    zero = (0,) * len(weights)
    best: list[tuple[int, Point] | None] = [None] * m
    best[0] = (0, zero)
    pending = [(0, zero, 0)]
    while pending:
        cost, point, residue = heappop(pending)
        if best[residue] != (cost, point):
            continue
        for axis, weight in enumerate(weights):
            next_point = tuple(value + (axis == j) for j, value in enumerate(point))
            candidate = (cost + weight, next_point)
            target = (residue + weight) % m
            if best[target] is None or candidate < best[target]:
                best[target] = candidate
                heappush(pending, (*candidate, target))
    require(all(record is not None for record in best), "unreachable residue")
    completed = [record for record in best if record is not None]
    return [record[0] for record in completed], {record[1] for record in completed}


def verify_case(case: Case) -> dict:
    m, weights = case.m, case.weights
    d = len(weights)
    points = tuple(sorted(case.points, key=lambda point: (sum(point), point)))
    point_set = set(points)
    require(len(points) == len(point_set) == m, "wrong number of distinct points")
    require(all(len(point) == d and all(value >= 0 for value in point) for point in points),
            "invalid exponent vector")
    units = tuple(tuple(int(i == j) for j in range(d)) for i in range(d))
    require((0,) * d in point_set and all(unit in point_set for unit in units),
            "inactive axis or absent origin")
    point_index = {point: index for index, point in enumerate(points)}
    degree = [sum(point) for point in points]
    predecessor: list[list[tuple[int, int, int]]] = []
    for point in points:
        row = []
        for axis, value in enumerate(point):
            if value:
                previous = tuple(item - (axis == j) for j, item in enumerate(point))
                require(previous in point_set, "point set is not downclosed")
                row.append((axis, point_index[previous], value))
        predecessor.append(row)
    residues = [sum(a * b for a, b in zip(point, weights)) % m for point in points]
    require(set(residues) == set(range(m)), "residue labels are not bijective")
    u = tuple(weight % m for weight in weights)
    nontrivial_split: list[list[tuple[int, int]]] = []
    for point, n in zip(points, degree):
        pairs = []
        if n >= 2:
            for first_index, first in enumerate(points):
                if first_index == 0:
                    continue
                second = tuple(total - value for total, value in zip(point, first))
                second_index = point_index.get(second)
                if second_index is not None and first_index <= second_index:
                    pairs.append((first_index, second_index))
            require(bool(pairs), "nonlinear point has no nontrivial split")
        nontrivial_split.append(pairs)
    distances, canonical = canonical_apery(m, weights)
    require(canonical == point_set, "stored point set differs from canonical Dijkstra result")
    point_weight = [sum(a * b for a, b in zip(point, weights)) for point in points]
    require(all(distances[residue] == cost for residue, cost in zip(residues, point_weight)),
            "stored points are not least-weight residue representatives")

    top: list[list[int]] = []
    boundary = [0] * m
    for index, point in enumerate(points):
        top_row = []
        for axis in range(d):
            same_fiber = [other for other in points
                          if all(other[j] == point[j] for j in range(d) if j != axis)]
            vertex = max(same_fiber, key=lambda other: other[axis])
            top_row.append(point_index[vertex])
            if vertex == point:
                boundary[index] += point[axis] + 1
        top.append(top_row)
    require(sum(boundary) == d * m, "fiber multiplicity sum failed")
    height = [max(sum(other) - sum(point) for other in points
                  if all(other[j] >= point[j] for j in range(d))) for point in points]
    C = sum(b * h for b, h in zip(boundary, height))
    J_shift = sum(max(value - 2, 0) for value in degree)
    Q = (d - 1) * m * (m - 1) // 2
    labels = [[(r - residue) % m for residue in residues] for r in range(m)]
    gamma = [[0] * m for _ in range(m)]
    counts: Counter[str] = Counter()
    for r in range(m):
        f = labels[r]
        require(sum(f) == m * (m - 1) // 2, "label sum failed")
        for index, n in enumerate(degree):
            if n == 0:
                continue
            numerator = sum(mult * f[previous] for _, previous, mult in predecessor[index])
            numerator -= (n - 1) * f[index] + r
            value = quotient(numerator, m, "Gamma numerator is not divisible by m")
            require(abs(value) <= n - 1, "Gamma degree bound failed")
            require(n != 1 or value == 0, "unit Gamma is nonzero")
            gamma[r][index] = value
            counts["gamma_point_target"] += 1

    targets = []
    point_rows = {}
    unit_index = [point_index[unit] for unit in units]
    for r in range(m):
        f = labels[r]
        R_fiber = sum(f[top[index][axis]] for index in range(m) for axis in range(d))
        R_boundary = sum(b * value for b, value in zip(boundary, f))
        require(R_fiber == R_boundary, "direct fibers and boundary sum disagree")
        H = quotient(Q - R_fiber, m, "H is not integral")
        require(H == r - (m - 1) + sum(gamma[r]), "original Gamma identity failed")
        slots: dict[int, int] = {}
        hat_slots: dict[int, int] = {}
        P = N = delta_sum = positive_delta_sum = 0
        hat_P = hat_N = hat_delta_sum = hat_positive_delta_sum = 0
        current_rows = []
        for index, n in enumerate(degree):
            if n < 2:
                continue
            choices = []
            for axis, previous, _ in predecessor[index]:
                numerator = f[unit_index[axis]] + f[previous] - f[index] - r
                kappa = quotient(numerator, m, "split carry is not integral")
                require(kappa in (-1, 0, 1), "split carry out of range")
                shifted = (r - u[axis]) % m
                require(gamma[r][index] - kappa == gamma[shifted][previous],
                        "shifted Gamma recursion failed")
                if kappa == 1:
                    ordinary_sum = u[axis] + residues[previous]
                    require(ordinary_sum == m + r - f[index], "split slot formula failed")
                    require(2 * r + 2 <= ordinary_sum <= m + r,
                            "positive split slot outside shared interval")
                    require(u[axis] > r and residues[previous] > r,
                            "positive split labels do not both exceed target")
                choices.append((kappa, axis, previous, shifted))
                counts["split_recursion"] += 1
            best_kappa = max(item[0] for item in choices)
            chosen = next(item for item in choices if item[0] == best_kappa)
            delta = gamma[r][index] - best_kappa
            require(delta == min(gamma[shifted][previous]
                                 for _, _, previous, shifted in choices),
                    "minimum shifted Gamma formula failed")
            require(abs(delta) <= n - 2, "residual degree bound failed")
            require(n != 2 or delta == 0, "quadratic residual is not zero")
            if best_kappa == 1:
                slot = m + r - f[index]
                require(slot not in slots, "positive slots collide across distinct points")
                slots[slot] = index
                P += 1
            elif best_kappa == -1:
                N += 1
            if n >= 3:
                delta_sum += delta
                positive_delta_sum += max(delta, 0)
            all_choices = []
            for first, second in nontrivial_split[index]:
                all_kappa = quotient(f[first] + f[second] - f[index] - r, m,
                                     "general split carry is not integral")
                require(all_kappa in (-1, 0, 1), "general split carry out of range")
                shifted_first = (r - residues[second]) % m
                shifted_second = (r - residues[first]) % m
                recursive_sum = gamma[shifted_first][first] + gamma[shifted_second][second]
                require(gamma[r][index] - all_kappa == recursive_sum,
                        "general split two-term Gamma recursion failed")
                require(abs(recursive_sum) <= n - 2, "general split residual bound failed")
                if all_kappa == 1:
                    ordinary_sum = residues[first] + residues[second]
                    require(ordinary_sum == m + r - f[index], "general split slot formula failed")
                    require(2 * r + 2 <= ordinary_sum <= m + r,
                            "general positive split slot outside shared interval")
                all_choices.append((all_kappa, first, second, recursive_sum))
                counts["all_split_two_term_recursion"] += 1
            hat_kappa = max(item[0] for item in all_choices)
            hat_chosen = next(item for item in all_choices if item[0] == hat_kappa)
            hat_delta = gamma[r][index] - hat_kappa
            require(hat_delta == min(item[3] for item in all_choices),
                    "general split minimum recursion failed")
            require(hat_kappa >= best_kappa and hat_delta <= delta,
                    "all-split optimization did not improve unit split")
            require(abs(hat_delta) <= n - 2 and (n != 2 or hat_delta == 0),
                    "all-split residual degree bound failed")
            if hat_kappa == 1:
                hat_slot = m + r - f[index]
                require(hat_slot not in hat_slots, "general positive slots collide")
                hat_slots[hat_slot] = index
                hat_P += 1
            elif hat_kappa == -1:
                hat_N += 1
            if n >= 3:
                hat_delta_sum += hat_delta
                hat_positive_delta_sum += max(hat_delta, 0)
            current_rows.append({"point": list(points[index]), "degree": n,
                                 "Gamma": gamma[r][index], "kappa": best_kappa,
                                 "delta": delta, "chosen_axis_zero_based": chosen[1],
                                 "hat_kappa": hat_kappa, "hat_delta": hat_delta,
                                 "hat_chosen_split": [list(points[hat_chosen[1]]),
                                                      list(points[hat_chosen[2]])]})
            counts["kappa_delta_point_target"] += 1
        U = m - 1 - r - P
        require(U >= 0, "more positive slots than shared interval capacity")
        require(H == delta_sum - U - N, "correlated carry identity failed")
        require(H <= delta_sum <= positive_delta_sum <= J_shift,
                "correlated carry bound chain failed")
        hat_U = m - 1 - r - hat_P
        require(hat_U >= 0, "general positive slots exceed interval capacity")
        require(H == hat_delta_sum - hat_U - hat_N, "general correlated identity failed")
        require(H <= hat_delta_sum <= delta_sum
                and hat_delta_sum <= hat_positive_delta_sum <= positive_delta_sum,
                "general correlated bound chain failed")
        targets.append({"r": r, "R": R_fiber, "H": H, "P": P, "N": N, "U": U,
                        "delta_sum_degree_ge_3": delta_sum,
                        "positive_delta_sum_degree_ge_3": positive_delta_sum,
                        "C_minus_delta_sum": C - delta_sum,
                        "C_minus_positive_delta_sum": C - positive_delta_sum,
                        "positive_slot": sorted(slots),
                        "all_split": {"P": hat_P, "N": hat_N, "U": hat_U,
                                      "delta_sum_degree_ge_3": hat_delta_sum,
                                      "positive_delta_sum_degree_ge_3": hat_positive_delta_sum,
                                      "C_minus_delta_sum": C - hat_delta_sum,
                                      "C_minus_positive_delta_sum": C - hat_positive_delta_sum,
                                      "positive_slot": sorted(hat_slots)}})
        point_rows[r] = current_rows
        counts["target"] += 1

    M = max(distances)
    actual_target = M % m
    conductor = M - m + 1
    genus = quotient(2 * sum(distances) - m * (m - 1), 2 * m, "nonintegral genus")
    left = conductor - genus
    W = (d + 1) * left - conductor
    D = sum(b * (M - weight) for b, weight in zip(boundary, point_weight))
    K = sum(b * ((M - weight) // m) for b, weight in zip(boundary, point_weight))
    require(D == targets[actual_target]["R"] + m * K, "real deficit decomposition failed")
    require(W == K - targets[actual_target]["H"], "Wilf carry identity failed")
    max_delta = max(row["delta_sum_degree_ge_3"] for row in targets)
    max_positive_delta = max(row["positive_delta_sum_degree_ge_3"] for row in targets)
    delta_targets = [row["r"] for row in targets if row["delta_sum_degree_ge_3"] == max_delta]
    positive_targets = [row["r"] for row in targets
                        if row["positive_delta_sum_degree_ge_3"] == max_positive_delta]
    hat_max_delta = max(row["all_split"]["delta_sum_degree_ge_3"] for row in targets)
    hat_max_positive_delta = max(row["all_split"]["positive_delta_sum_degree_ge_3"] for row in targets)
    hat_delta_targets = [row["r"] for row in targets
                         if row["all_split"]["delta_sum_degree_ge_3"] == hat_max_delta]
    hat_positive_targets = [row["r"] for row in targets
                            if row["all_split"]["positive_delta_sum_degree_ge_3"] == hat_max_positive_delta]
    diagnostic_targets = sorted({actual_target, delta_targets[0], positive_targets[0],
                                 hat_delta_targets[0], hat_positive_targets[0]})
    if m == 13:
        diagnostic_targets = sorted(set(diagnostic_targets) | {2, 6})
        for r, expected in ((2, (7, 0, 3, 0, -3)), (6, (0, 3, 6, 1, -8))):
            row = targets[r]
            require((row["P"], row["N"], row["U"], row["delta_sum_degree_ge_3"], row["H"])
                    == expected, "independent m13 hand-check mismatch")
    if m == 14:
        diagnostic_targets = sorted(set(diagnostic_targets) | {13})
        row = targets[13]
        require((row["P"], row["N"], row["U"], row["delta_sum_degree_ge_3"], row["H"])
                == (0, 3, 0, 4, 1), "independent m14 hand-check mismatch")
    return {
        "name": case.name, "source": case.source, "m": m, "d": d,
        "weights_in_coordinate_order": list(weights), "u": list(u),
        "B": [list(point) for point in points], "degree_count": dict(Counter(degree)),
        "canonical_Dijkstra_matches": True, "C": C, "J_shift": J_shift,
        "actual_apery": {"M": M, "r": actual_target, "c": conductor, "g": genus,
                         "L": left, "W": W, "D": D, "K": K,
                         "target_record": targets[actual_target]},
        "diagnostic_only_not_a_theorem": {
            "min_C_minus_delta_sum": C - max_delta,
            "max_delta_sum": max_delta, "max_delta_sum_target": delta_targets,
            "min_C_minus_positive_delta_sum": C - max_positive_delta,
            "max_positive_delta_sum": max_positive_delta,
            "max_positive_delta_sum_target": positive_targets,
            "all_split": {"min_C_minus_delta_sum": C - hat_max_delta,
                          "max_delta_sum": hat_max_delta,
                          "max_delta_sum_target": hat_delta_targets,
                          "min_C_minus_positive_delta_sum": C - hat_max_positive_delta,
                          "max_positive_delta_sum": hat_max_positive_delta,
                          "max_positive_delta_sum_target": hat_positive_targets}},
        "check_count": dict(counts), "target": targets,
        "point_detail_at_selected_target": [
            {"r": r, "point": point_rows[r]} for r in diagnostic_targets]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("correlated-carry-verification.json"))
    args = parser.parse_args()
    started = perf_counter()
    directory = Path(__file__).resolve().parent
    cases, source_hashes = read_cases(directory)
    records = [verify_case(case) for case in cases]
    counts: Counter[str] = Counter()
    for record in records:
        counts.update(record["check_count"])
    result = {"status": "passed",
              "scope": "seven stored exact Apéry instances, all residues; no random search",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "input_sha256": source_hashes,
              "environment": {"python": platform.python_version(),
                              "platform": platform.platform()},
              "case_count": len(records), "check_count": dict(counts),
              "case": records, "elapsed_seconds": round(perf_counter() - started, 6)}
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("status", "case_count", "check_count",
                                                  "elapsed_seconds")}, indent=2))
    for record in records:
        diagnostic = record["diagnostic_only_not_a_theorem"]
        print(record["name"], "C", record["C"], "J_shift", record["J_shift"],
              "min_C_minus_delta", diagnostic["min_C_minus_delta_sum"],
              "min_C_minus_delta_positive", diagnostic["min_C_minus_positive_delta_sum"])


if __name__ == "__main__":
    main()
