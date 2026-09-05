"""Bounded search for an integer-rounded sorting-certificate failure.

All certificate arithmetic is exact. Floating point is used only to select
search proposals. Only standard-library modules and frozen local helpers are
used. The two search phases share one process-time budget.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import runpy
import time
from collections import Counter
from pathlib import Path

import modular_adversary as base

HELPER = runpy.run_path(str(Path(__file__).with_name("sorting-adversary.py")))
shape_data = HELPER["shape_data"]
certificate = HELPER["certificate"]


def normalize(state, mode):
    m, u, q = state
    if mode == "dense":
        result = HELPER["canonical_state"](m, u, q)
        if result is None:
            return None
        return result
    least = {}
    for r, k in zip(u, q):
        r %= m
        if not r:
            continue
        w = m * max(1, min(12, k)) + r
        if r not in least or w < least[r]:
            least[r] = w
    if len(least) < 3 or math.gcd(m, *least) != 1:
        return None
    minimal = set(base.minimal_generators(m, list(least.values())))
    pairs = [(r, w) for r, w in least.items() if w in minimal]
    if len(pairs) < 3:
        return None
    return m, [r for r, w in pairs], [(w - r) // m for r, w in pairs], [w for r, w in pairs]


def fresh(rng, mode, restart):
    if mode == "dense":
        d = 3 + restart % 7
        simplex = math.comb(d + 3, 3)
        m = rng.randint(max(d + 3, math.ceil(0.65 * simplex)), min(300, math.floor(0.95 * simplex)))
        return m, rng.sample(range(1, m), d), [rng.choice([0, 0, 1, 2]) for _ in range(d)]
    seeds = [(19, [1, 3, 12, 14, 15]), (13, [1, 3, 9]), (21, [1, 4, 14, 16])]
    if restart % 4 < 3:
        m, u = seeds[restart % 4]
        u = list(u)
        rng.shuffle(u)
        return m, u, [rng.randint(1, 6) for _ in u]
    d = rng.randint(3, 8)
    m = rng.randint(3 * d, min(180, math.comb(d + 3, 3)))
    return m, rng.sample(range(1, m), d), [rng.randint(1, 8) for _ in range(d)]


def mutate(state, rng, mode):
    m, u, q = state
    u, q = list(u), list(q)
    action = rng.randrange(12)
    i = rng.randrange(len(u))
    if action < (6 if mode == "dense" else 3):
        u[i] = rng.randrange(1, m) if action % 2 else (u[i] + rng.choice([-3, -2, -1, 1, 2, 3])) % m
    elif action < 9:
        q[i] = max(0 if mode == "dense" else 1, min(8 if mode == "dense" else 12, q[i] + rng.choice([-2, -1, 1, 2])))
    elif action == 9:
        j = rng.randrange(len(u))
        u[i], u[j] = u[j], u[i]
        q[i], q[j] = q[j], q[i]
    elif action == 10:
        m = max(len(u) + 4, min(300, m + rng.choice([-2, -1, 1, 2])))
        u = [r % m for r in u]
    else:
        q = [rng.randint(0, 2) if mode == "dense" else rng.randint(1, 6) for _ in q]
    return m, u, q


def verify(saved, mode):
    m, u, weights = [saved[k] for k in ["m", "u", "weights"]]
    B = {tuple(x) for x in saved["B"]}
    assert math.gcd(m, *weights) == 1 and all(w > m for w in weights)
    assert all(w % m == r for w, r in zip(weights, u))
    if mode == "dense":
        assert max(weights) < 2 * min(weights) and len(set(u)) == len(u)
        primitive_method = "distinct residues and narrow cost interval"
    else:
        assert base.minimal_generators(m, list(weights)) == sorted([m] + weights)
        primitive_method = "exact bounded additive-closure bitset"
    base.verify(B, m, u)
    assert max(map(sum, B)) >= 3
    d = len(u)
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    by_residue = {base.residue(x, u, m): x for x in B}
    distance = {r: sum(a * w for a, w in zip(x, weights)) for r, x in by_residue.items()}
    assert distance[0] == 0
    for r, x in by_residue.items():
        for i, w in enumerate(weights):
            s = (r + u[i]) % m
            assert distance[s] <= distance[r] + w
            if distance[s] == distance[r] + w:
                y = x[:i] + (x[i] + 1,) + x[i + 1:]
                assert by_residue[s] <= y
    boundary = {}
    C = 0
    for row in saved["point_data"]:
        x = tuple(row["x"])
        h = max(sum(y) - sum(x) for y in B if all(a >= b for a, b in zip(y, x)))
        b = sum(x[i] + 1 for i in range(d) if x[:i] + (x[i] + 1,) + x[i + 1:] not in B)
        assert (b, h) == (row["b"], row["h"])
        boundary[x] = b
        C += b * h
    Rsort = sum(i * b for i, b in enumerate(sorted(boundary.values(), reverse=True)))
    Q = (d - 1) * m * (m - 1) // 2
    assert C == saved["C"] and Rsort == saved["R_sort"] and Q == saved["Q"]
    assert C - (Q - Rsort) // m == saved["rounded_margin"]
    residue = saved["residue_check"]
    for r in range(m):
        R = sum(b * ((r - base.residue(x, u, m)) % m) for x, b in boundary.items())
        assert R == residue["R"][r] and (Q - R) // m == residue["H"][r]
    actual = residue["actual_r"]
    assert base.direct_objective(B, m, u, actual) == residue["R"][actual]
    assert residue["Wilf_slack"] == residue["K"] - residue["H"][actual]
    return {"primitive_method": primitive_method, "Bellman_and_lex_edges": d * m, "all_residue_targets_checked": m, "max_degree": max(map(sum, B)), "rounded_margin": saved["rounded_margin"], "minimum_C_minus_H": min(residue["C_minus_H"]), "actual_C_minus_H": residue["actual_C_minus_H"], "Wilf_slack": residue["Wilf_slack"]}


def run(args):
    start = time.process_time()
    wall = time.monotonic()
    rng = random.Random(args.seed)
    batches = []
    failure = False
    for mode in ["dense", "chamber"]:
        phase_start = time.process_time()
        count = attempts = accepted = eligible = 0
        dimensions, degrees = Counter(), Counter()
        current = best = None
        trace = []
        restart = -1
        while time.process_time() - phase_start < args.phase_seconds and time.process_time() - start < args.total_seconds:
            attempts += 1
            if count // 160 != restart:
                restart = count // 160
                state, current = fresh(rng, mode, restart), None
            proposal = normalize(mutate(state, rng, mode), mode)
            if proposal is None:
                continue
            m, u, q, weights = proposal
            shape = shape_data(m, u, weights)
            count += 1
            dimensions[len(u)] += 1
            degree = max(shape["degree_histogram"])
            degrees[degree] += 1
            if degree < 3:
                continue
            eligible += 1
            score = shape["rounded_margin"] / m
            if best is None or (score, shape["sorting_margin"] / m) < (best["rounded_margin"] / best["m"], best["sorting_margin"] / best["m"]):
                best = shape
                row = {k: shape[k] for k in ["m", "d", "C", "R_sort", "Q", "sorting_margin", "rounded_margin", "degree_histogram"]}
                trace.append({"case": count, "best": row})
                print(json.dumps({"mode": mode, **trace[-1]}), flush=True)
            if shape["rounded_margin"] < 0:
                failure = True
                break
            temperature = 0.08 * (0.15 + 1 - (count % 160) / 160)
            if current is None or score <= current or rng.random() < math.exp(min(0, (current - score) / temperature)):
                current, state = score, (m, u, q)
                accepted += 1
        phase_elapsed = time.process_time() - phase_start
        saved = certificate(best) if best else None
        checked = verify(saved, mode) if saved else None
        batch = {"mode": mode, "attempts": attempts, "canonical_states": count, "degree_at_least_three_states": eligible, "accepted": accepted, "dimension_counts": dict(dimensions), "maximum_degree_counts": dict(degrees), "search_process_seconds": round(phase_elapsed, 6), "rounded_failure_found": failure, "certificate": saved, "verification": checked, "trace": trace}
        batches.append(batch)
        print(json.dumps({k: v for k, v in batch.items() if k not in ["certificate", "trace"]}), flush=True)
        if failure:
            break
    report = {"seed": args.seed, "phase_seconds_limit": args.phase_seconds, "total_search_process_seconds_limit": args.total_seconds, "process_seconds_including_verification": round(time.process_time() - start, 6), "wall_seconds": round(time.monotonic() - wall, 6), "target": "max_degree >= 3 and R_sort + m * (C + 1) <= Q", "rounded_failure_found": failure, "batches": batches}
    assert report["process_seconds_including_verification"] < 60
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "batches"}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=2026090607)
    parser.add_argument("--phase-seconds", type=float, default=24)
    parser.add_argument("--total-seconds", type=float, default=52)
    parser.add_argument("--output", default=str(Path(__file__).with_suffix(".json")))
    run(parser.parse_args())
