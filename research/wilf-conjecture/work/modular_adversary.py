"""Search cyclic-labelled order ideals for the proposed endpoint residue bound.

All arithmetic in verification and the objective is exact.  Random shortest
paths use positive integer edge costs and lexicographic exponent tie-breaking.
Run with: UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --no-project
python research/wilf-conjecture/work/modular_adversary.py --seconds 300
"""

from __future__ import annotations

import argparse
import heapq
import json
import math
import random
import time
from collections import Counter
from pathlib import Path


def representative(m, u, cost):
    d = len(u)
    zero = (0,) * d
    best = [None] * m
    best[0] = (0, zero)
    queue = [(0, zero, 0)]
    while queue:
        w, x, r = heapq.heappop(queue)
        if best[r] != (w, x):
            continue
        for i, (step, edge) in enumerate(zip(u, cost)):
            rr = (r + step) % m
            ww = w + edge
            if best[rr] is not None and ww > best[rr][0]:
                continue
            xx = x[:i] + (x[i] + 1,) + x[i + 1 :]
            if best[rr] is None or (ww, xx) < best[rr]:
                best[rr] = (ww, xx)
                heapq.heappush(queue, (ww, xx, rr))
    assert all(item is not None for item in best)
    return {item[1] for item in best}


def residue(x, u, m):
    return sum(a * b for a, b in zip(x, u)) % m


def verify(B, m, u):
    assert len(B) == m
    assert len({residue(x, u, m) for x in B}) == m
    for x in B:
        for i, a in enumerate(x):
            if a:
                assert x[:i] + (a - 1,) + x[i + 1 :] in B


def evaluate(B, m, u):
    d = len(u)
    hist = [0] * m
    for i in range(d):
        tops = {}
        for x in B:
            key = x[:i] + x[i + 1 :]
            if key not in tops or x[i] > tops[key][i]:
                tops[key] = x
        for x in B:
            top = tops[x[:i] + x[i + 1 :]]
            hist[residue(top, u, m)] += 1
    assert sum(hist) == d * m
    value = sum(h * (-s % m) for s, h in enumerate(hist))
    minimum, argmin = value, 0
    for r in range(1, m):
        value += d * m - m * hist[r]
        if value < minimum:
            minimum, argmin = value, r
    target = (d - 1) * m * (m - 1) // 2
    return minimum - target, argmin, minimum, hist


def direct_objective(B, m, u, r):
    total = 0
    for x in B:
        for i in range(len(u)):
            top = x
            while True:
                nxt = top[:i] + (top[i] + 1,) + top[i + 1 :]
                if nxt not in B:
                    break
                top = nxt
            total += (r - residue(top, u, m)) % m
    return total


def flips(B, m, u, rng, attempts):
    """Preserve the order-ideal property and every residue by a single swap."""
    d = len(u)
    maxima = [x for x in B if all(x[:i] + (x[i] + 1,) + x[i + 1 :] not in B for i in range(d))]
    rng.shuffle(maxima)
    for old in maxima[:attempts]:
        old_r = residue(old, u, m)
        smaller = B - {old}
        boundary = set()
        for x in smaller:
            for i in range(d):
                new = x[:i] + (x[i] + 1,) + x[i + 1 :]
                if new not in B and residue(new, u, m) == old_r:
                    boundary.add(new)
        for new in boundary:
            if all(not a or new[:i] + (a - 1,) + new[i + 1 :] in smaller for i, a in enumerate(new)):
                return smaller | {new}
    return None


def grow(m, u, rng):
    """Random admissible boundary growth; incomplete attempts are discarded."""
    d = len(u)
    zero = (0,) * d
    B = {zero}
    occupied = {0}
    frontier = {zero[:i] + (1,) + zero[i + 1 :] for i in range(d)}
    while len(B) < m:
        eligible = [x for x in frontier if residue(x, u, m) not in occupied and all(not a or x[:i] + (a - 1,) + x[i + 1 :] in B for i, a in enumerate(x))]
        if not eligible:
            return None
        x = rng.choice(sorted(eligible))
        B.add(x)
        occupied.add(residue(x, u, m))
        frontier.remove(x)
        for i in range(d):
            new = x[:i] + (x[i] + 1,) + x[i + 1 :]
            if new not in B:
                frontier.add(new)
    return B


