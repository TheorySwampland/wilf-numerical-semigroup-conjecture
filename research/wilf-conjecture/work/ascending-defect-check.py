#!/usr/bin/env python3
"""Fixed verification of the conductor-dependent ascending renewal identity."""

import sys

if not __debug__:
    raise SystemExit("Assertions are required; do not run with -O.")

import hashlib
import heapq
import json
import math
from pathlib import Path
import resource
import time


resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
START_CPU = time.process_time()
PRESETS = ((4, 6, 7), (6, 8, 27), (5, 8))


def apery(generators, modulus):
    distance = [None] * modulus
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        weight, residue = heapq.heappop(queue)
        if weight != distance[residue]:
            continue
        for generator in generators:
            new_weight = weight + generator
            new_residue = new_weight % modulus
            old_weight = distance[new_residue]
            if old_weight is None or new_weight < old_weight:
                distance[new_residue] = new_weight
                heapq.heappush(queue, (new_weight, new_residue))
    assert all(value is not None for value in distance)
    return distance


def all_factorizations(generators, upper_bound):
    """Enumerate actual integer solutions; do not assume a canonical rule."""
    result = {}

    def visit(index, weight, coordinates):
        if index == len(generators):
            result.setdefault(weight, []).append(tuple(coordinates))
            return
        generator = generators[index]
        for exponent in range((upper_bound - weight) // generator + 1):
            visit(index + 1, weight + exponent * generator,
                  coordinates + [exponent])

    visit(0, 0, [])
    return result


def verify(generators):
    assert generators == tuple(sorted(set(generators)))
    assert math.gcd(*generators) == 1
    m, a = generators[0], generators[-1]
    interior = generators[1:-1]
    axes = generators[:-1]
    for index, generator in enumerate(generators):
        smaller_factors = all_factorizations(generators[:index], generator)
        assert generator not in smaller_factors

    alpha = apery(generators, m)
    c = max(alpha) - m + 1
    maximum = c + a - 1

    def member(weight):
        return weight >= 0 and weight >= alpha[weight % m]

    actual_apery = sorted(apery(generators, a))
    assert actual_apery == [w for w in range(maximum + 1)
                            if member(w) and not member(w - a)]
    assert len(actual_apery) == a and max(actual_apery) == maximum
    gaps = [w for w in range(c) if not member(w)]
    genus = len(gaps)
    assert genus == sum((alpha[r] - r) // m for r in range(m))
    assert 2 * a * genus == 2 * sum(actual_apery) - a * (a - 1)

    factors = all_factorizations(axes, maximum)
    t_factors = all_factorizations(interior, maximum + m)
    rho = {weight: min(choices) for weight, choices in t_factors.items()}
    default = {w: min(factors[w]) for w in actual_apery}
    auxiliary_weight = (1,) + interior

    def auxiliary_key(coordinates):
        return (sum(x * weight for x, weight in
                    zip(coordinates, auxiliary_weight)), coordinates)

    first = {w: min(factors[w], key=auxiliary_key) for w in actual_apery}

    def charge(generator, weight):
        return int((weight - c) % a < generator)

    def fee(weight, coordinates):
        return sum(x * charge(generator, weight)
                   for x, generator in zip(coordinates, axes))

    def count(generator, start, length):
        direct = sum(charge(generator, start + v * m)
                     for v in range(length))
        floors = sum((start + v * m - c) // a
                     - (start + v * m - c - generator) // a
                     for v in range(length))
        assert direct == floors
        if generator == m and length:
            assert direct == ((start + (length - 1) * m - c) // a
                              - (start - m - c) // a)
        return direct

    def minimum_axis_fee(start, length):
        direct = sum(v * charge(m, start + v * m)
                     for v in range(length))
        floors = ((length - 1) * ((start + (length - 1) * m - c) // a)
                  - sum((start + v * m - c) // a
                        for v in range(length - 1))) if length else 0
        assert direct == floors
        return direct

    predecessor_checks = 0
    for section in (default, first):
        for weight, coordinates in section.items():
            for index, exponent in enumerate(coordinates):
                if exponent:
                    predecessor = list(coordinates)
                    predecessor[index] -= 1
                    assert section[weight - axes[index]] == tuple(predecessor)
                    predecessor_checks += 1

    endpoints = [a + alpha[(r - a) % m] for r in range(m)]
    lengths = [(endpoints[r] - alpha[r]) // m for r in range(m)]
    assert sum(lengths) == a
    assert all(0 <= length <= a // math.gcd(m, a) for length in lengths)
    columns = []
    transitions = []
    reconstructed_first = 0
    exact_change = 0
    lower_change = 0
    budget = 0
    for residue in range(m):
        start, end, length = alpha[residue], endpoints[residue], lengths[residue]
        assert (end - start) % m == 0
        weights = list(range(start, end, m))
        assert weights == [w for w in actual_apery if w % m == residue]
        arrivals = [w for w in weights if w in rho]
        columns.append({"residue": residue, "alpha": start, "end": end,
                        "length": length, "arrivals": arrivals})
        if not length:
            continue
        assert arrivals and arrivals[0] == start
        reconstructed_first += minimum_axis_fee(start, length)
        reconstructed_first += sum(x * count(generator, start, length)
                                   for x, generator in zip(rho[start], interior))
        for weight in weights:
            last = max(t for t in arrivals if t <= weight)
            assert default[weight] == ((weight - last) // m,) + rho[last]
            assert first[weight] == ((weight - start) // m,) + rho[start]

        for previous, current in zip(arrivals, arrivals[1:]):
            h = (current - previous) // m
            delta = [x - y for x, y in zip(rho[current], rho[previous])]
            suffix_length = (end - current) // m
            assert h > 0 and suffix_length > 0
            assert sum(x * generator for x, generator in
                       zip(delta, interior)) == h * m
            charge_counts = [count(generator, current, suffix_length)
                             for generator in interior]
            m_count = count(m, current, suffix_length)
            exact = sum(x * value for x, value in zip(delta, charge_counts))
            exact -= h * m_count
            positive_length = sum(max(x, 0) for x in delta)
            negative_length = sum(max(-x, 0) for x in delta)
            p = min(generator for x, generator in zip(delta, interior) if x > 0)
            q = max((generator for x, generator in zip(delta, interior)
                     if x < 0), default=None)
            lower = positive_length * count(p, current, suffix_length) - h * m_count
            if negative_length:
                lower -= negative_length * count(q, current, suffix_length)
            assert lower <= exact
            exact_change += exact
            lower_change += lower
            budget += max(-lower, 0)
            transitions.append({"previous": previous, "current": current,
                                "h": h, "delta": delta,
                                "suffix_length": suffix_length,
                                "m_charge_count": m_count,
                                "interior_charge_counts": charge_counts,
                                "positive_length": positive_length,
                                "negative_length": negative_length,
                                "p": p, "q": q,
                                "exact_change": exact, "lower_bound": lower})

    roots = {}
    reconstructed_default = 0
    for weight in actual_apery:
        if weight not in rho:
            continue
        coordinates = rho[weight]
        assert default[weight] == (0,) + coordinates
        height = next(h for h in range(1, a // math.gcd(m, a) + 1)
                      if weight + h * m in rho or member(weight + h * m - a))
        roots[coordinates] = (weight, height)
        reconstructed_default += minimum_axis_fee(weight, height)
        reconstructed_default += sum(x * count(generator, weight, height)
                                     for x, generator in zip(coordinates, interior))
        for exponent in range(height):
            assert default[weight + exponent * m] == (exponent,) + coordinates
    assert sum(height for weight, height in roots.values()) == a
    for coordinates, (weight, height) in roots.items():
        for index, exponent in enumerate(coordinates):
            if exponent:
                predecessor = list(coordinates)
                predecessor[index] -= 1
                assert tuple(predecessor) in roots
        for smaller, (smaller_weight, smaller_height) in roots.items():
            if all(x <= y for x, y in zip(smaller, coordinates)):
                assert smaller_height >= height

    u_default = sum(fee(w, default[w]) for w in actual_apery)
    u_first = sum(fee(w, first[w]) for w in actual_apery)
    assert reconstructed_default == u_default
    assert reconstructed_first == u_first
    assert u_default - u_first == exact_change
    assert u_default - genus >= u_first - genus + lower_change
    assert u_default - genus >= u_first - genus - budget
    if u_first - genus >= budget:
        assert u_default >= genus

    return {
        "generators": generators, "m": m, "a": a, "c": c, "g": genus,
        "M": maximum, "gcd_m_a": math.gcd(m, a), "gaps": gaps,
        "u_first": u_first, "u_ascending": u_default,
        "ascending_margin": u_default - genus,
        "exact_change": exact_change, "lower_change": lower_change,
        "loss_budget": budget, "certificate_passes": u_first - genus >= budget,
        "predecessor_checks": predecessor_checks,
        "columns": columns, "transitions": transitions,
        "roots": [{"weight": weight, "rho": coordinates, "height": height}
                  for coordinates, (weight, height) in
                  sorted(roots.items(), key=lambda item: item[1][0])],
        "apery": [{"weight": w, "phase": (w - c) % a,
                   "first": first[w], "ascending": default[w],
                   "first_fee": fee(w, first[w]),
                   "ascending_fee": fee(w, default[w])} for w in actual_apery],
    }


def main():
    records = [verify(generators) for generators in PRESETS]
    assert (records[0]["u_first"], records[0]["u_ascending"], records[0]["g"]) == (7, 6, 5)
    assert records[0]["exact_change"] == -1
    assert records[1]["gcd_m_a"] > 1
    assert any(len(column["arrivals"]) >= 3 for column in records[1]["columns"])
    assert len(records[2]["roots"]) == 1 and not records[2]["transitions"]
    source = Path(__file__).resolve()
    elapsed = time.process_time() - START_CPU
    output = {
        "schema_version": 1,
        "purpose": "Three fixed examples; no parameter or order search.",
        "source_file": source.name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "cpu_seconds": round(elapsed, 6),
        "cpu_limit_seconds": 10,
        "all_assertions_passed": True,
        "records": records,
    }
    output_path = source.with_name("ascending-defect-verification.json")
    output_path.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "cpu_seconds": output["cpu_seconds"],
        "records": [{key: record[key] for key in
                     ("generators", "g", "u_first", "u_ascending",
                      "ascending_margin", "exact_change", "loss_budget",
                      "certificate_passes")} for record in records],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
