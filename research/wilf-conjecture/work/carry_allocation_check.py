"""Check fixed carry-allocation certificates; this program performs no search."""

from __future__ import annotations

import argparse
import hashlib
import heapq
import json
from collections import Counter
from itertools import product
from pathlib import Path
from time import perf_counter


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def unit(d, i):
    return tuple(int(j == i) for j in range(d))


def phi(x, u, m):
    return sum(a * b for a, b in zip(x, u)) % m


def f(x, u, m, r):
    return (r - phi(x, u, m)) % m


def gamma(x, u, m, r):
    n = sum(x)
    if n == 0:
        return 0
    value = sum(
        x[i] * f(tuple(a - (i == j) for j, a in enumerate(x)), u, m, r)
        for i in range(len(u))
        if x[i]
    ) - (n - 1) * f(x, u, m, r) - r
    assert value % m == 0
    return value // m


def kappa(x, y, u, m, r):
    value = f(x, u, m, r) + f(y, u, m, r) - f(add(x, y), u, m, r) - r
    assert value % m == 0
    result = value // m
    assert result in (-1, 0, 1)
    return result


def geometry(B, d):
    b = {
        x: sum(x[i] + 1 for i in range(d) if add(x, unit(d, i)) not in B)
        for x in B
    }
    h = {
        x: max(sum(y) - sum(x) for y in B if all(a <= c for a, c in zip(x, y)))
        for x in B
    }
    return b, h, sum(b[x] * h[x] for x in B)


def apery(m, weights):
    infinity = m * max(weights) + 1
    distance = [infinity] * m
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        cost, residue = heapq.heappop(queue)
        if cost != distance[residue]:
            continue
        for weight in weights:
            target = (residue + weight) % m
            new_cost = cost + weight
            if new_cost < distance[target]:
                distance[target] = new_cost
                heapq.heappush(queue, (new_cost, target))
    assert max(distance) < infinity
    return distance


def canonical_representatives(m, weights, distance):
    d = len(weights)
    representative = {0: (0,) * d}
    for residue in sorted(range(1, m), key=distance.__getitem__):
        candidates = []
        for i, weight in enumerate(weights):
            previous = (residue - weight) % m
            if distance[previous] + weight == distance[residue]:
                candidates.append(add(representative[previous], unit(d, i)))
        assert candidates
        representative[residue] = min(candidates)
    B = set(representative.values())
    assert len(B) == m
    assert all(distance[sum(a * b for a, b in zip(z, weights)) % m] == sum(a * b for a, b in zip(z, weights)) for z in B)
    return B


def residual(B, u, m, r, all_split):
    choices = {}
    delta = {}
    for z in B:
        if sum(z) < 2:
            continue
        if all_split:
            pairs = []
            for x in product(*(range(a + 1) for a in z)):
                y = tuple(a - b for a, b in zip(z, x))
                if any(x) and any(y) and x <= y:
                    pairs.append((x, y))
        else:
            pairs = [
                (unit(len(u), i), tuple(a - (i == j) for j, a in enumerate(z)))
                for i in range(len(u))
                if z[i]
            ]
        choices[z] = max(kappa(x, y, u, m, r) for x, y in pairs)
        delta[z] = gamma(z, u, m, r) - choices[z]
    P = sum(value == 1 for value in choices.values())
    N = sum(value == -1 for value in choices.values())
    U = m - 1 - r - P
    assert U >= 0
    return {
        "P": P,
        "U": U,
        "N": N,
        "signed": sum(delta.values()),
        "positive": sum(max(value, 0) for value in delta.values()),
        "negative_magnitude": sum(max(-value, 0) for value in delta.values()),
        "nonzero_delta": [
            {"point": list(z), "delta": delta[z]} for z in sorted(delta) if delta[z]
        ],
    }


def routing_check(B, u, m, r):
    d = len(u)
    G = sum(gamma(z, u, m, r) for z in B)
    for order in (tuple(range(d)), tuple(reversed(range(d)))):
        flow = Counter()
        for z in B:
            a = (0,) * d
            for i in order:
                for _ in range(z[i]):
                    flow[a, i] += 1
                    a = add(a, unit(d, i))
            assert a == z
        value = sum(
            (flow[a, i] - a[i] - 1) * int(f(a, u, m, r) < u[i])
            for a in B
            for i in range(d)
            if add(a, unit(d, i)) in B
        )
        assert value == G


