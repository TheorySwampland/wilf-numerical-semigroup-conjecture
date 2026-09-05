"""Target carry compensation with truncation and gluing; no random sampling."""

import argparse
import hashlib
import itertools
import json
import math
import runpy
import time
from pathlib import Path


def truncated_generators(m, small, conductor):
    limit = conductor + m
    member = [False] * limit
    member[0] = True
    for value in range(1, conductor):
        member[value] = any(value >= generator and member[value - generator]
                            for generator in [m] + small)
    if member[conductor - 1]:
        return None
    member[conductor:] = [True] * m
    reachable = [False] * limit
    reachable[0] = True
    generators = []
    for value in range(m, limit):
        if member[value] and not reachable[value]:
            generators.append(value)
            for target in range(value, limit):
                reachable[target] |= reachable[target - value]
    return generators


def shape_data(result):
    points = {tuple(point) for point in result["point"]}
    weights = result["weights"]
    dimension = len(weights)
    m = result["m"]
    height = {}
    boundary = {}
    histogram = [0] * m
    for point in sorted(points, key=lambda point: (-sum(point), point)):
        children = []
        multiplicity = 0
        for i in range(dimension):
            child = list(point)
            child[i] += 1
            child = tuple(child)
            if child in points:
                children.append(child)
            else:
                multiplicity += point[i] + 1
        height[point] = max((height[child] + 1 for child in children), default=0)
        boundary[point] = multiplicity
        residue = sum(x * y for x, y in zip(point, weights)) % m
        histogram[residue] += multiplicity
    lower_residual = sum(rank * multiplicity
                         for rank, multiplicity in enumerate(sorted(boundary.values(), reverse=True)))
    residual = [sum(count * (-residue % m) for residue, count in enumerate(histogram))]
    for target in range(1, m):
        residual.append(residual[-1] + dimension * m - m * histogram[target])
    defect = [(result["threshold"] - value) // m for value in residual]
    return {
        "height_sum": sum(height.values()), "H": defect,
        "rearrangement_R_lower": lower_residual,
        "rearrangement_twice_margin": 2 * (lower_residual + m * result["C"] - result["threshold"]),
    }


def compact(result):
    return {key: value for key, value in result.items()
            if key not in ["point", "pseudo_frobenius"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=55)
    parser.add_argument("--max-cases", type=int, default=5000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 60 or args.max_cases < 1:
        parser.error("seconds must lie in (0,60], max-cases must be positive")
    helper_path = Path(__file__).with_name("carry-bound-check.py")
    analyze = runpy.run_path(str(helper_path))["analyze"]
    started = time.monotonic()
    report = {
        "seconds_limit": args.seconds, "max_cases": args.max_cases,
        "scope": "deterministic consecutive-pair truncation grid and classical cyclic gluing of fixed bases",
        "truncation_case_count": 0, "positive_H_case_count": 0,
        "C_failure_count": 0, "L_B_failure_count": 0,
        "counterexample": [], "gluing": [], "smallest_positive_H_margin": None,
        "largest_H_example": None, "last_grid_parameter": None,
        "completed_grid": False,
    }
    # The gluing generator is above c+m, hence belongs to S and is not primitive.
    bases = [(5, [5, 7, 9])]
    for parameter in [4, 5, 10]:
        m = 3 * parameter + 2
        generators = truncated_generators(m, [5 * parameter + 2, 5 * parameter + 3], 4 * m)
        bases.append((m, generators))
    for m, generators in bases:
        base = analyze(m, generators[1:], True)
        base_shape = shape_data(base)
        for factor, scale in itertools.product([2, 3, 5], [3, 4]):
            if time.monotonic() - started >= args.seconds:
                break
            added = factor * scale * m + 1
            new_generators = [factor * value for value in generators] + [added]
            new = analyze(factor * m, new_generators[1:], True)
            assert new is not None and math.gcd(factor, added) == 1
            expected_C = (factor * base["C"]
                          + base["dimension"] * m * factor * (factor - 1) // 2
                          + factor * base_shape["height_sum"])
            expected_H = sum(base_shape["H"][(base["actual_target"] + (j * added) // factor) % m]
                             for j in range(factor))
            assert new["C"] == expected_C
            assert new["H_actual"] == expected_H
            report["gluing"].append({"base_generators": generators,
                                      "factor": factor, "added_generator": added,
                                      "expected_C": expected_C, "expected_H": expected_H,
                                      "result": compact(new)})
    multiplicities = [14, 17, 20, 23, 26, 29, 32] + [m for m in range(8, 41)
                                                        if m not in [14, 17, 20, 23, 26, 29, 32]]
    stop = False
    for m in multiplicities:
        for quotient in [4, 3, 5, 6, 7]:
            for offset in [0, 1, m // 3]:
                for first in range(m + 1, 2 * m):
                    for spacing in [1, 2, 3]:
                        if (report["truncation_case_count"] >= args.max_cases
                                or time.monotonic() - started >= args.seconds):
                            stop = True
                            break
                        conductor = quotient * m - offset
                        report["last_grid_parameter"] = [m, quotient, offset, first, spacing]
                        generators = truncated_generators(m, [first, first + spacing], conductor)
                        if generators is None:
                            continue
                        result = analyze(m, generators[1:])
                        assert result is not None
                        report["truncation_case_count"] += 1
                        H = result["H_actual"]
                        report["positive_H_case_count"] += int(H > 0)
                        report["C_failure_count"] += int(result["C"] < H)
                        report["L_B_failure_count"] += int(result["dynamic_bound"] < H)
                        result["truncation_input"] = report["last_grid_parameter"]
                        if H > 0:
                            incumbent = report["smallest_positive_H_margin"]
                            if incumbent is None or result["C"] - H < incumbent["C"] - incumbent["H_actual"]:
                                detailed = analyze(m, generators[1:], True)
                                detailed["truncation_input"] = report["last_grid_parameter"]
                                detailed["shape_certificate"] = shape_data(detailed)
                                report["smallest_positive_H_margin"] = detailed
                            incumbent = report["largest_H_example"]
                            if incumbent is None or H > incumbent["H_actual"]:
                                report["largest_H_example"] = compact(result)
                        if result["C"] < H and len(report["counterexample"]) < 3:
                            report["counterexample"].append(analyze(m, generators[1:], True))
                        if report["truncation_case_count"] % 1000 == 0:
                            print(f"tested={report['truncation_case_count']} positive_H={report['positive_H_case_count']}",
                                  flush=True)
                    if stop:
                        break
                if stop:
                    break
            if stop:
                break
        if stop:
            break
    report["completed_grid"] = not stop
    report["elapsed_seconds"] = round(time.monotonic() - started, 3)
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = hashlib.sha256(helper_path.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ["counterexample", "gluing", "smallest_positive_H_margin", "largest_H_example"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
