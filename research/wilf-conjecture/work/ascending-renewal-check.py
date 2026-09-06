#!/usr/bin/env python3
"""Three fixed checks of ascending flux and complete renewal compensation."""

import sys

if not __debug__:
    raise SystemExit("Assertions are required; do not run with -O.")

import hashlib
import heapq
import itertools
import json
import math
from pathlib import Path
import resource
import time


resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
START_CPU = time.process_time()
MIXED_PRESET = (7, 8, 11, 13)
GLUING_PRESETS = (((7, 10, 12), 38), ((5, 6, 9), 23))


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


def invariants(generators):
    assert generators == tuple(sorted(set(generators)))
    assert math.gcd(*generators) == 1
    for index, generator in enumerate(generators):
        assert generator not in factorizations(generators[:index], generator)
    m = generators[0]
    alpha = apery(generators, m)
    conductor = max(alpha) - m + 1
    genus = sum((alpha[r] - r) // m for r in range(m))
    return alpha, conductor, genus


def analyze_target(generators):
    alpha, c, genus = invariants(generators)
    m, a = generators[0], generators[-1]
    axes, interior = generators[:-1], generators[1:-1]
    maximum = c + a - 1

    def member(weight):
        return weight >= 0 and weight >= alpha[weight % m]

    actual_apery = sorted(apery(generators, a))
    assert max(actual_apery) == maximum
    assert actual_apery == [w for w in range(maximum + 1)
                            if member(w) and not member(w - a)]
    assert genus == sum(not member(w) for w in range(c))
    assert 2 * a * genus == 2 * sum(actual_apery) - a * (a - 1)
    solutions = factorizations(axes, maximum)
    rho = {weight: min(choices) for weight, choices in
           factorizations(interior, maximum + m).items()}
    normal = {w: min(solutions[w]) for w in actual_apery}
    auxiliary_weights = (1,) + interior

    def auxiliary_key(coordinates):
        return (sum(x * weight for x, weight in
                    zip(coordinates, auxiliary_weights)), coordinates)

    first = {w: min(solutions[w], key=auxiliary_key) for w in actual_apery}

    def charge(generator, weight):
        return int((weight - c) % a < generator)

    def fee(weight, coordinates):
        return sum(x * charge(generator, weight)
                   for x, generator in zip(coordinates, axes))

    predecessor_checks = 0
    for section in (normal, first):
        for weight, coordinates in section.items():
            for index, exponent in enumerate(coordinates):
                if exponent:
                    predecessor = list(coordinates)
                    predecessor[index] -= 1
                    assert section[weight - axes[index]] == tuple(predecessor)
                    predecessor_checks += 1

    columns = []
    transitions = []
    total_change = 0
    total_lower = 0
    loss_budget = 0
    for residue in range(m):
        start = alpha[residue]
        end = a + alpha[(residue - a) % m]
        weights = list(range(start, end, m))
        assert weights == [w for w in actual_apery if w % m == residue]
        arrivals = [w for w in weights if w in rho]
        columns.append({"residue": residue, "alpha": start, "end": end,
                        "arrivals": arrivals})
        if not weights:
            continue
        assert arrivals[0] == start
        for weight in weights:
            last = max(t for t in arrivals if t <= weight)
            assert normal[weight] == ((weight - last) // m,) + rho[last]
            assert first[weight] == ((weight - start) // m,) + rho[start]
        for previous, current in zip(arrivals, arrivals[1:]):
            h = (current - previous) // m
            delta = [x - y for x, y in zip(rho[current], rho[previous])]
            suffix = list(range(current, end, m))
            assert h > 0 and suffix
            assert sum(x * generator for x, generator in
                       zip(delta, interior)) == h * m

            def count(generator):
                return sum(charge(generator, weight) for weight in suffix)

            exact = sum(x * count(generator) for x, generator in
                        zip(delta, interior)) - h * count(m)
            positive = sum(max(x, 0) for x in delta)
            negative = sum(max(-x, 0) for x in delta)
            p = min(generator for x, generator in zip(delta, interior) if x > 0)
            q = max((generator for x, generator in zip(delta, interior)
                     if x < 0), default=None)
            lower = positive * count(p) - h * count(m)
            if negative:
                lower -= negative * count(q)
            assert lower <= exact
            total_change += exact
            total_lower += lower
            loss_budget += max(-lower, 0)
            transitions.append({"previous": previous, "current": current,
                                "h": h, "delta": delta, "suffix": suffix,
                                "exact_change": exact, "lower_bound": lower})

    u_ascending = sum(fee(w, normal[w]) for w in actual_apery)
    u_first = sum(fee(w, first[w]) for w in actual_apery)
    assert u_ascending - u_first == total_change
    assert total_change >= total_lower >= -loss_budget
    public = {
        "generators": generators, "m": m, "a": a, "c": c, "g": genus,
        "M": maximum, "u_first": u_first, "u_ascending": u_ascending,
        "ascending_margin": u_ascending - genus,
        "total_change": total_change, "total_lower": total_lower,
        "loss_budget": loss_budget, "predecessor_checks": predecessor_checks,
        "columns": columns, "transitions": transitions,
        "apery": [{"weight": w, "first": first[w], "ascending": normal[w],
                   "first_fee": fee(w, first[w]),
                   "ascending_fee": fee(w, normal[w])} for w in actual_apery],
    }
    return public, normal, actual_apery


def analyze_gluing(h_generators, b):
    _, c, genus = invariants(h_generators)
    q = h_generators[-1]
    gcd_chain = [math.gcd(*h_generators[i:]) for i in range(len(h_generators))]
    radices = [gcd_chain[i + 1] // gcd_chain[i]
               for i in range(len(h_generators) - 1)]
    box = list(itertools.product(*(range(radix) for radix in radices)))
    assert len(box) == q
    box_weight = {coordinates: sum(x * generator for x, generator in
                                  zip(coordinates, h_generators[:-1]))
                  for coordinates in box}
    beta = {weight % q: coordinates for coordinates, weight in box_weight.items()}
    assert len(beta) == q
    d_weight = sum((radix - 1) * generator for radix, generator in
                   zip(radices, h_generators[:-1]))
    c_star = d_weight - q + 1
    assert c <= c_star
    assert b >= max(c + q, c_star - c)
    a = 2 * b + 1
    target_generators = tuple(2 * generator for generator in h_generators) + (a,)
    target, target_normal, target_apery = analyze_target(target_generators)
    assert target["c"] == 2 * (c + b)
    assert target["g"] == 2 * genus + b
    h_apery = sorted(apery(h_generators, a))
    assert target_apery == [2 * weight for weight in h_apery]

    upper_bound = max(max(h_apery), c_star + 2 * q - 2, c + b + q - 1)
    solutions = factorizations(h_generators, upper_bound)
    normal = {weight: min(choices) for weight, choices in solutions.items()}
    for weight in range(c_star, upper_bound + 1):
        prefix = beta[weight % q]
        predicted = prefix + ((weight - box_weight[prefix]) // q,)
        assert normal[weight] == predicted
    for weight in h_apery:
        assert target_normal[2 * weight] == normal[weight]

    for i, generator in enumerate(h_generators[:-1]):
        radix = radices[i]
        for residue in range(q):
            assert beta[(residue + generator) % q][i] == (beta[residue][i] + 1) % radix

    def flux(start):
        return sum(normal[start + offset][i]
                   for i, generator in enumerate(h_generators)
                   for offset in range(generator))

    kappa = [None] * q
    for start in range(c_star, c_star + q):
        deviation = flux(start) - start
        assert 0 <= deviation <= q - 1
        kappa[start % q] = deviation
    assert 2 * sum(kappa) == q * (q - 1)
    if len(h_generators) >= 2 and math.gcd(h_generators[-2], q) == 1:
        assert sorted(kappa) == list(range(q))

    first_flux, second_flux = flux(c), flux(c + b)
    mu = first_flux + c - 2 * genus
    assert second_flux == c + b + kappa[(c + b) % q]
    assert target["u_ascending"] == first_flux + second_flux
    assert target["ascending_margin"] == mu + kappa[(c + b) % q]
    assert target["total_change"] >= target["g"] - target["u_first"] + mu
    for i, generator in enumerate(h_generators):
        charged = []
        for weight in h_apery:
            phase = (weight - c) % a
            actual = (2 * weight - target["c"]) % a < 2 * generator
            split = (0 <= phase < generator or b <= phase < b + generator)
            assert actual == split
            if actual:
                charged.append(weight)
        expected = list(range(c, c + generator)) + list(range(c + b, c + b + generator))
        assert charged == expected

    return {
        "h_generators": h_generators, "c_h": c, "g_h": genus,
        "q": q, "b": b, "a": a, "gcd_chain": gcd_chain,
        "radices": radices, "D": d_weight, "C_star": c_star,
        "stable_kappa_by_residue": kappa,
        "initial_flux": first_flux, "second_flux": second_flux, "mu_h": mu,
        "phase": (c + b) % q, "phase_kappa": kappa[(c + b) % q],
        "target": target,
    }


def main():
    mixed, _, _ = analyze_target(MIXED_PRESET)
    assert (mixed["c"], mixed["g"], mixed["u_first"], mixed["u_ascending"]) == (18, 10, 14, 13)
    assert [(item["delta"], item["exact_change"]) for item in mixed["transitions"]] == [([-1, 2], -1), ([-1, 2], 0)]
    gluings = [analyze_gluing(generators, b) for generators, b in GLUING_PRESETS]
    assert (gluings[0]["c_h"], gluings[0]["g_h"], gluings[0]["C_star"]) == (26, 15, 46)
    assert (gluings[1]["c_h"], gluings[1]["g_h"], gluings[1]["C_star"]) == (14, 7, 14)
    assert 2 * gluings[1]["g_h"] == gluings[1]["c_h"]
    assert gluings[1]["target"]["ascending_margin"] >= 1
    source = Path(__file__).resolve()
    elapsed = time.process_time() - START_CPU
    output = {
        "schema_version": 1,
        "purpose": "Three predeclared targets; one full tail period per fixed H; no parameter or order search.",
        "source_file": source.name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "cpu_seconds": round(elapsed, 6), "cpu_limit_seconds": 10,
        "all_assertions_passed": True, "mixed_example": mixed, "gluing_examples": gluings,
    }
    source.with_name("ascending-renewal-verification.json").write_text(
        json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "cpu_seconds": output["cpu_seconds"],
        "mixed": {key: mixed[key] for key in
                  ("generators", "g", "u_first", "u_ascending", "total_change", "loss_budget")},
        "gluings": [{key: record[key] for key in
                     ("h_generators", "b", "initial_flux", "second_flux", "mu_h", "phase_kappa")}
                    | {key: record["target"][key] for key in
                       ("generators", "g", "u_first", "u_ascending", "ascending_margin", "total_change", "loss_budget")}
                    for record in gluings],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