def semigroup_certificate(m, u, multiplier):
    """Use actual integer weights congruent to u, reducing redundant generators."""
    weights = [m * k + r for k, r in zip(multiplier, u)]
    B = representative(m, u, weights)
    A = sorted(sum(a * b for a, b in zip(x, weights)) for x in B)
    M = A[-1]
    c = M - m + 1
    genus = sum(A) // m - (m - 1) // 2 if m % 2 else (2 * sum(A) - m * (m - 1)) // (2 * m)
    all_gen = sorted(set([m] + weights))
    minimal = []
    reachable = [False] * (max(all_gen) + 1)
    reachable[0] = True
    for w in all_gen:
        if reachable[w]:
            continue
        minimal.append(w)
        for n in range(w, len(reachable)):
            reachable[n] |= reachable[n - w]
    e = len(minimal)
    return {"generators": minimal, "conductor": c, "genus": genus, "left_count": c - genus, "wilf_slack": e * (c - genus) - c}


def minimal_generators(m, weights):
    """Exact unbounded additive closure as a bounded integer bitset."""
    bound = max(weights)
    mask = (1 << (bound + 1)) - 1
    reachable = 1
    answer = []
    for w in sorted(set([m] + weights)):
        if (reachable >> w) & 1:
            continue
        answer.append(w)
        step = w
        while step <= bound:
            reachable = (reachable | (reachable << step)) & mask
            step *= 2
    return answer


