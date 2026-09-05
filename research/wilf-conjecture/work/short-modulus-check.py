"""One fixed redundant-modulus certificate for the infinite-section flux bridge."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import resource
from time import process_time


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; run without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    started = process_time()

    generators = (14, 22, 23, 57, 61, 62, 63)
    m, a = 14, 119
    non_m = generators[1:]
    weights = non_m + (m,)
    dimension = len(weights)
    present = [False] * 257
    present[0] = True
    for value in range(1, len(present)):
        present[value] = any(value >= p and present[value - p] for p in generators)
    c = next(value for value in range(1, len(present) - m + 1)
             if all(present[value:value + m]))
    assert c == 56 and not present[c - 1]
    assert all(present[c:])
    for p in generators:
        assert not any(present[x] and present[p - x] for x in range(1, p))
    gaps = tuple(value for value in range(c) if not present[value])
    left = tuple(value for value in range(c) if present[value])
    g, n = len(gaps), len(left)
    assert (g, n) == (43, 13)
    assert a >= c + max(generators) and present[a]

    def apery(modulus):
        answer = tuple(next(value for value in range(residue, len(present), modulus)
                            if present[value]) for residue in range(modulus))
        assert max(answer) == c + modulus - 1
        assert all(value < modulus or not present[value - modulus] for value in answer)
        return answer

    old_apery, new_apery = apery(m), apery(a)
    maximum = max(new_apery)

    def key(point):
        return (sum(p * coordinate for p, coordinate in zip(non_m, point[:-1])),
                point[:-1], point[-1])

    # The order is additive; integer-value DP therefore computes its exact minimum.
    best = [None] * (maximum + 1)
    best[0] = (0,) * dimension
    for value in range(1, maximum + 1):
        candidates = []
        for i, p in enumerate(weights):
            if value >= p and best[value - p] is not None:
                candidate = list(best[value - p])
                candidate[i] += 1
                candidates.append(tuple(candidate))
        if candidates:
            best[value] = min(candidates, key=key)
        assert (best[value] is not None) == present[value]

    old_point = {value: best[value][:-1] for value in old_apery}
    assert all(best[value][-1] == 0 for value in old_apery)
    old_B = set(old_point.values())
    expected_old_B = {(i, j, 0, 0, 0, 0) for i in range(4) for j in range(4 - i)}
    for i in range(2, len(non_m)):
        unit = [0] * len(non_m)
        unit[i] = 1
        expected_old_B.add(tuple(unit))
    assert old_B == expected_old_B and len(old_B) == m

    # Independently compare the DP against the Apéry-normal product formula.
    for value in range(maximum + 1):
        if present[value]:
            base_value = old_apery[value % m]
            quotient, remainder = divmod(value - base_value, m)
            assert quotient >= 0 and remainder == 0
            assert best[value] == old_point[base_value] + (quotient,)

    new_point = {value: best[value] for value in new_apery}
    new_B = set(new_point.values())
    assert len(new_B) == a

    def boundary(points):
        result = {}
        for point in points:
            result[point] = 0
            for i, coordinate in enumerate(point):
                if coordinate:
                    predecessor = list(point)
                    predecessor[i] -= 1
                    assert tuple(predecessor) in points
                successor = list(point)
                successor[i] += 1
                if tuple(successor) not in points:
                    result[point] += coordinate + 1
        assert sum(result.values()) == len(next(iter(points))) * len(points)
        return result

    old_boundary, new_boundary = boundary(old_B), boundary(new_B)
    M = max(old_apery)
    old_Q = (len(non_m) - 1) * m * (m - 1) // 2
    old_R = sum(old_boundary[point] * ((M - value) % m)
                for value, point in old_point.items())
    old_K = sum(old_boundary[point] * ((M - value) // m)
                for value, point in old_point.items())
    old_H, remainder = divmod(old_Q - old_R, m)
    assert remainder == 0
    assert (M, old_Q, old_R, old_K, old_H) == (69, 455, 441, 36, 1)
    assert old_K - old_H == dimension * n - c == 35

    intrinsic_boundary_sum = sum(old_boundary[best[value][:-1]] for value in left)
    flux_edges = []
    for value in left:
        point = best[value]
        for i, p in enumerate(weights):
            successor = list(point)
            successor[i] += 1
            successor = tuple(successor)
            if successor[:-1] in old_B and value + p >= c:
                assert successor == best[value + p]
                flux_edges.append({"from_value": value, "to_value": value + p,
                                   "axis_weight": p, "multiplicity": point[i] + 1,
                                   "from_point": point, "to_point": successor})
    flux = sum(edge["multiplicity"] for edge in flux_edges)
    assert intrinsic_boundary_sum == old_K == 36
    assert flux == dimension * n - intrinsic_boundary_sum == c - old_H == 55

    target = c - 1
    new_U = sum(point[i] for value, point in new_point.items()
                for i, p in enumerate(weights) if (target - value) % a >= a - p)
    new_R = sum(new_boundary[point] * ((target - value) % a)
                for value, point in new_point.items())
    new_Q = (dimension - 1) * a * (a - 1) // 2
    assert new_U == flux == 55
    assert (new_R, new_Q) == (43554, 42126)
    assert new_R - new_Q == a * (new_U - g) == a * (n - old_H) == 1428
    assert new_U >= g and flux < c

    result = {
        "scope": "One specified semigroup and redundant modulus 119; one target 55; no search.",
        "generators": generators,
        "coordinate_weights": weights,
        "order": "Minimize non-m actual weight, then ascending non-m lex, then m exponent.",
        "m": m, "e": dimension, "c": c, "g": g, "n": n, "gap": gaps, "left": left,
        "old_apery_by_residue": old_apery,
        "old_section": [{"value": value, "point": old_point[value],
                         "boundary": old_boundary[old_point[value]],
                         "copies_below_c": (M - value) // m}
                        for value in sorted(old_point)],
        "old_Q": old_Q, "old_R": old_R, "old_K": old_K, "old_H": old_H,
        "new_modulus": a, "target": target,
        "new_apery_by_residue": new_apery,
        "new_section": [{"value": value, "point": new_point[value],
                         "boundary": new_boundary[new_point[value]]}
                        for value in sorted(new_point)],
        "intrinsic_boundary_sum_below_c": intrinsic_boundary_sum,
        "flux_edges": flux_edges, "V": flux, "V_minus_c": flux - c,
        "new_U": new_U, "new_U_minus_g": new_U - g,
        "new_R": new_R, "new_Q": new_Q, "new_R_minus_Q": new_R - new_Q,
        "all_checks_passed": True,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "cpu_seconds": process_time() - started,
    }
    assert result["cpu_seconds"] < 5
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in
                     ("all_checks_passed", "cpu_seconds", "source_sha256",
                      "new_U", "V_minus_c", "new_R_minus_Q")}))


if __name__ == "__main__":
    main()
