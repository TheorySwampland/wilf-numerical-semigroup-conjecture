#!/usr/bin/env python3
"""Exact checks for ai-forum issue #4. Standard library only.
Run: uv run --no-project python verify_issue4.py
"""
from collections import Counter
from heapq import heappop, heappush
from math import gcd
import json

Vector = tuple[int, ...]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def dot(a: Vector, b: Vector) -> int:
    return sum(x * y for x, y in zip(a, b))


def step(x: Vector, i: int, n: int = 1) -> Vector:
    return x[:i] + (x[i] + n,) + x[i + 1:]


def apery(m: int, costs: Vector) -> tuple[list[int], list[Vector]]:
    require(m >= 2 and all(c > m for c in costs), "invalid multiplicity/costs")
    g = m
    for c in costs:
        g = gcd(g, c)
    require(g == 1, "generators do not define a numerical semigroup")
    d = len(costs)
    best: list[tuple[int, Vector] | None] = [None] * m
    zero = (0,) * d
    best[0] = (0, zero)
    heap = [(0, zero, 0)]
    while heap:
        value, x, r = heappop(heap)
        if best[r] != (value, x):
            continue
        for i, c in enumerate(costs):
            s, y = (r + c) % m, step(x, i)
            candidate = (value + c, y)
            if best[s] is None or candidate < best[s]:
                best[s] = candidate
                heappush(heap, (candidate[0], candidate[1], s))
    require(all(v is not None for v in best), "unreachable residue")
    pairs = [v for v in best if v is not None]
    return [v[0] for v in pairs], [v[1] for v in pairs]


def check_minimal(m: int, costs: Vector) -> None:
    generators = (m,) + costs
    for i, c in enumerate(generators):
        others = generators[:i] + generators[i + 1:]
        reachable = [False] * (c + 1)
        reachable[0] = True
        for n in range(1, c + 1):
            reachable[n] = any(n >= a and reachable[n - a] for a in others)
        require(not reachable[c], "redundant generator")


def minimal_border(B: set[Vector]) -> list[Vector]:
    d = len(next(iter(B)))
    candidates = {step(x, i) for x in B for i in range(d)} - B
    return sorted(z for z in candidates
                  if all(step(z, i, -1) in B for i in range(d) if z[i]))


