"""Directed searches for a bad actual maximum or positive exposed residue.

Run each bounded batch with uv run --no-project --with scipy python <script>.
The LP is used only to discover a support vector.  Every reported positive
support vector is converted to integers and checked by exact arithmetic.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import time
import warnings
from collections import Counter
from fractions import Fraction
from pathlib import Path

import modular_adversary as base


SEED_STATE = (83, (558, 580, 823, 161, 817, 559))


def positive_support(B, x):
    """Find v >= 1 with v.x >= v.y, then verify an integer certificate."""
    from scipy.optimize import OptimizeWarning, linprog

    d = len(x)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        fit = linprog([1] * d, A_ub=[[y[i] - x[i] for i in range(d)] for y in B], b_ub=[0] * len(B), bounds=[(1, None)] * d, method="highs", options={"threads": 1})
    if not fit.success:
        return None
    v = [Fraction(float(z)).limit_denominator(1000000) for z in fit.x]
    denominator = math.lcm(*(z.denominator for z in v))
    integer = [int(z * denominator) for z in v]
    divisor = math.gcd(*integer)
    integer = [z // divisor for z in integer]
    if min(integer) <= 0 or any(sum(a * (b - c) for a, b, c in zip(integer, x, y)) < 0 for y in B):
        return None
    return integer


def domination(B, x):
    """Heuristic score: maximum total coordinate gain over x in conv(B)."""
    from scipy.optimize import OptimizeWarning, linprog

    points = sorted(B)
    d = len(x)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        fit = linprog([-sum(y) for y in points], A_ub=[[-y[i] for y in points] for i in range(d)], b_ub=[-x[i] for i in range(d)], A_eq=[[1] * len(points)], b_eq=[1], bounds=[(0, None)] * len(points), method="highs", options={"threads": 1})
    if not fit.success:
        return float("inf")
    return max(0.0, -fit.fun - sum(x))


def evaluate(state, method, min_dim=3, max_dim=9, support_search=True):
    m, raw = state
    primitive = base.minimal_generators(m, list(raw))[1:]
    chosen = set(primitive)
    weights = list(dict.fromkeys(w for w in raw if w in chosen))
    d = len(weights)
    if d < min_dim or d > max_dim:
        return None
    u = [w % m for w in weights]
    if math.gcd(m, *u) != 1:
        return None
    B = base.representative(m, u, weights)
    base.verify(B, m, u)
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    all_slack, all_r, all_min, hist = base.evaluate(B, m, u)
    M = max(sum(a * w for a, w in zip(x, weights)) for x in B)
    actual_r = M % m
    target = (d - 1) * m * (m - 1) // 2
    actual_R = sum(h * ((actual_r - s) % m) for s, h in enumerate(hist))
    actual_slack = actual_R - target
    assert actual_slack % m == 0 and all_slack % m == 0
    exposed = None
    bad = []
    domination_score = 0.0
    if all_slack < 0:
        by_residue = {base.residue(x, u, m): x for x in B}
        for r in range(m):
            R = sum(h * ((r - s) % m) for s, h in enumerate(hist))
            if R >= target:
                continue
            x = by_residue[r]
            bad.append({"r": r, "slack": R - target, "target_point": x})
            v = positive_support(B, x) if support_search else (weights if r == actual_r else None)
            if v is not None:
                exposed = {"r": r, "R": R, "slack": R - target, "target_point": x, "positive_integer_support": v}
                break
        if method == "exposed" and exposed is None:
            domination_score = domination(B, by_residue[all_r])
    elif method == "exposed":
        x = next(x for x in B if base.residue(x, u, m) == all_r)
        domination_score = domination(B, x)
    score = actual_slack / m ** 2
    if method == "exposed":
        score = all_slack / m ** 2 + 0.03 * domination_score
    result = {"m": m, "d": d, "weights": weights, "u": u, "M": M, "actual_r": actual_r, "actual_R": actual_R, "actual_slack": actual_slack, "target": target, "all_r_minimum": {"r": all_r, "R": all_min, "slack": all_slack}, "bad_residue": bad, "exposed_counterexample": exposed, "domination_score": domination_score, "score": score, "B": sorted(B), "endpoint_histogram": hist}
    if actual_slack < 0 or exposed is not None:
        result["actual_semigroup"] = base.actual_certificate(B, m, u, weights)
        assert base.direct_objective(B, m, u, actual_r) == actual_R
    return result


def mutate(state, rng, iteration, mode):
    m, raw = state
    weights = list(raw)
    action = rng.randrange(10)
    if mode == "exposed" and rng.random() < 0.85:
        action = rng.choice([0, 1, 2, 5, 7])
    if action <= 3:
        i = rng.randrange(len(weights))
        delta = rng.choice([-2, -1, 1, 2])
        if action <= 2:
            delta *= m
        weights[i] = max(m + 1, weights[i] + delta)
    elif action == 4:
        i = rng.randrange(len(weights))
        weights[i] = m * rng.randint(1, 12) + rng.randrange(1, m)
    elif action == 5:
        i, j = rng.sample(range(len(weights)), 2)
        weights[i], weights[j] = weights[j], weights[i]
    elif action == 6:
        m = max(12, min(260, m + rng.choice([-3, -2, -1, 1, 2, 3])))
        weights = [max(m + 1, w) for w in weights]
    elif action == 7:
        # Coarse movement between cost regions while preserving residues.
        weights = [m * max(1, w // m + rng.choice([-2, -1, 0, 1, 2])) + w % m for w in weights]
    elif action == 8 and len(weights) < 9:
        weights.append(m * rng.randint(1, 12) + rng.randrange(1, m))
    elif action == 9 and len(weights) > 4:
        del weights[rng.randrange(len(weights))]
    return m, tuple(weights)


def fresh(rng, index):
    if index % 2 == 0:
        m, raw = SEED_STATE
        return m + rng.randint(-8, 8), tuple(max(m + 10, w + rng.randint(-2, 2) * m + rng.randint(-5, 5)) for w in raw)
    d = rng.choice([3, 4, 5, 6, 7, 8])
    m = rng.randint(25, 190)
    return m, tuple(m * rng.randint(1, 12) + rng.randrange(1, m) for _ in range(d))


def compact(result):
    return {key: result[key] for key in ["m", "d", "weights", "actual_r", "actual_slack", "all_r_minimum", "domination_score", "score"]}


def run(args):
    rng = random.Random(args.seed)
    start = time.monotonic()
    attempts = 0
    checked = 0
    accepted = 0
    restarts = 0
    bad_states = 0
    dimension_counts = Counter()
    trace = []
    current_state = SEED_STATE
    current = evaluate(current_state, args.method, args.min_dim)
    best = current
    best_actual = current
    best_modular = current
    counterexample = None
    for step in range(args.steps):
        if time.monotonic() - start >= args.seconds:
            break
        attempts += 1
        if step and step % args.restart == 0:
            restarts += 1
            current_state = fresh(rng, restarts)
            current = evaluate(current_state, args.method, args.min_dim)
        state = mutate(current_state, rng, step, args.method)
        result = evaluate(state, args.method, args.min_dim)
        if result is None:
            continue
        checked += 1
        dimension_counts[result["d"]] += 1
        bad_states += bool(result["bad_residue"])
        if best_modular is None or result["all_r_minimum"]["slack"] / result["m"] ** 2 < best_modular["all_r_minimum"]["slack"] / best_modular["m"] ** 2:
            best_modular = result
        if best_actual is None or result["actual_slack"] / result["m"] ** 2 < best_actual["actual_slack"] / best_actual["m"] ** 2:
            best_actual = result
        if best is None or result["score"] < best["score"]:
            best = result
            event = {"checked": checked, "best": compact(best)}
            trace.append(event)
            print(json.dumps(event), flush=True)
        if result["actual_slack"] < 0 or result["exposed_counterexample"] is not None:
            counterexample = result
            break
        temperature = args.temperature * (0.05 + (1 - (step % args.restart) / args.restart))
        if current is None or result["score"] <= current["score"] or rng.random() < math.exp(min(0, (current["score"] - result["score"]) / temperature)):
            current_state = result["m"], tuple(result["weights"])
            current = result
            accepted += 1
    output = {"seed": args.seed, "method": args.method, "minimum_dimension": args.min_dim, "step_limit": args.steps, "second_limit": args.seconds, "restart_interval": args.restart, "temperature": args.temperature, "attempts": attempts, "checked": checked, "accepted": accepted, "restarts": restarts, "bad_residue_states": bad_states, "dimension_counts": dict(dimension_counts), "elapsed_seconds": round(time.monotonic() - start, 3), "counterexample": counterexample, "best": best, "best_actual": best_actual, "best_modular": best_modular, "trace": trace}
    path = Path(args.output)
    if args.append and path.exists():
        data = json.loads(path.read_text())
        data["batches"].append(output)
    else:
        data = {"batches": [output]}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key not in ["counterexample", "best", "best_actual", "best_modular", "trace"]}), flush=True)


def replay(path):
    data = json.loads(Path(path).read_text())
    count = 0
    for batch in data["batches"]:
        saved = batch.get("counterexample")
        if saved is None:
            continue
        result = evaluate((saved["m"], tuple(saved["weights"])), "actual", max_dim=max(9, saved["d"]), support_search=False)
        assert {tuple(x) for x in result["B"]} == {tuple(x) for x in saved["B"]}
        assert result["endpoint_histogram"] == saved["endpoint_histogram"]
        assert result["actual_slack"] == saved["actual_slack"]
        if saved["exposed_counterexample"] is not None:
            exposed = saved["exposed_counterexample"]
            x, v = exposed["target_point"], exposed["positive_integer_support"]
            assert min(v) > 0
            assert all(sum(a * (b - c) for a, b, c in zip(v, x, y)) >= 0 for y in result["B"])
            assert base.direct_objective({tuple(y) for y in result["B"]}, saved["m"], saved["u"], exposed["r"]) == exposed["R"]
        verify_direct(result)
        count += 1
        print(json.dumps({"verified": count, "actual": result["actual_semigroup"], "exposed": result["exposed_counterexample"]}, indent=2))
    assert count > 0


def verify_direct(result):
    """Independent ordinary additive closure, with no shortest paths or LP."""
    m, weights, M = result["m"], result["weights"], result["M"]
    generators = [m] + weights
    bound = M + m
    member = [False] * (bound + 1)
    member[0] = True
    for n in range(1, bound + 1):
        member[n] = any(n >= w and member[n - w] for w in generators)
    gap = [n for n in range(bound + 1) if not member[n]]
    c, g = max(gap) + 1, len(gap)
    assert all(member[c : c + m])
    for w in generators:
        assert not any(member[z] and member[w - z] for z in range(1, w))
    apery = [n for n in range(bound + 1) if member[n] and (n < m or not member[n - m])]
    B = {tuple(x) for x in result["B"]}
    assert apery == sorted(sum(a * w for a, w in zip(x, weights)) for x in B)
    assert base.direct_objective(B, m, result["u"], result["actual_r"]) == result["actual_R"]
    assert (c, g, len(generators) * (c - g) - c) == (result["actual_semigroup"]["conductor"], result["actual_semigroup"]["genus"], result["actual_semigroup"]["wilf_slack"])


def family(args):
    """Verify the analytically proved truncated family, discovered externally."""
    rows = []
    first = None
    start = time.monotonic()
    for t in range(args.family_start, args.family_start + args.family_count):
        assert t >= 4
        m, a, b = 3 * t + 2, 5 * t + 2, 5 * t + 3
        core = {0, 2 * t, 2 * t + 1, t - 2, t - 1, t, m - 4, m - 3, m - 2, m - 1}
        assert len(core) == 10
        omitted = sorted(set(range(m)) - core)
        weights = [a, b] + [4 * m + r for r in omitted]
        result = evaluate((m, tuple(weights)), "actual", max_dim=m, support_search=False)
        verify_direct(result)
        k = m - 10
        assert result["d"] == k + 2
        B = {tuple(x) for x in result["B"]}
        expected = {tuple([i, j] + [0] * k) for i in range(4) for j in range(4 - i)}
        expected |= {tuple([0, 0] + [int(i == j) for i in range(k)]) for j in range(k)}
        assert B == expected
        assert result["actual_slack"] == -m
        actual = result["actual_semigroup"]
        assert (actual["conductor"], actual["left_count"], actual["M"], actual["wilf_slack"]) == (4 * m, 13, 5 * m - 1, 27 * t - 73)
        carry = (actual["Delta"] - result["actual_R"]) // m
        assert carry == 9 * k == 27 * t - 72
        rows.append({"t": t, "m": m, "e": k + 3, "c": 4 * m, "left_count": 13, "M": 5 * m - 1, "R": result["actual_R"], "target": result["target"], "R_minus_target": -m, "H": 1, "K": carry, "W": 27 * t - 73})
        if first is None:
            first = result
    output = {"kind": "independent family verification", "source": "Parent agent's structural truncated-family discovery; not found by the directed random search", "method": "actual", "parameter_range": [args.family_start, args.family_start + args.family_count - 1], "checked": len(rows), "elapsed_seconds": round(time.monotonic() - start, 3), "counterexample": first, "family_check": rows}
    path = Path(args.output)
    data = json.loads(path.read_text()) if args.append and path.exists() else {"batches": []}
    data["batches"].append(output)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "counterexample"}, indent=2))


def gluing(args):
    """Check the fixed embedding dimension family with unbounded multiplicity."""
    original = evaluate((14, (22, 23, 57, 61, 62, 63)), "actual", support_search=False)
    original_B = {tuple(x) for x in original["B"]}
    rows = []
    first = None
    start = time.monotonic()
    for q in range(2, args.gluing_q_max + 1):
        m, b = 14 * q, 70 * q + 1
        weights = [q * w for w in original["weights"]] + [b]
        result = evaluate((m, tuple(weights)), "actual", support_search=False)
        verify_direct(result)
        expected = {x + (j,) for x in original_B for j in range(q)}
        assert {tuple(x) for x in result["B"]} == expected
        actual = result["actual_semigroup"]
        assert result["d"] + 1 == 8
        assert result["actual_slack"] == -(14 * q ** 2)
        assert result["actual_R"] == 574 * q ** 2 - 42 * q
        assert result["target"] == 588 * q ** 2 - 42 * q
        assert (actual["M"], actual["conductor"], actual["genus"], actual["left_count"], actual["wilf_slack"]) == (70 * q ** 2 - 1, 70 * q ** 2 - 14 * q, 35 * q ** 2 + 8 * q, 35 * q ** 2 - 22 * q, 210 * q ** 2 - 162 * q)
        H = -result["actual_slack"] // m
        K = (actual["Delta"] - result["actual_R"]) // m
        assert H == q
        assert K == 210 * q ** 2 - 161 * q
        assert 3 * (result["d"] + 1) < m
        rows.append({"q": q, "b": b, "m": m, "e": 8, "M": actual["M"], "c": actual["conductor"], "g": actual["genus"], "left_count": actual["left_count"], "R": result["actual_R"], "target": result["target"], "H": H, "K": K, "W": actual["wilf_slack"]})
        if first is None:
            first = result
    output = {"kind": "independent gluing family verification", "source": "Analytic gluing amplification of the parent agent's 14-point structural counterexample", "method": "actual", "q_range": [2, args.gluing_q_max], "checked": len(rows), "elapsed_seconds": round(time.monotonic() - start, 3), "counterexample": first, "family_check": rows}
    path = Path(args.output)
    data = json.loads(path.read_text()) if args.append and path.exists() else {"batches": []}
    data["batches"].append(output)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "counterexample"}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=2026090610)
    parser.add_argument("--method", choices=["actual", "exposed"], default="actual")
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--steps", type=int, default=1000000)
    parser.add_argument("--restart", type=int, default=600)
    parser.add_argument("--temperature", type=float, default=0.08)
    parser.add_argument("--min-dim", type=int, default=3)
    parser.add_argument("--output", default="research/wilf-conjecture/work/maximal-residue-search.json")
    parser.add_argument("--append", action="store_true")
    parser.add_argument("--replay")
    parser.add_argument("--family", action="store_true")
    parser.add_argument("--family-start", type=int, default=4)
    parser.add_argument("--family-count", type=int, default=13)
    parser.add_argument("--gluing", action="store_true")
    parser.add_argument("--gluing-q-max", type=int, default=8)
    args = parser.parse_args()
    if args.replay:
        replay(args.replay)
    elif args.family:
        family(args)
    elif args.gluing:
        gluing(args)
    else:
        run(args)