def fiber_check(B, u, m, r):
    d = len(u)
    b, height, C = geometry(B, d)
    records = []
    total = 0
    maximal_total = 0
    for i in range(d):
        fibers = {}
        for z in B:
            key = z[:i] + z[i + 1 :]
            fibers[key] = max(fibers.get(key, -1), z[i])
        for key, L in sorted(fibers.items()):
            p = key[:i] + (0,) * (d - i)
            top = key[:i] + (L,) + key[i:]
            q = f(p, u, m, r)
            s = f(top, u, m, r)
            betas = [
                phi((0,) * i + (h,) + key[i:], u, m) for h in range(L)
            ]
            value = sum(int(q < beta) - int(beta >= m - s) for beta in betas)
            assert abs(value) <= L
            if q + s <= m - 2:
                assert value == sum(q + 1 <= beta <= m - s - 1 for beta in betas)
            elif q + s == m - 1:
                assert value == 0
            else:
                assert value == -sum(m - s <= beta <= q for beta in betas)
            if height[top]:
                assert max(value, 0) <= (L + 1) * height[top]
            else:
                maximal_total += value
            total += value
            if value:
                records.append({
                    "axis": i + 1,
                    "top": list(top),
                    "L": L,
                    "prefix_residue": q,
                    "top_residue": s,
                    "beta": betas,
                    "Psi": value,
                    "top_height": height[top],
                })
    assert total == sum(gamma(z, u, m, r) for z in B)
    return {"G": total, "C": C, "maximal_fiber_sum": maximal_total, "nonzero": records}


def slice_check(D, u, m, s):
    d = len(u)

    def quantities(E, coefficients, target):
        b, h, C = geometry(E, len(coefficients))
        S = sum(f(x, coefficients, m, target) for x in E)
        R = sum(b[x] * f(x, coefficients, m, target) for x in E)
        G = sum(gamma(x, coefficients, m, target) for x in E)
        return S, R, C, G, b, h

    S, R, C, G, b, h = quantities(D, u, s)
    for i in range(d):
        e = unit(d, i)
        upper = {x for x in D if add(x, e) in D}
        base = {x[:i] + x[i + 1 :] for x in D if x[i] == 0}
        tops = {x for x in D if add(x, e) not in D}
        shifted = (s - u[i]) % m
        other_u = u[:i] + u[i + 1 :]
        Sp, Rp, Cp, Gp, bp, hp = quantities(upper, u, shifted)
        Sf, Rf, Cf, Gf, bf, hf = quantities(base, other_u, s)
        St = sum(f(x, u, m, s) for x in tops)
        assert S == Sp + Sf
        assert R == Rp + Rf + St
        assert (d - 1) * S - R == ((d - 1) * Sp - Rp) + ((d - 2) * Sf - Rf) + Sf - St
        extra = sum(h[x] for x in tops)
        for x in base:
            embedded = x[:i] + (0,) + x[i:]
            extra += bf[x] * (h[embedded] - hf[x])
        assert C == Cp + Cf + extra
        assert extra >= 0
        assert all(hp[x] == h[add(x, e)] for x in upper)
        J = len(upper) * int(s < u[i]) - sum(f(x, u, m, s) < u[i] for x in upper)
        assert G == Gp + Gf + J


