"""Verify a true Apery L-shape family that violates C >= sum(max(degree-2,0))."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import time


def check(n):
    assert n >= 8
    m = 5 * n - 3
    weights = (6 * n - 3, 6 * n - 4)
    B = {(x, y) for y in range(3) for x in range(n + 1)}
    B |= {(x, y) for y in range(3, n) for x in range(2)}
    assert len(B) == m
    values = {p: sum(a * b for a, b in zip(p, weights)) for p in B}
    assert len({v % m for v in values.values()}) == m
    C = 0
    rows = []
    for x, y in sorted(B):
        mass = (x + 1 if (x + 1, y) not in B else 0)
        mass += y + 1 if (x, y + 1) not in B else 0
        height = max(a + b - x - y for a, b in B if a >= x and b >= y)
        C += mass * height
        rows.append(((x, y), mass, height))
    J_shift = sum(max(x + y - 2, 0) for x, y in B)
    assert C == (5 * n * n - 15 * n + 36) // 2
    assert J_shift == (5 * n * n - 11 * n + 8) // 2
    assert J_shift - C == 2 * n - 14 > 0
    maximum = max(values.values())
    assert maximum == 6 * n * n + 9 * n - 8
    conductor = maximum - m + 1
    assert conductor == 6 * n * n + 4 * n - 4

    # Independent finite additive closure, with a full multiplicity interval
    # beyond the computed conductor to certify that no later gap is missed.
    generators = (m,) + weights
    bound = conductor + max(generators) + 2 * m
    member = bytearray(bound + 1)
    member[0] = 1
    for value in range(1, bound + 1):
        member[value] = any(value >= a and member[value - a] for a in generators)
    gaps = [value for value in range(1, bound + 1) if not member[value]]
    assert max(gaps) + 1 == conductor
    assert all(member[conductor:conductor + m])
    apery = [next(value for value in range(r, bound + 1, m) if member[value]) for r in range(m)]
    expected = [None] * m
    for value in values.values():
        expected[value % m] = value
    assert apery == expected
    assert m < min(weights) <= max(weights) < 2 * m
    genus = len(gaps)
    left = sum(member[:conductor])
    assert genus == 3 * n * n + 3 * n - 5
    assert left == 3 * n * n + n + 1
    W = 3 * left - conductor
    assert W == 3 * n * n - n + 7 > 0
    assert 2 * sum(values.values()) == m * (6 * n * n + 11 * n - 14)

    R = [sum(mass * ((r - values[p]) % m) for p, mass, _ in rows) for r in range(m)]
    Q = m * (m - 1) // 2
    assert min(R) >= Q  # Independent finite check of the already proved planar theorem.
    border = [((n + 1, 0), (0, n - 3), 5),
              ((0, n), (n - 1, 0), 1),
              ((2, 3), (0, 0), 6)]
    for a, representative, quotient in border:
        assert a not in B and representative in B
        assert sum(weights[i] * (a[i] - representative[i]) for i in range(2)) == quotient * m
    return {"parameter": n, "m": m, "generators": sorted(generators),
            "weights_in_coordinate_order": weights, "C": C, "J_shift": J_shift,
            "J_shift_minus_C": J_shift - C, "M": maximum, "c": conductor,
            "g": genus, "left_count": left, "W": W, "max_H": (Q - min(R)) // m,
            "closure_bound": bound, "point_count": len(B)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameter", nargs="+", type=int, default=list(range(8, 21)) + [31, 100])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if any(n < 8 or n > 1000 for n in args.parameter):
        parser.error("parameters must be in [8,1000]")
    started = time.monotonic()
    result = {"source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "scope": "Explicit parameter checks; the infinite family is proved in shifted-boundary.md.",
              "initial_discovery": {"seed": 2026090653, "effective_states": 1,
                                    "m": 42, "residues": [3, 40],
                                    "weights": [176571, 176440], "C": 153, "J_shift": 157},
              "case": [check(n) for n in args.parameter], "status": "passed"}
    result["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "cases": len(result["case"]),
                      "elapsed_seconds": result["elapsed_seconds"]}))


if __name__ == "__main__":
    main()
