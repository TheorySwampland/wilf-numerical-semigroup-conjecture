"""Check explicit prime-quotient moment obstructions for two cubic shapes."""

from __future__ import annotations

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import time


def matrix(points):
    return [[sum(x[i] * x[j] for x in points) for j in range(3)] for i in range(3)]


def label_count(points, vector, prime):
    result = [0] * prime
    for point in points:
        result[sum(x * y for x, y in zip(point, vector)) % prime] += 1
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.process_time()
    full = {point for point in product(range(4), repeat=3) if sum(point) <= 3}
    first = full - {(2, 1, 0), (1, 2, 0), (1, 1, 1)}
    assert len(first) == 17
    sums = [sum(x[i] for x in first) for i in range(3)]
    moments = matrix(first)
    assert sums == [11, 11, 14]
    assert moments == [[21, 1, 5], [1, 21, 5], [5, 5, 26]]
    polynomial = [sum((x - y) ** 2 for x, y, z in first),
                  sum(2 * (x - y) * (8 * y + z) for x, y, z in first),
                  sum((8 * y + z) ** 2 for x, y, z in first)]
    assert polynomial == [40, -320, 1450]
    roots = []
    for a in range(17):
        original = sum((a * x + (8 - a) * y + z) ** 2 for x, y, z in first)
        assert original % 17 == 6 * (a - 3) * (a - 5) % 17
        if original % 17 == 0:
            roots.append(a)
    assert roots == [3, 5]
    collisions = []
    for a in roots:
        vector = (a, (8 - a) % 17, 1)
        unit = (1, 0, 0) if a == 3 else (0, 1, 0)
        cube = (0, 0, 3)
        assert unit in first and cube in first and unit != cube
        assert sum(x * y for x, y in zip(unit, vector)) % 17 == 3
        assert sum(x * y for x, y in zip(cube, vector)) % 17 == 3
        collisions.append({"vector": vector, "point_pair": [unit, cube]})

    second = full - {(2, 0, 1), (1, 2, 0)}
    assert len(second) == 18
    sums2 = [sum(x[i] for x in second) for i in range(3)]
    assert sums2 == [12, 13, 14]
    polynomial2 = [sum(x * x for x, y, z in second),
                   sum(2 * x * (y + z) for x, y, z in second),
                   sum((y + z) ** 2 for x, y, z in second)]
    assert polynomial2 == [22, 16, 61]
    allowed = []
    for vector in product(range(3), repeat=3):
        first_moment = sum(sum(x * y for x, y in zip(point, vector)) for point in second)
        second_moment = sum(sum(x * y for x, y in zip(point, vector)) ** 2 for point in second)
        if first_moment % 3 == second_moment % 3 == 0:
            allowed.append(vector)
    assert allowed == [(0, 0, 0), (1, 1, 1), (2, 2, 2)]
    counts = [label_count(second, vector, 3) for vector in allowed]
    assert counts == [[18, 0, 0], [9, 3, 6], [9, 6, 3]]
    assert all(count != [6, 6, 6] for count in counts)
    # This also certifies why modular moments alone are insufficient when
    # m / p >= p: both nonzero equal-axis labels pass all p-1 moments.
    result = {
        "status": "passed",
        "scope": "Two explicit quotient obstructions; no search for new shapes or semigroups.",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "order_17": {"B": sorted(first), "coordinate_sum": sums,
                     "second_moment_matrix": moments,
                     "substitution_b_equals_8_minus_a": polynomial,
                     "polynomial_mod_17": [x % 17 for x in polynomial],
                     "normalized_roots": roots, "collision": collisions},
        "order_18": {"B": sorted(second), "coordinate_sum": sums2,
                     "second_moment_matrix": matrix(second),
                     "substitution_b_equals_c": polynomial2,
                     "polynomial_mod_3": [x % 3 for x in polynomial2],
                     "all_modular_moment_solutions": allowed,
                     "exact_label_count": counts},
        "elapsed_process_seconds": time.process_time() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "elapsed_process_seconds")}))


if __name__ == "__main__":
    main()
