#!/usr/bin/env python3
"""Two predeclared endpoint checks for the constant initial-flux family."""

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


resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
START_CPU = time.process_time()
PRESETS = (5, 10)


def apery(generators, modulus):
    distance = [None] * modulus
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        weight, residue = heapq.heappop(queue)
        if distance[residue] != weight:
            continue
        for generator in generators:
            successor = weight + generator
            target = successor % modulus
            if distance[target] is None or successor < distance[target]:
                distance[target] = successor
                heapq.heappush(queue, (successor, target))
    assert all(value is not None for value in distance)
    return distance


def factorizations(generators, upper_bound):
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


def verify(m):
    generators = (m, m + 1) + tuple(2 * m + r for r in range(3, m))
    assert math.gcd(*generators) == 1
    e, q = len(generators), generators[-1]
    alpha = apery(generators, m)
    c = max(alpha) - m + 1
    maximum = c + q - 1
    solutions = factorizations(generators, maximum)
    normal = {weight: min(choices) for weight, choices in solutions.items()}
    for index, generator in enumerate(generators):
        unit = tuple(int(j == index) for j in range(e))
        assert solutions[generator] == [unit]

    def member(weight):
        return weight >= 0 and weight >= alpha[weight % m]

    assert sorted(normal) == [w for w in range(maximum + 1) if member(w)]
    low = [w for w in range(c) if member(w)]
    gaps = [w for w in range(c) if not member(w)]
    genus = len(gaps)
    n = len(low)
    assert c == 2 * m and low == [0, m, m + 1]
    assert e == m - 1 and genus == 2 * m - 3
    assert alpha == [0, m + 1, 2 * m + 2] + [2 * m + r for r in range(3, m)]
    assert genus == sum((alpha[r] - r) // m for r in range(m))
    predecessor_checks = 0
    for weight, coordinates in normal.items():
        for index, exponent in enumerate(coordinates):
            if exponent:
                predecessor = list(coordinates)
                predecessor[index] -= 1
                assert normal[weight - generators[index]] == tuple(predecessor)
                predecessor_checks += 1

    successors = []
    diversion = 0
    for weight in low:
        for index, generator in enumerate(generators):
            proposed = list(normal[weight])
            proposed[index] += 1
            canonical = normal[weight + generator]
            missing = tuple(proposed) != canonical
            assert missing == (weight == m and index >= 2)
            capacity = normal[weight][index] + 1 if missing else 0
            diversion += capacity
            successors.append({
                "source_weight": weight, "direction": generator,
                "proposed": proposed, "canonical": canonical,
                "diverted": missing, "diverted_capacity": capacity,
            })

    axis_flux = [sum(normal[c + v][index] for v in range(generator))
                 for index, generator in enumerate(generators)]
    flux = sum(axis_flux)
    mu = flux + c - 2 * genus
    wilf = e * n - c
    assert flux == e * n - diversion
    assert (diversion, wilf, flux, mu) == (m - 3, m - 3, 2 * m, 6)
    actual_apery = sorted(apery(generators, q))
    assert max(actual_apery) == maximum
    assert actual_apery == sorted(w for w in normal if not member(w - q))
    assert all(all(coordinates[-1] == 0 for coordinates in solutions[w])
               for w in actual_apery)

    def apery_fee(weight):
        return sum(normal[weight][index] * int((weight - c) % q < generator)
                   for index, generator in enumerate(generators[:-1]))

    u_ascending = sum(apery_fee(w) for w in actual_apery)
    extras = []
    for low_weight in low:
        weight = q + low_weight
        cost = sum(normal[weight][index] * int(weight < c + generator)
                   for index, generator in enumerate(generators))
        assert cost == 1
        extras.append({"low_weight": low_weight, "weight": weight,
                       "canonical": normal[weight], "fee": cost})
    expected_extras = []
    for coins in ((q,), (m + 1, 3 * m - 2), (m + 1, q)):
        coordinates = [0] * e
        for coin in coins:
            coordinates[generators.index(coin)] += 1
        expected_extras.append(tuple(coordinates))
    assert [tuple(item["canonical"]) for item in extras] == expected_extras
    assert sum(item["fee"] for item in extras) == 3
    assert flux == u_ascending + 3
    assert u_ascending == genus
    assert mu == (u_ascending - genus) + n + 3

    suffix_windows = []
    suffix_bound = 0
    previous_generator = 0
    for index, generator in enumerate(generators):
        suffix_values = factorizations(generators[index:], maximum)
        members = [w for w in range(c + previous_generator, c + generator)
                   if w in suffix_values]
        forced = sum((weight + q - 1) // q for weight in members)
        suffix_bound += forced
        suffix_windows.append({"first_generator": generator,
                               "start": c + previous_generator,
                               "end": c + generator,
                               "members": members, "forced_lower_bound": forced})
        previous_generator = generator
    double_gaps = [gap for gap in gaps if not member(c - 1 - gap)]
    assert len(double_gaps) == 2 * genus - c
    assert suffix_bound == m and suffix_bound <= flux
    assert mu == flux - len(double_gaps)
    return {
        "m": m, "generators": generators, "e": e, "q": q, "c": c, "g": genus,
        "low_elements": low, "N": n, "gaps": gaps, "double_gaps": double_gaps,
        "K": diversion, "W": wilf, "axis_flux": axis_flux, "A_c": flux, "mu": mu,
        "u_q_ascending": u_ascending, "extra_fee": 3,
        "suffix_bound": suffix_bound,
        "suffix_certificate_passes": suffix_bound >= len(double_gaps),
        "predecessor_checks": predecessor_checks, "successors": successors,
        "extras": extras, "suffix_windows": suffix_windows,
        "apery_q": [{"weight": w, "canonical": normal[w], "fee": apery_fee(w)}
                    for w in actual_apery],
    }


def main():
    records = [verify(m) for m in PRESETS]
    assert records[0]["suffix_certificate_passes"]
    assert not records[1]["suffix_certificate_passes"]
    assert records[1]["K"] > 2 * records[1]["N"]
    source = Path(__file__).resolve()
    elapsed = time.process_time() - START_CPU
    output = {
        "schema_version": 1,
        "purpose": "Only m=5 and m=10; no parameter or order search.",
        "source_file": source.name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "cpu_seconds": round(elapsed, 6), "cpu_limit_seconds": 2,
        "all_assertions_passed": True, "records": records,
    }
    source.with_name("initial-flux-verification.json").write_text(
        json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "cpu_seconds": output["cpu_seconds"],
        "records": [{key: record[key] for key in
                     ("m", "e", "c", "g", "K", "W", "A_c", "mu",
                      "u_q_ascending", "extra_fee", "suffix_bound",
                      "suffix_certificate_passes")} for record in records],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