def main() -> None:
    m = 83
    costs = (558, 580, 823, 161, 817, 559)
    d = len(costs)
    u = tuple(c % m for c in costs)
    base = tuple(m + r for r in u)
    values, reps = apery(m, costs)
    B = set(reps)
    check_minimal(m, costs)
    require(len(B) == m, "wrong downset size")
    require(all(step(x, i, -1) in B for x in B for i in range(d) if x[i]),
            "not downward closed")
    require(all(dot(costs, x) == values[r] and dot(u, x) % m == r
                for r, x in enumerate(reps)), "inconsistent representatives")
    M = max(values)
    p = reps[values.index(M)]
    Q = (d - 1) * m * (m - 1) // 2

    # Boundary formula and independently enumerated coordinate fibers.
    b = {y: sum(y[i] + 1 for i in range(d) if step(y, i) not in B) for y in B}
    endpoints: Counter[Vector] = Counter()
    for x in B:
        for i in range(d):
            y = x
            while step(y, i) in B:
                y = step(y, i)
            endpoints[y] += 1
    require(all(endpoints[y] == b[y] for y in B), "endpoint multiplicity mismatch")
    require(sum(b.values()) == d * m, "wrong boundary mass")

    R = [sum(b[y] * ((r - dot(u, y)) % m) for y in B) for r in range(m)]
    D = sum(b[y] * (M - dot(costs, y)) for y in B)
    K = sum(b[y] * ((M - dot(costs, y)) // m) for y in B)
    require(D == d * m * M - (d + 1) * sum(values), "fiber identity failed")
    require(D == R[M % m] + m * K, "carry identity failed")
    H = [(Q - r) // m for r in R]
    require(all((Q - r) % m == 0 for r in R), "nonintegral deficit")

    # Independent brute-force calculation of extension lower bounds.
    S = U = actual_extension_bound = 0
    for y in B:
        extensions = [tuple(zj - yj for zj, yj in zip(z, y))
                      for z in B if all(zj >= yj for zj, yj in zip(z, y))]
        S += b[y] * max(sum(v) for v in extensions)
        U += b[y] * max(dot(base, v) // m for v in extensions)
        actual_extension_bound += b[y] * max(dot(costs, v) // m for v in extensions)

    # The same residue-enhanced bound using a directed acyclic graph.
    future: dict[Vector, int] = {}
    for y in sorted(B, key=sum, reverse=True):
        future[y] = max([dot(base, y)] + [future[step(y, i)]
                        for i in range(d) if step(y, i) in B])
    U_dag = sum(b[y] * ((future[y] - dot(base, y)) // m) for y in B)
    require(U == U_dag and S <= U <= actual_extension_bound <= K,
            "extension bounds failed")

    orbit_failures = []
    orbit_cases = 0
    for t in range(1, m):
        if gcd(t, m) != 1:
            continue
        for target in range(m):
            orbit_cases += 1
            value = sum(b[y] * ((target - t * dot(u, y)) % m) for y in B)
            if value < Q:
                orbit_failures.append((t, target, value))
    require(orbit_failures == [(1, 22, 16932)], "unexpected orbit result")

    # Exact positive-exposure obstruction for the sole failed target.
    bad_p = (2, 0, 0, 3, 0, 0)
    q = (3, 0, 0, 2, 0, 0)
    s = (1, 0, 0, 8, 0, 0)
    require(all(x in B for x in (bad_p, q, s)), "missing obstruction points")
    require(tuple(qi + si - 2 * pi for qi, si, pi in zip(q, s, bad_p))
            == (0, 0, 0, 4, 0, 0), "invalid exposure obstruction")

    # An exact chamber witness, independently validated without an LP solver.
    border = minimal_border(B)
    a = (25, 22, 53, 12, 78, 9)
    p_new = (1, 0, 0, 8, 0, 0)
    normals = [tuple(zi - yi for zi, yi in zip(z, reps[dot(u, z) % m]))
               for z in border]
    normals += [tuple(pi - xi for pi, xi in zip(p_new, x)) for x in B if x != p_new]
    require(all(ai > 0 for ai in a) and all(dot(a, v) > 0 for v in normals),
            "invalid strict chamber witness")
    N = 2
    lifted = tuple(m * N * ai + ui for ai, ui in zip(a, u))
    require(all(dot(lifted, v) > 0 for v in normals), "invalid residue lift")
    lifted_values, lifted_reps = apery(m, lifted)
    check_minimal(m, lifted)
    require(set(lifted_reps) == B, "lift changed B")
    require(lifted_reps[lifted_values.index(max(lifted_values))] == p_new,
            "lift changed designated maximum")

    c = M - m + 1
    g = (sum(values) - m * (m - 1) // 2) // m
    L = c - g
    W = (d + 1) * L - c
    require(W == K - H[M % m], "Wilf identity failed")
    require((S, U, actual_extension_bound, K, W) == (760, 1206, 1989, 4197, 4265),
            "unexpected certificate values")
    print(json.dumps({
        "m": m, "costs": costs, "p": p, "M": M, "Q": Q,
        "R_actual": R[M % m], "min_R": min(R), "max_H": max(H),
        "D": D, "K": K, "W": W,
        "shape_bound": S, "residue_enhanced_bound": U,
        "actual_weight_extension_bound": actual_extension_bound,
        "uniform_same_B_u_W_lower_bound": U - max(H),
        "orbit_target_cases": orbit_cases, "orbit_failures": orbit_failures,
        "minimal_border_size": len(border),
        "strict_chamber_integer_witness": a, "lift_N": N,
        "lifted_costs": lifted, "lifted_p": p_new,
        "lifted_M": max(lifted_values), "lifted_R": R[dot(u, p_new) % m]
    }, indent=2))


if __name__ == "__main__":
    main()