def actual_certificate(B, m, u, cost):
    assert all(w > m and w % m == r for w, r in zip(cost, u))
    A = sorted(sum(a * w for a, w in zip(x, cost)) for x in B)
    M = max(A)
    result = semigroup_certificate(m, u, [(w - r) // m for w, r in zip(cost, u)])
    result.update({"weights_in_coordinate_order": cost, "M": M, "M_mod_m": M % m, "Delta": len(u) * m * M - (len(u) + 1) * sum(A), "R_at_M": direct_objective(B, m, u, M % m), "apery_by_value": A})
    return result


def replay(path):
    data = json.loads(Path(path).read_text())
    batches = data.get("batches", [data])
    count = 0
    for batch in batches:
        saved = batch.get("counterexample")
        if saved is None:
            continue
        B = {tuple(x) for x in saved["B"]}
        m, u, cost = saved["m"], saved["u"], saved["cost"]
        verify(B, m, u)
        assert representative(m, u, cost) == B
        _, _, _, hist = evaluate(B, m, u)
        r = saved["r"]
        minimum = direct_objective(B, m, u, r)
        slack = minimum - (len(u) - 1) * m * (m - 1) // 2
        assert hist == saved["endpoint_histogram"]
        assert (r, minimum, slack) == (saved["r"], saved["R"], saved["slack"])
        actual = actual_certificate(B, m, u, cost)
        # Independent bounded additive closure, without residue shortest paths.
        bound = actual["M"] + m
        member = [False] * (bound + 1)
        member[0] = True
        for n in range(1, bound + 1):
            member[n] = any(n >= w and member[n - w] for w in [m] + cost)
        gaps = [n for n in range(bound + 1) if not member[n]]
        assert max(gaps) + 1 == actual["conductor"]
        assert len(gaps) == actual["genus"]
        assert [n for n in range(bound + 1) if member[n] and (n < m or not member[n - m])] == actual["apery_by_value"]
        if (m, u, r) == (83, [60, 82, 76, 78, 70, 61], 22):
            x, a, b = (2, 0, 0, 3, 0, 0), (3, 0, 0, 2, 0, 0), (1, 0, 0, 8, 0, 0)
            assert all(y in B for y in [x, a, b])
            assert residue(x, u, m) == r
            assert all(a[i] + b[i] >= 2 * x[i] for i in range(len(u)))
            assert a[3] + b[3] > 2 * x[3]
            actual["non_exposure_certificate"] = {"x_at_r": x, "a": a, "b": b, "positive_weight_obstruction": "a + b = 2 x + 4 e_4, so x cannot maximize any strictly positive linear weight on B"}
        count += 1
        print(json.dumps({"verified_counterexample": count, "m": m, "d": len(u), "r": r, "R": minimum, "target": saved["target"], "slack": slack, "actual_semigroup_from_cost": actual}, ensure_ascii=False, indent=2))
    assert count > 0


def run(args):
    rng = random.Random(args.seed)
    start = time.monotonic()
    cases = 0
    flip_cases = 0
    incomplete_growth = 0
    attempts = 0
    dimension_counts = Counter()
    best = None
    counterexample = None
    for _ in range(args.iterations):
        if time.monotonic() - start >= args.seconds or (args.cases and cases >= args.cases):
            break
        attempts += 1
        d = rng.choice([4, 4, 5, 6, 7, 8, 10, 12])
        m = rng.choice([rng.randint(d + 1, 45), rng.randint(46, 120), rng.randint(121, 260)])
        if args.growth:
            m = rng.randint(d + 1, 80)
        if args.structured:
            m = rng.randint(d + 1, 260)
            origin = rng.randrange(m)
            step = rng.randrange(1, m)
            u = [(origin + j * step) % m for j in range(d)]
        else:
            u = rng.sample(range(1, m), d)
        if math.gcd(m, *u) != 1:
            continue
        mode = rng.randrange(4)
        if mode == 0:
            cost = [rng.randrange(1, 100000) for _ in u]
        elif mode == 1:
            cost = [100000 + rng.randrange(0, 1000) for _ in u]
        elif mode == 2:
            cost = [m * rng.randrange(1, 15) + r for r in u]
        else:
            cost = [rng.choice([10000, 20000, 30000]) + rng.randrange(1, 20) for _ in u]
        if args.actual_r:
            cost = [m * rng.randrange(1, 15) + r for r in u]
        if args.primitive:
            cost = minimal_generators(m, cost)[1:]
            u = [w % m for w in cost]
            d = len(u)
            if d < 4:
                continue
        B = grow(m, u, rng) if args.growth else representative(m, u, cost)
        if B is None:
            incomplete_growth += 1
            continue
        for mutation in range(1 + args.flips):
            if mutation:
                changed = flips(B, m, u, rng, args.flip_attempts)
                if changed is None:
                    break
                B = changed
                flip_cases += 1
            verify(B, m, u)
            slack, r, minimum, hist = evaluate(B, m, u)
            if args.actual_r:
                r = max(sum(a * w for a, w in zip(x, cost)) for x in B) % m
                minimum = sum(h * ((r - s) % m) for s, h in enumerate(hist))
                slack = minimum - (d - 1) * m * (m - 1) // 2
            cases += 1
            dimension_counts[d] += 1
            candidate = {"m": m, "d": d, "u": u, "cost": cost, "flipped": mutation > 0, "r": r, "R": minimum, "target": (d - 1) * m * (m - 1) // 2, "slack": slack, "normalized_slack": slack / m ** 2, "endpoint_histogram": hist, "B": sorted(B)}
            if best is None or candidate["normalized_slack"] < best["normalized_slack"]:
                best = candidate
                assert direct_objective(B, m, u, r) == minimum
                print(json.dumps({"case": cases, "best": {k: best[k] for k in ["m", "d", "r", "slack", "normalized_slack", "flipped"]}}), flush=True)
            if slack < 0:
                counterexample = candidate
                assert direct_objective(B, m, u, r) == minimum
                if not mutation and all(w > m and w % m == r for w, r in zip(cost, u)):
                    counterexample["actual_semigroup_from_cost"] = actual_certificate(B, m, u, cost)
                break
        if counterexample is not None:
            break
    result = {"seed": args.seed, "generator": "random admissible growth" if args.growth else "shortest path", "structured_residues": args.structured, "r_mode": "actual maximum" if args.actual_r else "all residues", "primitive_generators_only": args.primitive, "attempts": attempts, "cases": cases, "flip_cases": flip_cases, "incomplete_growth": incomplete_growth, "dimension_counts": dict(dimension_counts), "seconds": round(time.monotonic() - start, 3), "counterexample": counterexample, "best": best}
    if args.append and Path(args.output).exists():
        previous = json.loads(Path(args.output).read_text())
        batches = previous["batches"] if "batches" in previous else [previous]
        output = {"batches": batches + [result]}
    else:
        output = result
    Path(args.output).write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ["counterexample", "best"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=2026090604)
    parser.add_argument("--seconds", type=float, default=300)
    parser.add_argument("--iterations", type=int, default=1000000)
    parser.add_argument("--flips", type=int, default=0)
    parser.add_argument("--flip-attempts", type=int, default=5)
    parser.add_argument("--growth", action="store_true")
    parser.add_argument("--structured", action="store_true")
    parser.add_argument("--append", action="store_true")
    parser.add_argument("--actual-r", action="store_true")
    parser.add_argument("--primitive", action="store_true")
    parser.add_argument("--cases", type=int)
    parser.add_argument("--replay")
    parser.add_argument("--output", default="research/wilf-conjecture/work/modular-adversary.json")
    arguments = parser.parse_args()
    if arguments.primitive:
        assert arguments.actual_r and not arguments.flips and not arguments.growth
    if arguments.replay:
        replay(arguments.replay)
    else:
        run(arguments)