def chain_case(m, weight, family):
    B = {(j,) for j in range(m)}
    u = (weight % m,)
    distance = apery(m, (weight,))
    assert all(distance[j * weight % m] == j * weight for j in range(m))
    M = max(distance)
    r = M % m
    b, h, C = geometry(B, 1)
    K = sum(b[z] * ((M - weight * z[0]) // m) for z in B)
    R = sum(b[z] * f(z, u, m, r) for z in B)
    H = -R // m
    assert C == K == H == 0
    unit_result = residual(B, u, m, r, False)
    all_result = residual(B, u, m, r, True)
    for result in (unit_result, all_result):
        assert result["signed"] - result["U"] - result["N"] == H
    if family == "unused_slot":
        assert r == 1
        for result in (unit_result, all_result):
            assert result["signed"] == result["positive"] == result["U"] == m - 3
            assert result["P"] == 1 and result["N"] == 0
    else:
        t = (m - 1) // 2
        assert r == 2 and m == 2 * t + 1
        assert unit_result["P"] == 2 and unit_result["U"] == 2 * t - 4
        assert all_result["P"] == t and all_result["U"] == t - 2
        assert unit_result["positive"] == all_result["positive"] == 3 * t - 5
        assert unit_result["negative_magnitude"] == t - 1
        assert all_result["negative_magnitude"] == 2 * t - 3
        assert unit_result["positive"] > C + unit_result["U"] + unit_result["N"]
        assert all_result["positive"] > K + all_result["U"] + all_result["N"]
    routing_check(B, u, m, r)
    fiber_check(B, u, m, r)
    slice_check(B, u, m, r)
    return {
        "family": family, "m": m, "weight": weight, "M": M, "r": r,
        "C": C, "K": K, "H": H, "unit": unit_result, "all_split": all_result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = perf_counter()
    cases = [chain_case(m, 2 * m - 1, "unused_slot") for m in (4, 5, 8, 25)]
    cases += [chain_case(2 * t + 1, 4 * t, "negative_residual") for t in (2, 3, 8, 25)]
    B14 = {(a, b, 0, 0, 0, 0) for a in range(4) for b in range(4 - a)}
    B14 |= {unit(6, i) for i in range(2, 6)}
    weights = (22, 23, 57, 61, 62, 63)
    u = tuple(weight % 14 for weight in weights)
    distance = apery(14, weights)
    assert all(distance[phi(z, u, 14)] == sum(a * b for a, b in zip(z, weights)) for z in B14)
    assert max(distance) == 69
    routing_check(B14, u, 14, 13)
    slice_check(B14, u, 14, 13)
    fiber = fiber_check(B14, u, 14, 13)
    assert fiber["G"] == fiber["maximal_fiber_sum"] == 1
    assert fiber["C"] == 28 and len(fiber["nonzero"]) == 1
    assert fiber["nonzero"][0]["axis"] == 2
    assert fiber["nonzero"][0]["top"] == [1, 2, 0, 0, 0, 0]
    weights83 = (161, 558, 559, 580, 817, 823)
    distance83 = apery(83, weights83)
    B83 = canonical_representatives(83, weights83, distance83)
    u83 = tuple(weight % 83 for weight in weights83)
    M83 = max(distance83)
    r83 = M83 % 83
    routing_check(B83, u83, 83, r83)
    slice_check(B83, u83, 83, r83)
    fiber83 = fiber_check(B83, u83, 83, r83)
    b83, h83, C83 = geometry(B83, 6)
    R83 = sum(b83[z] * f(z, u83, 83, r83) for z in B83)
    K83 = sum(b83[z] * ((M83 - sum(a * b for a, b in zip(z, weights83))) // 83) for z in B83)
    H83 = ((6 - 1) * 83 * 82 // 2 - R83) // 83
    assert C83 == 760 and K83 == 4197 and H83 == -68
    assert fiber83["G"] - (82 - r83) == H83
    partial = {(j,) for j in range(4)}
    slice_check(partial, (4,), 5, 2)
    partial_G = sum(gamma(z, (4,), 5, 2) for z in partial)
    partial_slots = sum(f(z, (4,), 5, 2) <= 1 for z in partial)
    assert partial_G == 2 and partial_slots == 1
    elapsed = perf_counter() - start
    assert elapsed < 15, "Fixed verification exceeded the requested 15-second bound."
    result = {
        "status": "passed",
        "scope": "fixed certificates only; no search",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds": elapsed,
        "chain_cases": cases,
        "fourteen_point_fiber_obstruction": fiber,
        "eighty_three_point_check": {"m": 83, "weights": weights83, "M": M83, "r": r83, "C": C83, "K": K83, "H": H83, "fiber": fiber83},
        "partial_ideal_obstruction": {"m": 5, "u": 4, "r": 2, "G": partial_G, "C": 0, "available_slots": partial_slots},
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "passed", "chain_cases": len(cases), "elapsed_seconds": elapsed}))


if __name__ == "__main__":
    main()
