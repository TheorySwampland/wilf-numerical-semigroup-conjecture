"""Exact, bounded certificates for packing-allocation.md (standard library only)."""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from time import process_time


def simplex(d, degree):
    return {p for p in product(range(degree + 1), repeat=d) if sum(p) <= degree}


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def vector_sum(points, d):
    return tuple(sum(p[i] for p in points) for i in range(d))


def unit(d, i):
    return tuple(int(j == i) for j in range(d))


def invariant(B):
    d = len(next(iter(B)))
    b = {y: sum(y[i] + 1 for i in range(d) if add(y, unit(d, i)) not in B) for y in B}
    h = {y: max(sum(z) - sum(y) for z in B if all(a <= c for a, c in zip(y, z))) for y in B}
    C = sum(b[y] * h[y] for y in B)
    V = sum(abs(b[x] - b[y]) for x, y in combinations(B, 2))
    assert sum(b.values()) == d * len(B)
    return {"m": len(B), "d": d, "E": sum(sum(y) == 2 for y in B),
            "t": sum(sum(y) == 3 for y in B), "C": C, "V": V}


def unit_certificate(B, I):
    d = len(next(iter(B)))
    D = {tuple(0 for _ in range(d))} | {unit(d, i) for i in I}
    A = {a for a in B if all(add(a, q) in B for q in D)}
    U = {sub(a, q) for a in A for q in D}
    formula = sum(1 + sum(y[i] == 0 for i in I) for y in A)
    assert formula == len(U)
    return {"I": list(I), "A": sorted(A), "D": sorted(D), "U": sorted(U),
            "size": len(U), "sum_U": vector_sum(U, d)}


def all_unit_certificate(B):
    d = len(next(iter(B)))
    return [unit_certificate(B, I) for size in range(d + 1)
            for I in combinations(range(d), size)]


def check_average(B, certificates):
    d = len(next(iter(B)))
    p = [Fraction(i + 1, d + 2) for i in range(d)]
    direct = Fraction(0)
    for y in B:
        U = {i for i in range(d) if add(y, unit(d, i)) in B}
        factor = Fraction(1)
        for i in range(d):
            if i not in U:
                factor *= 1 - p[i]
        direct += factor * (1 + sum(p[i] for i in U if y[i] == 0))
    average = Fraction(0)
    for row in certificates:
        weight = Fraction(1)
        for i in range(d):
            weight *= p[i] if i in row["I"] else 1 - p[i]
        average += weight * row["size"]
    assert average == direct
    return {"probability": [str(v) for v in p], "exact_average": str(direct)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = process_time()
    family = []
    for d in range(2, 9):
        B = {p for p in simplex(d, 3) if p[0] * p[1] == 0}
        inv = invariant(B)
        assert inv["m"] == comb(d + 3, 3) - d - 1
        assert inv["E"] == comb(d + 1, 2) - 1
        assert inv["t"] == comb(d + 2, 3) - d
        assert inv["C"] == 2 * (d + 1)
        A = {tuple(0 for _ in range(d))} | {unit(d, i) for i in range(2, d)}
        D = {p for p in B if sum(p) <= 2}
        assert all(add(a, q) in B for a in A for q in D)
        U = {sub(a, q) for a in A for q in D}
        expected = comb(d + 2, 2) - 1 + (d - 2) * (comb(d + 1, 2) - 1)
        assert len(U) == expected
        assert len(U) - len(B) == 2 + d * (d + 1) * (d - 4) // 3
        row = {**inv, "packing_size": len(U), "packing_excess": len(U) - len(B)}
        if d == 4:
            cert = all_unit_certificate(B)
            row.update({"B": sorted(B), "A": sorted(A), "D": sorted(D), "U": sorted(U),
                        "unit_size": [x["size"] for x in cert], "average_check": check_average(B, cert)})
        family.append(row)

    exception = []
    deletion = [{(1, 2, 0), (1, 0, 2)}, {(2, 0, 1), (1, 2, 0)}]
    for index, deleted in enumerate(deletion):
        B = simplex(3, 3) - deleted
        inv = invariant(B)
        assert inv["m"] == 18 and inv["C"] == 6 and inv["t"] == 8
        cert = all_unit_certificate(B)
        assert max(x["size"] for x in cert) == 18
        total = vector_sum(B, 3)
        selected_I = [(1, 2), (0, 1, 2)] if index == 0 else [(0, 1, 2)]
        selected = [next(x for x in cert if tuple(x["I"]) == I) for I in selected_I]
        assert all(row["size"] == 18 for row in selected)
        relation = [sub(row["sum_U"], total) for row in selected]
        if index == 0:
            assert relation == [(-4, -11, -11), (-8, -12, -12)]
            coefficient = [6, -1]
        else:
            relation.append(tuple(2 * a for a in total))
            assert relation == [(-14, -12, -6), (24, 26, 28)]
            coefficient = [5, 3]
        combined = tuple(sum(k * v[i] for k, v in zip(coefficient, relation)) for i in range(3))
        collision = (2, 0, 0)
        assert all((a - b) % 18 == 0 for a, b in zip(combined, collision))
        assert collision in B and (0, 0, 0) in B
        exception.append({**inv, "deleted": sorted(deleted), "B": sorted(B), "sum_B": total,
                          "all_nonempty_unit_size": [x["size"] for x in cert if x["I"]],
                          "saturated": selected, "kernel_relation": relation,
                          "combination_coefficient": coefficient, "combined": combined,
                          "collision": [collision, (0, 0, 0)], "average_check": check_average(B, cert)})

    result = {"scope": "Seven explicit family members and two saturated-packing certificates; no shape or group enumeration.",
              "family": family, "saturated_exception": exception, "all_checks_passed": True,
              "cpu_seconds": process_time() - start, "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("all_checks_passed", "cpu_seconds", "source_sha256")}))


if __name__ == "__main__":
    main()
