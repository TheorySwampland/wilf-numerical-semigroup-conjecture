"""Check the exact conductor-layer loss and a unique-Apéry four-generator family."""

import argparse
import hashlib
import itertools
import json
import runpy
import time
from pathlib import Path


WORK = Path(__file__).resolve().parent
HELPER = WORK / "generator-modulus-check.py"
MODULE = runpy.run_path(str(HELPER))


def verify(generators, deadline, parameter=None):
    generators = sorted(generators)
    m, a = generators[0], generators[-1]
    weights = generators[:-1]
    d = len(weights)
    result = MODULE["measure"](a, weights, include_points=True)
    B = {tuple(point) for point in result["point"]}
    value = {point: sum(x * weight for x, weight in zip(point, weights)) for point in B}
    A = sorted(value.values())
    b = {point: sum(point[i] + 1 for i in range(d)
                    if point[:i] + (point[i] + 1,) + point[i + 1:] not in B)
         for point in B}
    member = [True]
    consecutive = 0
    while consecutive < m:
        n = len(member)
        member.append(any(n >= g and member[n - g] for g in generators))
        consecutive = consecutive + 1 if member[-1] else 0
        assert time.monotonic() < deadline
    c = len(member) - m
    gaps = [n for n in range(c) if not member[n]]
    left = [n for n in range(c) if member[n]]
    assert c == result["c"] and len(gaps) == result["g"] and len(left) == result["n"]
    assert all(not any(g > other and (g - other >= c or member[g - other])
                       for other in generators) for g in generators)
    independent_A = [next(w for w in range(r, c + a, a) if w >= c or member[w])
                     for r in range(a)]
    assert sorted(independent_A) == A
    thresholds = sorted(range(c, 0, -a))
    layer = []
    for theta in thresholds:
        N = sum(w < theta for w in A)
        boundary = sum(b[p] for p in B if value[p] < theta)
        length = min(a, theta)
        gap_count = sum(max(0, theta - a) <= gap < theta for gap in gaps)
        crossing_count = 0
        for point in B:
            for i in range(d):
                if point[i] and value[point] - weights[i] < theta <= value[point]:
                    crossing_count += point[i]
        assert gap_count == length - N
        assert crossing_count == d * N - boundary
        layer.append({"threshold": theta, "length": length, "N": N,
                      "boundary_mass": boundary, "gap_count": gap_count,
                      "crossing_count": crossing_count,
                      "margin": crossing_count - gap_count})
    assert sum(row["crossing_count"] for row in layer) == result["U"]
    assert sum(row["gap_count"] for row in layer) == result["g"]
    assert sum(row["margin"] for row in layer) == result["U"] - result["g"]
    ways = [0] * (result["M"] + 1)
    ways[0] = 1
    for weight in weights:
        for w in range(weight, len(ways)):
            ways[w] += ways[w - weight]
    assert all(ways[w] >= 1 for w in A)
    result.update({"generators": generators, "layer": layer,
                   "unique_apery_factorizations": all(ways[w] == 1 for w in A),
                   "independent_closure_checks": True})
    if parameter is not None:
        t = parameter
        expected_B = {(x, y, z) for x in range(t + 1) for y in range(2) for z in range(2)}
        expected_B.remove((t, 1, 1))
        assert B == expected_B and result["unique_apery_factorizations"]
        assert result["M"] == t * a + 4
        assert result["c"] == (t - 1) * a + 5 == 4 * t * t - t + 2
        assert result["g"] == 2 * t * t + t
        assert result["U"] == result["g"] + 1 and result["H"] == -1
        assert result["W"] == 4 * t * t - 7 * t + 6
        forbidden = [((0, 2, 0), (1, 0, 0), 1),
                     ((0, 0, 2), (0, 1, 0), 1),
                     ((t + 1, 0, 0), (0, 0, 1), t - 1),
                     ((t, 1, 1), (0, 0, 0), t + 1)]
        for outside, inside, quotient in forbidden:
            assert outside not in B and inside in B
            assert sum((x - y) * weight for x, y, weight in zip(outside, inside, weights)) == quotient * a
            assert quotient > 0
        for h, row in enumerate(layer):
            assert row["threshold"] == h * a + 5
            if h == 0:
                expected = (1, 0, -1)
            elif h < t - 1:
                expected = (4 * h, 8 * h - 4, 8 * h - 4 * t + 1)
            else:
                expected = (4 * t - 3, 9 * t - 11, 3 * t - 4)
            assert (row["N"], row["boundary_mass"], row["margin"]) == expected
        result["parameter"] = t
        result["forbidden_certificate"] = forbidden
        result["all_family_formulas_match"] = True
    assert time.monotonic() < deadline
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 15:
        parser.error("seconds must be in (0,15]")
    start = time.monotonic()
    deadline = start + args.seconds
    report = {"scope": "fixed layer obstruction, six four-generator members, and eight mixed-radix boxes; no search",
              "seconds_limit": args.seconds,
              "fixed": verify([7, 10, 11], deadline), "family": [], "mixed_radix": []}
    for t in [2, 3, 4, 10, 30, 100]:
        report["family"].append(verify([4 * t - 1, 4 * t + 1, 4 * t + 2, 4 * t + 3],
                                        deadline, parameter=t))
    for lengths in [(2, 3), (4, 3), (2, 2, 3), (3, 4, 3),
                    (2, 3, 4), (2, 2, 2, 3), (2, 3, 2, 4), (2, 100)]:
        beta = [1]
        for length in lengths[:-1]:
            beta.append(beta[-1] * length)
        block = beta[-1]
        q = lengths[-1]
        a = q * block - 1
        natural_weights = [a - value for value in beta]
        case = verify([a, *natural_weights], deadline)
        shape = set(itertools.product(*[range(length) for length in lengths]))
        top = tuple(length - 1 for length in lengths)
        shape.remove(top)
        assert {tuple(reversed(point)) for point in case["point"]} == shape
        assert case["unique_apery_factorizations"]
        lower_height = sum(length - 1 for length in lengths[:-1])
        height = lower_height + q - 1
        assert case["M"] == (height - 2) * a + block
        assert case["g"] == (height - 2) * (a - 1) // 2
        assert 2 * case["g"] == (height - 2) * (a - 1)
        assert case["U_minus_g"] == block - lower_height - 1 >= 0
        for i in range(len(lengths) - 1):
            assert lengths[i] * natural_weights[i] - natural_weights[i + 1] == (lengths[i] - 1) * a
        assert q * natural_weights[-1] - natural_weights[0] == (q - 2) * a
        assert sum(x * weight for x, weight in zip(top, natural_weights)) == (height - 1) * a
        case.update({"lengths": lengths, "beta": beta, "natural_weights": natural_weights,
                     "block": block, "lower_height": lower_height, "height": height,
                     "all_mixed_radix_formulas_match": True})
        report["mixed_radix"].append(case)
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = hashlib.sha256(HELPER.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"elapsed_seconds": report["elapsed_seconds"],
                      "fixed_margin": [row["margin"] for row in report["fixed"]["layer"]],
                      "family": [{"t": row["parameter"], "U_minus_g": row["U_minus_g"],
                                  "H": row["H"], "minimum_layer_margin": min(
                                      layer["margin"] for layer in row["layer"]),
                                  "unique_apery_factorizations": row["unique_apery_factorizations"]}
                                 for row in report["family"]]}))


if __name__ == "__main__":
    main()
