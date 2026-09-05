"""Target the sorted endpoint certificate on genuine near-equal-cost Apéry sets.

Only the Python standard library is required. Every arithmetic certificate is
exact; floating point is confined to the simulated-annealing search heuristic.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import time
from collections import Counter
from pathlib import Path

import modular_adversary as base


def canonical_state(m, residues, offsets):
    """Remove all redundant generators in the specified narrow cost interval."""
    common = 100 * m * m
    least = {}
    for residue, offset in zip(residues, offsets):
        residue %= m
        if residue == 0:
            continue
        w = common + max(0, min(8, offset)) * m + residue
        if residue not in least or w < least[residue]:
            least[residue] = w
    u = list(least)
    weights = list(least.values())
    if len(u) < 3 or math.gcd(m, *u) != 1:
        return None
    assert min(weights) > m and max(weights) < 2 * min(weights)
    assert len(set(w % m for w in weights)) == len(weights)
    # Two non-m generators already exceed every generator. A representation
    # with one such generator and copies of m would require a duplicate residue.
    return m, u, [(w - common - r) // m for w, r in zip(weights, u)], weights


def shape_data(m, u, weights):
    d = len(u)
    B = base.representative(m, u, weights)
    base.verify(B, m, u)
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    order = sorted(B, key=lambda x: (-sum(x), x))
    height, boundary, children = {}, {}, {}
    for x in order:
        successors = []
        mass = 0
        for i in range(d):
            child = x[:i] + (x[i] + 1,) + x[i + 1 :]
            if child in B:
                successors.append((i, child))
            else:
                mass += x[i] + 1
        children[x] = successors
        height[x] = max((height[y] + 1 for _, y in successors), default=0)
        boundary[x] = mass
    C = sum(boundary[x] * height[x] for x in B)
    mass = sorted(boundary.values(), reverse=True)
    R_sort = sum(i * b for i, b in enumerate(mass))
    Q = (d - 1) * m * (m - 1) // 2
    assert sum(mass) == d * m and max(mass) <= m
    margin = R_sort + m * C - Q
    sorted_H_bound = (Q - R_sort) // m
    return {"m": m, "d": d, "u": u, "weights": weights, "B": B, "order": order, "height": height, "boundary": boundary, "children": children, "C": C, "R_sort": R_sort, "Q": Q, "sorting_margin": margin, "sorted_H_bound": sorted_H_bound, "rounded_margin": C - sorted_H_bound, "normalized_margin": margin / (m * m), "degree_histogram": dict(Counter(map(sum, B)))}


def residue_data(shape):
    m, d, u, weights = (shape[k] for k in ["m", "d", "u", "weights"])
    B, boundary = shape["B"], shape["boundary"]
    labels = {x: base.residue(x, u, m) for x in B}
    values = {x: sum(a * w for a, w in zip(x, weights)) for x in B}
    M = max(values.values())
    hist = [0] * m
    for x in B:
        hist[labels[x]] = boundary[x]
    R = [sum(v * ((-s) % m) for s, v in enumerate(hist))]
    for r in range(1, m):
        R.append(R[-1] + d * m - m * hist[r])
    H = [(shape["Q"] - v) // m for v in R]
    assert all((shape["Q"] - v) % m == 0 for v in R)
    dynamic = []
    for r in range(m):
        ell = {}
        for x in shape["order"]:
            remainder = (r - labels[x]) % m
            ell[x] = max((ell[y] + 1 + int(remainder < u[i]) for i, y in shape["children"][x]), default=0)
        dynamic.append(sum(boundary[x] * ell[x] for x in B))
    actual_r = M % m
    K = sum(boundary[x] * ((M - values[x]) // m) for x in B)
    D = sum(boundary[x] * (M - values[x]) for x in B)
    c = M - m + 1
    g = (2 * sum(values.values()) - m * (m - 1)) // (2 * m)
    W = (d + 1) * (c - g) - c
    assert D == R[actual_r] + m * K and W == K - H[actual_r]
    assert K >= dynamic[actual_r] >= shape["C"]
    return {"M": M, "actual_r": actual_r, "R": R, "H": H, "L_B": dynamic, "C_minus_H": [shape["C"] - h for h in H], "L_B_minus_H": [v - h for v, h in zip(dynamic, H)], "actual_C_minus_H": shape["C"] - H[actual_r], "actual_L_B_minus_H": dynamic[actual_r] - H[actual_r], "K": K, "D": D, "conductor": c, "genus": g, "left_count": c - g, "Wilf_slack": W}


def certificate(shape):
    result = {key: shape[key] for key in ["m", "d", "u", "weights", "C", "R_sort", "Q", "sorting_margin", "sorted_H_bound", "rounded_margin", "normalized_margin", "degree_histogram"]}
    result["B"] = sorted(shape["B"])
    result["point_data"] = [{"x": x, "b": shape["boundary"][x], "h": shape["height"][x]} for x in sorted(shape["B"])]
    result["residue_check"] = residue_data(shape)
    return result


def verify_certificate(saved):
    m, u, weights = saved["m"], saved["u"], saved["weights"]
    B = {tuple(x) for x in saved["B"]}
    assert min(weights) > m and max(weights) < 2 * min(weights)
    assert all(w % m == r and 0 < r < m for w, r in zip(weights, u))
    assert len(set(u)) == len(u)
    shape = shape_data(m, u, weights)
    assert B == shape["B"]
    for key in ["C", "R_sort", "Q", "sorting_margin"]:
        assert shape[key] == saved[key]
    # Independent shortest-path optimality certificate: all labels have a
    # realizing path, and Bellman inequalities hold on every edge.
    by_residue = {base.residue(x, u, m): x for x in B}
    distance = {r: sum(a * w for a, w in zip(x, weights)) for r, x in by_residue.items()}
    assert distance[0] == 0
    for r, x in by_residue.items():
        for i, w in enumerate(weights):
            s = (r + u[i]) % m
            assert distance[s] <= distance[r] + w
            if distance[s] == distance[r] + w:
                y = x[:i] + (x[i] + 1,) + x[i + 1 :]
                assert by_residue[s] <= y
    # Independently check the upper-chain maximum by scanning every upper point.
    for x in B:
        direct_height = max(sum(y) - sum(x) for y in B if all(a >= b for a, b in zip(y, x)))
        assert direct_height == shape["height"][x]
    residue = residue_data(shape)
    assert residue == saved["residue_check"]
    assert base.direct_objective(B, m, u, residue["actual_r"]) == residue["R"][residue["actual_r"]]
    return {"m": m, "d": len(weights), "sorting_margin": shape["sorting_margin"], "rounded_margin": shape["rounded_margin"], "C": shape["C"], "max_H": max(residue["H"]), "actual_C_minus_H": residue["actual_C_minus_H"], "minimum_C_minus_H": min(residue["C_minus_H"]), "minimum_L_B_minus_H": min(residue["L_B_minus_H"]), "Wilf_slack": residue["Wilf_slack"]}


def fresh(rng):
    d = rng.choice([3, 3, 4, 4, 5, 6, 7, 8, 9])
    depth = rng.choice([2, 3, 4, 5])
    simplex = math.comb(d + depth, depth)
    if simplex > 250:
        depth = 2
        simplex = math.comb(d + depth, depth)
    lower = max(2 * d + 3, simplex)
    m = rng.randint(lower, min(300, lower * 2))
    return m, rng.sample(range(1, m), d), [rng.choice([0, 0, 0, 1, 2]) for _ in range(d)]


def mutate(state, rng):
    m, u, offset = state
    u, offset = list(u), list(offset)
    action = rng.randrange(10)
    if action <= 5:
        i = rng.randrange(len(u))
        if action < 3:
            u[i] = (u[i] + rng.choice([-3, -2, -1, 1, 2, 3])) % m
        else:
            u[i] = rng.randrange(1, m)
    elif action == 6:
        i = rng.randrange(len(u))
        offset[i] = max(0, min(8, offset[i] + rng.choice([-1, 1])))
    elif action == 7:
        i, j = rng.sample(range(len(u)), 2)
        u[i], u[j] = u[j], u[i]
        offset[i], offset[j] = offset[j], offset[i]
    elif action == 8:
        m = max(2 * len(u) + 3, min(300, m + rng.choice([-2, -1, 1, 2])))
        u = [r % m for r in u]
    elif action == 9:
        offset = [0] * len(u)
    return m, u, offset


def run(args):
    rng = random.Random(args.seed)
    start = time.monotonic()
    count = attempts = accepted = 0
    current = None
    state = fresh(rng)
    best = failure = None
    trace = []
    dimensions = Counter()
    last_restart = -1
    while count < args.max_cases and time.monotonic() - start < args.seconds:
        attempts += 1
        if count // args.restart != last_restart:
            last_restart = count // args.restart
            state, current = fresh(rng), None
        proposed = mutate(state, rng)
        normalized = canonical_state(*proposed)
        if normalized is None:
            continue
        m, u, offset, weights = normalized
        shape = shape_data(m, u, weights)
        count += 1
        dimensions[len(u)] += 1
        if best is None or shape["normalized_margin"] < best["normalized_margin"]:
            best = shape
            row = {key: shape[key] for key in ["m", "d", "C", "R_sort", "Q", "sorting_margin", "normalized_margin", "degree_histogram"]}
            trace.append({"case": count, "best": row})
            print(json.dumps(trace[-1]), flush=True)
        if shape["sorting_margin"] < 0:
            failure = shape
            break
        temperature = args.temperature * (0.1 + 1 - (count % args.restart) / args.restart)
        if current is None or shape["normalized_margin"] <= current["normalized_margin"] or rng.random() < math.exp(min(0, (current["normalized_margin"] - shape["normalized_margin"]) / temperature)):
            current = shape
            state = m, u, offset
            accepted += 1
    saved = certificate(failure or best)
    checked = verify_certificate(saved)
    report = {"seed": args.seed, "seconds_limit": args.seconds, "max_cases": args.max_cases, "restart_interval": args.restart, "temperature": args.temperature, "common_cost": "100 m^2", "offset_range": [0, 8], "attempts": attempts, "effective_states": count, "accepted": accepted, "dimension_counts": dict(dimensions), "elapsed_seconds": round(time.monotonic() - start, 3), "sorting_counterexample_found": failure is not None, "certificate": saved, "verification": checked, "trace": trace}
    path = Path(args.output)
    data = json.loads(path.read_text()) if args.append and path.exists() else {"batches": []}
    data["batches"].append(report)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items() if key not in ["certificate", "trace"]}), flush=True)


def known_seed(args):
    """Independently lift the parent's 19-point raw counterexample to close costs."""
    normalized = canonical_state(19, [1, 3, 12, 14, 15], [0] * 5)
    m, u, _, weights = normalized
    shape = shape_data(m, u, weights)
    expected = {(0,) * 5}
    expected |= {tuple(int(i == j) for i in range(5)) for j in range(5)}
    expected |= {tuple(int(k == i) + int(k == j) for k in range(5))
                 for i in range(5) for j in range(i, 5)
                 if (i, j) not in {(0, 3), (1, 2)}}
    assert shape["B"] == expected
    saved = certificate(shape)
    checked = verify_certificate(saved)
    assert (shape["C"], shape["R_sort"], shape["Q"], shape["sorting_margin"], shape["rounded_margin"]) == (4, 604, 684, -4, 0)
    raw = shape_data(m, u, [39, 41, 50, 52, 53])
    assert raw["B"] == shape["B"]
    report = {"kind": "independent near-equal-cost lift of externally discovered raw counterexample", "source": "Parent agent's quadratic_cyclic_scan.py / quadratic-cyclic-scan.json", "common_cost": "100 m^2", "sorting_counterexample_found": True, "rounded_counterexample_found": False, "certificate": saved, "verification": checked, "original_weight_verification": verify_certificate(certificate(raw))}
    path = Path(args.output)
    data = json.loads(path.read_text()) if args.append and path.exists() else {"batches": []}
    data["batches"].append(report)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items() if key != "certificate"}, indent=2))


