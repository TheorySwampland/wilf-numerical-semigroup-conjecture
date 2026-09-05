"""Finite certificates for every lower factorization section of a gluing family."""

from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from time import process_time
import argparse
import json


WEIGHTS = (4, 5, 6, 7)
ZERO = (0, 0, 0, 0)


def weight(point):
    return sum(p * x for p, x in zip(WEIGHTS, point))


def predecessor(point, axis):
    return point[:axis] + (point[axis] - 1,) + point[axis + 1:]


def extend(states, n, missing=False):
    """Exhaust every admissible next representative using all immediate divisors."""
    if missing:
        return [state + (None,) for state in states]
    output = []
    for state in states:
        candidates = set()
        for axis, p in enumerate(WEIGHTS):
            if n >= p and state[n - p] is not None:
                point = list(state[n - p])
                point[axis] += 1
                candidates.add(tuple(point))
        for point in sorted(candidates):
            assert weight(point) == n
            if all(not point[i] or state[n - p] == predecessor(point, i)
                   for i, p in enumerate(WEIGHTS)):
                output.append(state + (point,))
    assert len(output) == len(set(output))
    return output


def cost(n, point, q):
    a = 7 * q + 1
    s = (q * (n + 4)) % a
    return sum(x for p, x in zip(WEIGHTS, point) if q * p > s)


def base_apery(q):
    a = 7 * q + 1
    return [0, *range(4, a), a + 1, a + 2, a + 3]


def margin(lookup, q):
    return sum(cost(n, lookup(n), q) for n in base_apery(q)) - (7 * q * q - q) // 2


def finite_case(prefix, q):
    states = extend(prefix, 7 * q + 1, missing=True)
    for n in range(7 * q + 2, 7 * q + 5):
        states = extend(states, n)
    histogram = Counter(margin(lambda n, state=state: state[n], q) for state in states)
    assert min(histogram) == 1
    return {"q": q, "section_count": len(states),
            "margin_histogram": dict(sorted(histogram.items())),
            "all_sections": [[point for point in state if point is not None]
                             for state in states]}


def polynomial_record(polynomial):
    return [[degree, coefficient] for degree, coefficient in sorted(polynomial.items())
            if coefficient]


def infinite_certificate(state):
    chosen = {point for point in state if point is not None}
    forbidden = set()
    for point in chosen:
        for i in range(4):
            child = list(point)
            child[i] += 1
            child = tuple(child)
            if weight(child) <= 42 and child not in chosen:
                if all(not child[j] or predecessor(child, j) in chosen for j in range(4)):
                    forbidden.add(child)
    forbidden = sorted(forbidden)
    caps = []
    for i in range(4):
        pure = [point[i] for point in forbidden
                if point[i] and sum(bool(x) for x in point) == 1]
        caps.append(min(pure) if pure else None)
    assert caps.count(None) == 1
    axis = caps.index(None)
    p = WEIGHTS[axis]
    finite = []
    infinite = []
    columns = []
    for base in product(*(range(cap) if cap is not None else [0] for cap in caps)):
        active = [point[axis] for point in forbidden
                  if all(point[j] <= base[j] for j in range(4) if j != axis)]
        height = min(active) if active else None
        if height == 0:
            continue
        columns.append({"base": base, "height": height})
        if height is None:
            infinite.append(base)
        else:
            for k in range(height):
                point = list(base)
                point[axis] = k
                finite.append(tuple(point))
    assert len(infinite) == p
    finite_by_value = {weight(point): point for point in finite}
    assert len(finite_by_value) == len(finite)
    largest_finite = max(finite_by_value, default=-1)
    assert largest_finite <= 42
    infinite_by_residue = {weight(point) % p: point for point in infinite}
    assert len(infinite_by_residue) == p

    numerator = Counter()
    for point in finite:
        n = weight(point)
        numerator[n] += 1
        numerator[n + p] -= 1
    for point in infinite:
        numerator[weight(point)] += 1
    target = Counter({0: 1, p: -1})
    for n in range(4, p + 4):
        target[n] += 1
    assert polynomial_record(numerator) == polynomial_record(target)

    def lookup(n):
        if n in finite_by_value:
            return finite_by_value[n]
        base = infinite_by_residue[n % p]
        distance = n - weight(base)
        assert distance >= 0 and distance % p == 0
        point = list(base)
        point[axis] += distance // p
        return tuple(point)

    for n, point in enumerate(state):
        if point is not None:
            assert lookup(n) == point
    for n in range(43, 43 + 7 * p):
        successor = list(lookup(n))
        successor[axis] += 1
        assert lookup(n + p) == tuple(successor)

    def block(h, k):
        point = lookup(7 * h + k - 3)
        return sum(x for coin, x in zip(WEIGHTS, point) if coin > k)

    def excess(h):
        return sum(block(h, k) for k in range(7)) - (7 * h - 4)

    period_values = [excess(h) for h in range(7, 7 + p)]
    increment = sum(period_values) - 7 * int(p > 4)
    assert increment >= 0
    initial = []
    for q in range(6, 6 + p):
        actual = margin(lookup, q)
        assert actual == sum(excess(h) for h in range(1, q + 1)) - block(q, 4)
        assert actual >= 1
        assert margin(lookup, q + p) == actual + increment
        initial.append({"q": q, "margin": actual})

    return {"prefix": [point for point in state if point is not None],
            "minimal_forbidden": forbidden, "axis": axis, "axis_weight": p,
            "pure_caps": caps, "columns": columns,
            "finite_point_max_weight": largest_finite,
            "infinite_column_count": len(infinite),
            "hilbert_numerator": polynomial_record(numerator),
            "hilbert_target": polynomial_record(target),
            "period_start_h": 7, "period_excess": period_values,
            "margin_increment": increment, "initial_margin": initial}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=float, default=15)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Python optimization would disable certificate assertions")
    if not 0 < args.seconds <= 15:
        parser.error("seconds must be in (0,15]")
    started = process_time()
    states = [(ZERO,)]
    prefix_count = []
    small = []
    for n in range(1, 43):
        states = extend(states, n, missing=n in (1, 2, 3))
        prefix_count.append([n, len(states)])
        if n in (21, 28, 35):
            small.append(finite_case(states, n // 7))
        assert process_time() - started <= args.seconds
    assert len(states) == 65
    certificates = []
    for state in states:
        certificates.append(infinite_certificate(state))
        assert process_time() - started <= args.seconds
    aggregate = {}
    for p in WEIGHTS:
        group = [row for row in certificates if row["axis_weight"] == p]
        aggregate[p] = {"count": len(group),
                        "increment_histogram": dict(sorted(Counter(
                            row["margin_increment"] for row in group).items())),
                        "minimum_initial_margin": min(
                            item["margin"] for row in group for item in row["initial_margin"]),
                        "largest_finite_point_weight": max(
                            row["finite_point_max_weight"] for row in group)}
    report = {"scope": "All lower sections at q=3,4,5; every prefix through weight 42; 65 exact infinite Hilbert and periodicity certificates. No q=2 enumeration.",
              "weights": WEIGHTS, "prefix_limit": 42, "prefix_count": prefix_count,
              "small_case": small, "certificate_count": len(certificates),
              "certificate": certificates, "aggregate": aggregate,
              "all_checks_passed": True,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "cpu_seconds": process_time() - started}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": report["cpu_seconds"],
                      "small": [{"q": row["q"], "sections": row["section_count"],
                                  "minimum_margin": min(row["margin_histogram"])}
                                for row in small],
                      "certificate_count": len(certificates), "aggregate": aggregate}))


if __name__ == "__main__":
    main()
