"""Target H_a > 0 at the largest primitive generator by fixed-a local moves.

The search and independent certificate verification share one CPU-time budget.
No gluing construction or independent random-semigroup scan is performed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import time
from collections import Counter
from pathlib import Path

import modular_adversary as base


def add_unit(point, i):
    return point[:i] + (point[i] + 1,) + point[i + 1:]


def normalize(a, proposed):
    ordered = list(dict.fromkeys(w for w in proposed if 1 < w < a))
    if not ordered or math.gcd(a, *ordered) != 1:
        return None
    generators = sorted([a] + ordered)
    primitive = base.minimal_generators(generators[0], generators[1:])
    if primitive[-1] != a:
        return None
    retained = [w for w in ordered if w in primitive]
    # The earlier gluing grids had a common factor in the other generators.
    # This search deliberately requires the remaining generators to have gcd 1.
    if not 3 <= len(retained) <= 12 or math.gcd(*retained) != 1:
        return None
    return retained


def fresh(rng, restart):
    moduli = [47, 83, 127, 191, 283, 431, 641, 947]
    a = moduli[restart % len(moduli)]
    d = [3, 4, 5, 6, 8, 10][(restart // len(moduli)) % 6]
    while True:
        weights = sorted(rng.sample(range(a // 2 + 1, a), d))
        retained = normalize(a, weights)
        if retained is not None:
            return a, retained


def mutate(a, weights, rng):
    weights = list(weights)
    i = rng.randrange(len(weights))
    action = rng.randrange(14)
    if action < 4:
        weights[i] += rng.choice([-3, -2, -1, 1, 2, 3])
        name = "small_weight_move"
    elif action < 7:
        weights[i] += rng.choice([-1, 1]) * rng.randint(1, max(2, a // 12))
        name = "medium_weight_move"
    elif action == 7:
        weights[i] = rng.randrange(max(2, a // 5), a)
        name = "replace_weight"
    elif action == 8:
        weights.append(rng.randrange(max(2, a // 4), a))
        name = "add_weight"
    elif action == 9:
        weights.pop(i)
        name = "remove_weight"
    elif action < 12:
        j = rng.randrange(len(weights))
        weights[i], weights[j] = weights[j], weights[i]
        name = "coordinate_swap"
    elif action == 12:
        weights.sort()
        name = "ascending_order"
    else:
        weights.reverse()
        name = "reverse_order"
    return normalize(a, weights), name


def fast_measure(a, weights):
    B = base.representative(a, weights, weights)
    values = {p: sum(x * w for x, w in zip(p, weights)) for p in B}
    M = max(values.values())
    g = sum(value // a for value in values.values())
    U = sum(x for p, value in values.items() for x, w in zip(p, weights)
            if x and (M - value) % a >= a - w)
    c = M - a + 1
    n = c - g
    return {"a": a, "weights": list(weights), "H": g - U, "g": g,
            "U": U, "M": M, "c": c, "n": n,
            "W": (len(weights) + 1) * n - c,
            "max_degree": max(map(sum, B)), "B": B}


def compact(row):
    return {key: value for key, value in row.items() if key != "B"}


def independent_membership(generators, bound):
    member = [False] * (bound + 1)
    member[0] = True
    for n in range(1, bound + 1):
        member[n] = any(member[n - w] for w in generators if w <= n)
    return member


def independent_lex(A, weights):
    d = len(weights)
    chosen = {0: (0,) * d}
    for value in sorted(set(A) - {0}):
        candidates = [add_unit(chosen[value - w], i)
                      for i, w in enumerate(weights) if value - w in chosen]
        assert candidates
        chosen[value] = min(candidates)
    return {p: value for value, p in chosen.items()}


def independent_order(a, weights, A, genus, conductor, include_points=False):
    values = independent_lex(A, weights)
    B = set(values)
    d, M = len(weights), max(A)
    assert len(B) == a and len({v % a for v in values.values()}) == a
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    assert all(p[:i] + (x - 1,) + p[i + 1:] in B
               for p in B for i, x in enumerate(p) if x)
    b = {p: sum(p[i] + 1 for i in range(d) if add_unit(p, i) not in B) for p in B}
    assert sum(b.values()) == d * a
    R = sum(b[p] * ((M - values[p]) % a) for p in B)
    K = sum(b[p] * ((M - values[p]) // a) for p in B)
    D = sum(b[p] * (M - values[p]) for p in B)
    Q = (d - 1) * a * (a - 1) // 2
    U = sum(x for p in B for x, w in zip(p, weights)
            if x and (M - values[p]) % a >= a - w)
    W = (d + 1) * (conductor - genus) - conductor
    assert (Q - R) % a == 0
    H = (Q - R) // a
    assert H == genus - U and W == K - H and D == R + a * K
    assert D == d * a * M - (d + 1) * sum(values.values())
    # A separate scan over every coordinate fiber avoids the boundary formula.
    direct_R = 0
    for p in B:
        for i in range(d):
            top = p
            while add_unit(top, i) in B:
                top = add_unit(top, i)
            direct_R += (M - values[top]) % a
    assert direct_R == R
    result = {"weights": list(weights), "M": M, "c": conductor, "g": genus,
              "n": conductor - genus, "e": d + 1, "R": R, "Q": Q,
              "K": K, "H": H, "U": U, "W": W,
              "max_degree": max(map(sum, B))}
    if include_points:
        result["point_data"] = [{"p": p, "value": values[p], "b": b[p],
                                  "remainder": (M - values[p]) % a}
                                 for p in sorted(B)]
        result["B"] = sorted(B)
    return result


def verify(row):
    a, weights, M = row["a"], row["weights"], row["M"]
    generators = sorted([a] + weights)
    assert generators[-1] == a and len(generators) == len(set(generators))
    assert math.gcd(*generators) == math.gcd(*weights) == 1
    small = independent_membership(generators, a)
    assert all(not any(small[j] and small[w - j] for j in range(1, w))
               for w in generators)
    bound = M + a
    member = independent_membership(generators, bound)
    gaps = [n for n in range(bound + 1) if not member[n]]
    genus, conductor = len(gaps), max(gaps) + 1
    assert all(member[conductor:])
    A = [n for n in range(bound + 1) if member[n] and (n < a or not member[n - a])]
    assert len(A) == a and max(A) == M
    assert (genus, conductor) == (row["g"], row["c"])
    original = independent_order(a, weights, A, genus, conductor, include_points=True)
    assert {tuple(p) for p in original["B"]} == row["B"]
    assert all(original[key] == row[key] for key in ["H", "U", "g", "c", "W", "M"])
    orders = []
    tested = set()
    for name, order in [("ascending", sorted(weights)), ("descending", sorted(weights, reverse=True)),
                        ("search_order", weights)]:
        key = tuple(order)
        if key in tested:
            orders.append({"order": name, "same_as_previous_weights": order})
            continue
        tested.add(key)
        measured = original if order == weights else independent_order(a, order, A, genus, conductor)
        orders.append({"order": name, **{k: v for k, v in measured.items() if k not in ["B", "point_data"]}})
    return {"generators": generators, "largest_generator": a,
            "primitive_check": "independent integer membership and all positive splits through a",
            "membership_bound": bound, "apery_by_residue": sorted(A, key=lambda n: n % a),
            "certificate": original, "coordinate_order_check": orders,
            "all_membership_apery_lex_fiber_and_identity_checks_passed": True}


def run(args):
    start, wall = time.process_time(), time.monotonic()
    rng = random.Random(args.seed)
    attempts = evaluations = accepted = rejected = degree_two = 0
    action_count, dimension_count, modulus_count = Counter(), Counter(), Counter()
    current = best = last_proposal = None
    restart = -1
    trace = []
    found = False
    a, weights = None, None
    while time.process_time() - start < args.search_seconds:
        if evaluations // args.restart_interval != restart:
            restart = evaluations // args.restart_interval
            a, weights = fresh(rng, restart)
            current = None
        attempts += 1
        proposal, action = mutate(a, weights, rng)
        action_count[action] += 1
        if proposal is None:
            rejected += 1
            continue
        row = fast_measure(a, proposal)
        evaluations += 1
        dimension_count[len(proposal)] += 1
        modulus_count[a] += 1
        last_proposal = row
        if best is None or (row["H"], row["W"], row["max_degree"]) > (best["H"], best["W"], best["max_degree"]):
            best = row
            trace.append({"evaluation": evaluations, "cpu_seconds": round(time.process_time() - start, 6), **compact(row)})
            if len(trace) < 20 or row["H"] > 0:
                print(json.dumps({"improvement": trace[-1]}), flush=True)
        if row["H"] > 0:
            found = True
            break
        if row["max_degree"] < 3:
            degree_two += 1
            continue
        temperature = max(0.75, a / 100) * (0.15 + 1 - (evaluations % args.restart_interval) / args.restart_interval)
        if current is None or row["H"] >= current["H"] or rng.random() < math.exp(min(0, (row["H"] - current["H"]) / temperature)):
            current, weights = row, proposal
            accepted += 1
    search_cpu = time.process_time() - start
    checked = verify(best)
    positive_orders = [row for row in checked["coordinate_order_check"] if row.get("H", 0) > 0]
    report = {"seed": args.seed, "search_seconds_limit": args.search_seconds,
              "total_cpu_limit_seconds": args.total_seconds, "restart_interval": args.restart_interval,
              "scope": "fixed-largest-generator local moves; other generators have gcd 1; order mutations included",
              "counting_unit": "canonical evaluations, including repeated semigroups and coordinate orders",
              "attempts": attempts, "evaluations": evaluations, "accepted": accepted,
              "invalid_proposals": rejected, "degree_below_three_excluded_from_walk": degree_two,
              "action_proposal_count": dict(action_count), "dimension_evaluation_count": dict(dimension_count),
              "largest_generator_evaluation_count": dict(modulus_count),
              "search_cpu_seconds": round(search_cpu, 6), "search_found_H_positive": found,
              "H_positive_found_including_order_verification": bool(positive_orders),
              "stop_reason": "positive_H" if found else "search_cpu_limit",
              "complete_stop_state": {"restart_index": restart, "a": a, "weights_in_coordinate_order": weights,
                                      "current_measure": compact(current) if current else None,
                                      "last_proposal": compact(last_proposal) if last_proposal else None,
                                      "random_state": rng.getstate()},
              "best_search_measure": compact(best), "verification": checked, "improvement_trace": trace,
              "process_seconds_including_verification": round(time.process_time() - start, 6),
              "wall_seconds": round(time.monotonic() - wall, 6),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "helper_sha256": hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()}
    assert report["process_seconds_including_verification"] < args.total_seconds
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k not in ["verification", "improvement_trace", "complete_stop_state"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=202609061010)
    parser.add_argument("--search-seconds", type=float, default=26)
    parser.add_argument("--total-seconds", type=float, default=30)
    parser.add_argument("--restart-interval", type=int, default=128)
    parser.add_argument("--output", default=str(Path(__file__).with_suffix(".json")))
    args = parser.parse_args()
    if not 0 < args.search_seconds < args.total_seconds <= 30:
        parser.error("require 0 < search-seconds < total-seconds <= 30")
    run(args)