def symmetric_scan(args):
    """Backtrack only the paired quadratic template; this is not a C search."""
    k = args.symmetric_k
    m = 2 * k * k + 1
    started = time.monotonic()
    nodes = 0
    completed = True
    found = None

    def walk(chosen, used, first):
        nonlocal nodes, completed, found
        if nodes >= args.max_nodes or time.monotonic() - started >= args.seconds:
            completed = False
            return False
        nodes += 1
        if len(chosen) == k:
            found = chosen
            return True
        for x in range(first, (m + 1) // 2 - (k - len(chosen)) + 1):
            add = [2 * x % m, -2 * x % m]
            for y in chosen:
                add.extend(((x + y) % m, (-x - y) % m, (x - y) % m, (y - x) % m))
            extra = set(add)
            if len(extra) != len(add) or extra & used:
                continue
            if walk(chosen + [x], used | extra, x + 1):
                return True
            if not completed:
                return False
        return False

    walk([], {0}, 1)
    d, removed = 2 * k - 1, k - 1
    quadratic_count = d * (d + 1) // 2 - removed
    R_sort = (d + 2) * quadratic_count * (quadratic_count - 1) // 2 + removed * (2 * quadratic_count + 2 * removed - 1)
    C = 2 * removed
    Q = (d - 1) * m * (m - 1) // 2
    result = {"kind": "symmetric-pair quadratic-template search", "purpose": "rounded sorting boundary only; height-two cyclic transversals already satisfy R >= Q", "k": k, "m": m, "nodes": nodes, "max_nodes": args.max_nodes, "seconds_limit": args.seconds, "elapsed_seconds": round(time.monotonic() - started, 6), "completed": completed, "found": found, "hypothetical_shape": {"d": d, "C": C, "R_sort": R_sort, "Q": Q, "sorting_margin": R_sort + m * C - Q, "rounded_margin": C - (Q - R_sort) // m}}
    path = Path(args.output)
    data = json.loads(path.read_text()) if args.append and path.exists() else {"batches": []}
    data.setdefault("symmetric_experiment", []).append(result)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=2026090627)
    parser.add_argument("--seconds", type=float, default=55)
    parser.add_argument("--max-cases", type=int, default=10000)
    parser.add_argument("--restart", type=int, default=250)
    parser.add_argument("--temperature", type=float, default=0.05)
    parser.add_argument("--output", default="research/wilf-conjecture/work/sorting-adversary.json")
    parser.add_argument("--append", action="store_true")
    parser.add_argument("--replay")
    parser.add_argument("--known-seed", action="store_true")
    parser.add_argument("--symmetric-k", type=int)
    parser.add_argument("--max-nodes", type=int, default=2000000)
    args = parser.parse_args()
    if args.replay:
        data = json.loads(Path(args.replay).read_text())
        for i, batch in enumerate(data["batches"]):
            print(json.dumps({"batch": i, "verified": verify_certificate(batch["certificate"])}))
    elif args.known_seed:
        known_seed(args)
    elif args.symmetric_k:
        assert 0 < args.seconds <= 60
        symmetric_scan(args)
    else:
        assert 0 < args.seconds <= 60 and 0 < args.max_cases <= 10000
        run(args)
