"""Audit generator-modulus identities and target largest-modulus gluing shapes."""

import argparse
import hashlib
import json
import math
import runpy
import time
from pathlib import Path


WORK = Path(__file__).resolve().parent
HELPER = WORK / "carry-bound-check.py"
APERY = runpy.run_path(str(HELPER))["apery"]


def measure(modulus, weights, best=None, scale=1, include_points=False):
    if best is None:
        best = APERY(modulus, weights)
    assert all(item is not None for item in best)
    actual_weights = [scale * weight for weight in weights]
    points = {point for _, point in best}
    value = {point: scale * weight for weight, point in best}
    maximum = max(value.values())
    d = len(weights)
    b = {point: sum(point[i] + 1 for i in range(d)
                    if point[:i] + (point[i] + 1,) + point[i + 1:] not in points)
         for point in points}
    assert len(points) == modulus and sum(b.values()) == d * modulus
    assert len({weight % modulus for weight in value.values()}) == modulus
    R = sum(b[p] * ((maximum - value[p]) % modulus) for p in points)
    K = sum(b[p] * ((maximum - value[p]) // modulus) for p in points)
    D = sum(b[p] * (maximum - value[p]) for p in points)
    Q = (d - 1) * modulus * (modulus - 1) // 2
    assert D == R + modulus * K == d * modulus * maximum - (d + 1) * sum(value.values())
    assert (Q - R) % modulus == 0
    H = (Q - R) // modulus
    genus = sum(weight // modulus for weight in value.values())
    conductor = maximum - modulus + 1
    n = conductor - genus
    W = (d + 1) * n - conductor
    assert W == K - H
    result = {"modulus": modulus, "weights": actual_weights, "M": maximum,
              "c": conductor, "g": genus, "n": n, "e": d + 1,
              "R": R, "Q": Q, "K": K, "H": H, "W": W,
              "max_degree": max(map(sum, points))}
    if max(actual_weights) < modulus:
        U = sum(p[i] * int((maximum - value[p]) % modulus >= modulus - actual_weights[i])
                for p in points for i in range(d))
        assert R - Q == modulus * (U - genus)
        assert K == d * n - U
        result["U"] = U
        result["U_minus_g"] = U - genus
    if include_points:
        result["point"] = sorted(points)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=20)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 20:
        parser.error("seconds must be in (0,20]")
    start = time.monotonic()
    bases = [[14, 22, 23, 57, 61, 62, 63], [73, 74, 177, 322, 948],
             [83, 161, 558, 559, 580, 817, 823], [89, 169, 170, 179],
             [13, 14, 16, 17], [19, 39, 41, 50, 52, 53],
             [14, 29, 305, 306, 307]]
    report = {"scope": "fixed generator-modulus identity audit; deterministic largest-generator gluing stress test",
              "seconds_limit": args.seconds, "maximum_modulus": 6000,
              "fixed": [], "gluing_checked": 0, "gluing_parameter_attempt": 0,
              "coordinate_order": ["ascending", "descending"], "best": None,
              "counterexample": None, "stopped_on_time": False}
    base_data = []
    for generators in bases:
        minimum = generators[0]
        initial = APERY(minimum, generators[1:])
        base_A = [value for value, _ in initial]
        base_data.append((generators, base_A))
        fixed = [measure(a, [g for g in generators if g != a]) for a in generators]
        assert len({(row["c"], row["g"], row["W"]) for row in fixed}) == 1
        report["fixed"].append({"generators": generators, "all_generator_modulus": fixed})
    offsets_by_base = [sorted(set([*range(1, min(g[0], 24) + 1), g[0] - 1, g[0],
                                  g[0] + 1, g[-1] // 2])) for g in bases]
    stop = False
    for q in [2, 3, 5, 11, 23, 7, 17, 4]:
        for offset_index in range(max(map(len, offsets_by_base))):
            for base_index, (generators, base_A) in enumerate(base_data):
                if offset_index >= len(offsets_by_base[base_index]):
                    continue
                if time.monotonic() - start >= args.seconds - 0.5:
                    report["stopped_on_time"] = stop = True
                    break
                offset = offsets_by_base[base_index][offset_index]
                a = q * generators[-1] + offset
                report["gluing_parameter_attempt"] += 1
                if a > report["maximum_modulus"] or math.gcd(q, a) != 1:
                    continue
                if a < base_A[a % generators[0]]:
                    continue
                assert a > q * max(generators)
                for order in [generators, list(reversed(generators))]:
                    row = measure(a, order, best=APERY(a, order), scale=q)
                    report["gluing_checked"] += 1
                    row["base_generators"] = generators
                    row["q"] = q
                    row["offset"] = offset
                    row["generators"] = sorted([a, *[q * g for g in generators]])
                    if report["best"] is None or row["H"] > report["best"]["H"]:
                        report["best"] = row
                    if row["H"] > 0:
                        report["counterexample"] = measure(a, order, scale=q, include_points=True)
                        report["counterexample"].update({key: row[key] for key in
                                                         ["base_generators", "q", "offset", "generators"]})
                        stop = True
                        break
                if stop:
                    break
            if stop:
                break
        if stop:
            break
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    assert report["elapsed_seconds"] <= args.seconds
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = hashlib.sha256(HELPER.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ["fixed", "coordinate_order", "script_sha256", "helper_sha256"]}))


if __name__ == "__main__":
    main()
