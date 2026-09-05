"""Target C<J on canonical Apéry shapes and independently check Gamma identities."""

import argparse
import hashlib
import json
import math
import random
import runpy
import sys
import time
from collections import Counter
from pathlib import Path

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
SORT = runpy.run_path(str(WORK / "sorting-adversary.py"))
ANALYZE = runpy.run_path(str(WORK / "carry-bound-check.py"))["analyze"]


def gamma_audit(m, weights):
    result = ANALYZE(m, weights, True)
    assert result is not None
    points = {tuple(point) for point in result["point"]}
    d = len(weights)
    labels = {point: sum(x * y for x, y in zip(point, weights)) % m for point in points}
    boundary = {}
    for point in points:
        boundary[point] = sum(point[i] + 1 for i in range(d)
                              if point[:i] + (point[i] + 1,) + point[i + 1:] not in points)
    J = sum(sum(point) - 1 for point in points if sum(point) >= 3)
    H_values = []
    checked_gamma = 0
    for target in range(m):
        f = {point: (target - labels[point]) % m for point in points}
        gamma_sum = 0
        positive_quadratic_slots = []
        for point in points:
            degree = sum(point)
            if not degree:
                continue
            predecessor_sum = sum(point[i] * f[point[:i] + (point[i] - 1,) + point[i + 1:]]
                                  for i in range(d) if point[i])
            numerator = predecessor_sum - (degree - 1) * f[point] - target
            assert numerator % m == 0
            gamma = numerator // m
            assert -(degree - 1) <= gamma <= degree - 1
            assert degree != 1 or gamma == 0
            gamma_sum += gamma
            checked_gamma += 1
            if degree == 2 and gamma == 1:
                unit_sum = sum(point[i] * (weights[i] % m) for i in range(d))
                assert 2 * target + 2 <= unit_sum <= m + target
                positive_quadratic_slots.append(unit_sum)
        assert len(set(positive_quadratic_slots)) == len(positive_quadratic_slots)
        assert len(positive_quadratic_slots) <= m - 1 - target
        R = sum(boundary[point] * f[point] for point in points)
        Q = (d - 1) * m * (m - 1) // 2
        assert (Q - R) % m == 0
        H = (Q - R) // m
        assert H == target - (m - 1) + gamma_sum
        assert H <= J
        H_values.append(H)
    result["J"] = J
    result["C_minus_J"] = result["C"] - J
    result["max_degree"] = max(map(sum, points))
    result["degree_histogram"] = dict(Counter(map(sum, points)))
    result["Gamma_checks"] = checked_gamma
    result["H_all_target"] = H_values
    return result


def fresh(rng):
    dimension = rng.choice([3, 3, 4, 4, 5, 6, 7])
    quadratic_size = math.comb(dimension + 2, 2)
    cubic_size = math.comb(dimension + 3, 3)
    m = rng.randint(quadratic_size + 1, min(250, 2 * cubic_size))
    return m, rng.sample(range(1, m), dimension), [0] * dimension


def mutate(state, rng):
    m, residues, offsets = state
    residues, offsets = list(residues), list(offsets)
    i = rng.randrange(len(residues))
    action = rng.randrange(8)
    if action < 3:
        residues[i] = (residues[i] + rng.choice([-3, -2, -1, 1, 2, 3])) % m
    elif action < 5:
        residues[i] = rng.randrange(1, m)
    elif action == 5:
        offsets[i] = max(0, min(8, offsets[i] + rng.choice([-1, 1])))
    elif action == 6:
        m = max(math.comb(len(residues) + 2, 2) + 1,
                min(250, m + rng.choice([-2, -1, 1, 2])))
        residues = [value % m for value in residues]
    else:
        offsets = [0] * len(residues)
    return m, residues, offsets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2026090639)
    parser.add_argument("--seconds", type=float, default=40)
    parser.add_argument("--max-cases", type=int, default=10000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 45 or not 0 < args.max_cases <= 10000:
        parser.error("seconds must be in (0,45], max-cases in [1,10000]")
    rng = random.Random(args.seed)
    start = time.monotonic()
    report = {"seed": args.seed, "seconds_limit": args.seconds, "max_cases": args.max_cases,
              "scope": "target C-J directly; narrow positive generator interval; m exceeds full quadratic capacity",
              "effective_states": 0, "attempts": 0, "counterexample_found": False,
              "known_shape": [], "best": None, "trace": []}
    for m, weights in [(14, [22, 23, 57, 61, 62, 63]),
                       (28, [44, 46, 114, 122, 124, 126, 85]),
                       (73, [74, 177, 322, 948])]:
        report["known_shape"].append(gamma_audit(m, weights))
    state = fresh(rng)
    current = None
    best_shape = None
    restart_id = -1
    while report["effective_states"] < args.max_cases and time.monotonic() - start < args.seconds:
        if report["effective_states"] // 400 != restart_id:
            restart_id = report["effective_states"] // 400
            state, current = fresh(rng), None
        report["attempts"] += 1
        proposed = mutate(state, rng)
        m, residues, offsets = proposed
        if (0 in residues or len(set(residues)) != len(residues)
                or math.gcd(m, *residues) != 1):
            continue
        weights = [100 * m * m + offset * m + residue
                   for residue, offset in zip(residues, offsets)]
        shape = SORT["shape_data"](m, residues, weights)
        J = sum(sum(point) - 1 for point in shape["B"] if sum(point) >= 3)
        degree = max(map(sum, shape["B"]))
        assert degree >= 3 and J > 0
        score = (shape["C"] - J) / J
        report["effective_states"] += 1
        if best_shape is None or score < best_shape["score"]:
            best_shape = {"m": m, "weights": weights, "C": shape["C"], "J": J,
                          "score": score, "max_degree": degree}
            report["trace"].append({"case": report["effective_states"], **best_shape})
            print(json.dumps(report["trace"][-1]), flush=True)
        if shape["C"] < J:
            report["counterexample_found"] = True
            break
        temperature = 0.08 * (1.1 - (report["effective_states"] % 400) / 400)
        if current is None or score <= current or rng.random() < math.exp(min(0, (current - score) / temperature)):
            state, current = proposed, score
    if best_shape is not None:
        report["best"] = gamma_audit(best_shape["m"], best_shape["weights"])
    report["compressed_counterexample"] = gamma_audit(20, [43, 39, 24])
    report["square_corner_counterexample"] = gamma_audit(15, [16, 19])
    assert report["compressed_counterexample"]["C"] == 19
    assert report["compressed_counterexample"]["J"] == 26
    assert report["square_corner_counterexample"]["C"] == 24
    assert report["square_corner_counterexample"]["J"] == 25
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = {name: hashlib.sha256((WORK / name).read_bytes()).hexdigest()
                                for name in ["sorting-adversary.py", "carry-bound-check.py", "modular_adversary.py"]}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ["known_shape", "best", "trace"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
