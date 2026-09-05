#!/usr/bin/env python3
"""Exact verification of a family violating the actual-maximum residue bound.

Standard library only. The general proof is in maximal-residue-counterexample.md.
Finite verification does not replace that proof.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from heapq import heappop, heappush
from itertools import product
import json
from pathlib import Path

Vector = tuple[int, int, int, int]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def dot(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(x * y for x, y in zip(a, b))


def step(x: Vector, i: int, amount: int = 1) -> Vector:
    return tuple(v + (amount if j == i else 0) for j, v in enumerate(x))


def parameters(n: int) -> tuple[int, Vector]:
    if n < 13:
        raise ValueError("the proved family requires n >= 13")
    m = 5 * n + 8
    return m, (m + 1, 12 * n + 21, 22 * n + 36, n * m - 1)


def shape(n: int) -> set[Vector]:
    h = (n + 3, n + 2, n - 4, n - 4, n - 5)
    B = {(x, y, 0, 0) for y in range(5) for x in range(h[y] + 1)}
    B.update((0, y, z, 0) for y in range(4) for z in range(1, 5 - y))
    B.add((0, 0, 0, 1))
    return B


def border_certificate(n: int) -> list[tuple[Vector, Vector, int]]:
    # Each triple is (minimal forbidden exponent, residue representative, gap / m).
    return [
        ((0, 0, 0, 2), (n - 4, 2, 0, 0), n - 1),
        ((0, 0, 1, 1), (n - 4, 3, 0, 0), 1),
        ((0, 0, 5, 0), (4, 0, 0, 0), 18),
        ((0, 1, 0, 1), (0, 0, 1, 0), n - 2),
        ((0, 1, 4, 0), (5, 0, 0, 0), 15),
        ((0, 2, 3, 0), (6, 0, 0, 0), 12),
        ((0, 3, 2, 0), (7, 0, 0, 0), 9),
        ((0, 4, 1, 0), (8, 0, 0, 0), 6),
        ((0, 5, 0, 0), (9, 0, 0, 0), 3),
        ((1, 0, 0, 1), (0, 0, 0, 0), n + 1),
        ((1, 0, 1, 0), (0, 1, 0, 0), 3),
        ((n - 4, 4, 0, 0), (0, 0, 2, 0), n - 3),
        ((n - 3, 2, 0, 0), (0, 0, 0, 1), 2),
        ((n + 3, 1, 0, 0), (0, 0, 4, 0), n - 12),
        ((n + 4, 0, 0, 0), (0, 0, 3, 0), n - 9),
    ]


def shortest_paths(m: int, costs: Vector) -> tuple[list[int], list[Vector]]:
    best: list[tuple[int, Vector] | None] = [None] * m
    zero = (0, 0, 0, 0)
    best[0] = (0, zero)
    heap = [(0, zero, 0)]
    while heap:
        w, x, r = heappop(heap)
        if best[r] != (w, x):
            continue
        for i, a in enumerate(costs):
            s, y = (r + a) % m, step(x, i)
            candidate = (w + a, y)
            if best[s] is None or candidate < best[s]:
                best[s] = candidate
                heappush(heap, (candidate[0], candidate[1], s))
    require(all(v is not None for v in best), "unreachable residue")
    pairs = [v for v in best if v is not None]
    return [w for w, _ in pairs], [x for _, x in pairs]


def verify_case(n: int) -> dict:
    m, costs = parameters(n)
    B = shape(n)
    require(len(B) == m, "wrong cardinality")
    require(all(step(x, i, -1) in B for x in B for i in range(4) if x[i]),
            "not downward closed")
    require({dot(costs, x) % m for x in B} == set(range(m)), "not a residue transversal")
    candidates = {step(x, i) for x in B for i in range(4)} - B
    border = {z for z in candidates if all(step(z, i, -1) in B for i in range(4) if z[i])}
    cert = border_certificate(n)
    require({z for z, _, _ in cert} == border, "incomplete minimal border")
    for z, beta, q in cert:
        require(beta in B and q > 0 and dot(costs, z) - dot(costs, beta) == m * q,
                "invalid strict border reduction")
    values, reps = shortest_paths(m, costs)
    require(set(reps) == B, "shortest paths disagree with explicit shape")
    p = (n - 5, 4, 0, 0)
    M = dot(costs, p)
    require(M == max(values) and all(dot(costs, x) < M for x in B if x != p),
            "designated maximum is not unique")
    require(M == 5 * n * n + 32 * n + 39 and M % m == 4 * n + 7,
            "incorrect maximum formula")
    # Independently locate every coordinate fiber top by walking along that fiber.
    R = [0] * 4
    D = [0] * 4
    K = [0] * 4
    endpoints: Counter[Vector] = Counter()
    for x in B:
        for i in range(4):
            y = x
            while step(y, i) in B:
                y = step(y, i)
            delta = M - dot(costs, y)
            require(delta >= 0, "negative actual deficit")
            R[i] += delta % m
            K[i] += delta // m
            D[i] += delta
            endpoints[y] += 1
    b = {y: sum(y[i] + 1 for i in range(4) if step(y, i) not in B) for y in B}
    require(all(endpoints[y] == b[y] for y in B), "boundary multiplicity mismatch")
    expected_R = [10 * n * n + 43 * n - 3,
                  (5 * n * n + 29 * n + 156) // 2,
                  (25 * n * n + 25 * n - 56) // 2,
                  (25 * n * n + 75 * n + 58) // 2]
    require(R == expected_R, "incorrect directional residue formula")
    Q = 3 * m * (m - 1) // 2
    T = sum(values)
    c = M - m + 1
    g = (T - m * (m - 1) // 2) // m
    L = c - g
    W = 5 * L - c
    require(sum(R) == Q - m, "not an actual-maximum counterexample")
    require(sum(D) == 4 * m * M - 5 * T == sum(R) + m * sum(K), "deficit identity")
    require(c == 5 * n * n + 27 * n + 32, "conductor formula")
    require(g == (5 * n * n + 35 * n + 148) // 2, "genus formula")
    require(L == (5 * n * n + 19 * n - 84) // 2, "left-element formula")
    require(W == (15 * n * n + 41 * n - 484) // 2 == sum(K) - 1 and W > 0,
            "Wilf surplus formula")
    return {"n": n, "m": m, "generators": [m, *costs], "e": 5,
            "M": M, "r": M % m, "p": p, "R": sum(R), "Q": Q,
            "H": 1, "K": sum(K), "D": sum(D), "c": c, "g": g, "L": L, "W": W,
            "per_direction_R": R, "per_direction_K": K, "per_direction_D": D}


def independent_small_check() -> dict:
    # No shortest-path routine or proposed shape is used to reconstruct this case.
    m, costs = parameters(13)
    gens = (m,) + costs
    bound = 1500
    reachable = [False] * (bound + 1)
    reachable[0] = True
    for value in range(1, bound + 1):
        reachable[value] = any(value >= a and reachable[value - a] for a in gens)
    ap = [next(v for v in range(r, bound + 1, m) if reachable[v]) for r in range(m)]
    M = max(ap)
    c = M - m + 1
    require(all(reachable[c:c + m]) and not reachable[c - 1], "conductor check")
    g = sum(not reachable[v] for v in range(c))
    L = sum(reachable[:c])
    factorizations: dict[int, list[Vector]] = {}
    for x in product(*(range(M // a + 1) for a in costs)):
        value = dot(costs, x)
        if value <= M:
            factorizations.setdefault(value, []).append(x)
    require(all(len(factorizations[w]) == 1 for w in ap), "nonunique Apéry factorization")
    B = {factorizations[w][0] for w in ap}
    direct_R = [0] * 4
    for x in B:
        for i in range(4):
            fiber = [y for y in B if all(y[j] == x[j] for j in range(4) if j != i)]
            top = max(fiber, key=lambda y: y[i])
            direct_R[i] += (M - dot(costs, top)) % m
    for index, a in enumerate(gens):
        others = gens[:index] + gens[index + 1:]
        rr = [False] * (a + 1)
        rr[0] = True
        for value in range(1, a + 1):
            rr[value] = any(value >= v and rr[value - v] for v in others)
        require(not rr[a], "redundant generator")
    require((M, c, g, L, direct_R) == (1300, 1228, 724, 504, [2246, 689, 2247, 2629]),
            "independent reconstruction mismatch")
    b = {y: sum(y[i] + 1 for i in range(4) if step(y, i) not in B) for y in B}
    u = tuple(a % m for a in costs)
    base = tuple(m + r for r in u)
    shape_bound = residue_bound = 0
    for y in B:
        extensions = [tuple(a - b for a, b in zip(z, y)) for z in B
                      if all(a >= b for a, b in zip(z, y))]
        shape_bound += b[y] * max(sum(v) for v in extensions)
        residue_bound += b[y] * max(dot(base, v) // m for v in extensions)
    Q = 3 * m * (m - 1) // 2
    all_R = [sum(b[y] * ((r - dot(costs, y)) % m) for y in B) for r in range(m)]
    require((shape_bound, residue_bound) == (958, 960), "extension bound mismatch")
    require([(r, v) for r, v in enumerate(all_R) if v < Q] == [(59, 7811)],
            "unexpected failed target")
    return {"methods": ["additive reachability", "complete factorization enumeration",
                         "direct fiber enumeration", "generator removal tests"],
            "all_apery_factorizations_unique": True, "generators_minimal": True,
            "apery_in_residue_order": ap, "per_direction_R": direct_R,
            "shape_bound": shape_bound, "residue_extension_bound": residue_bound,
            "max_H_over_all_residues": 1, "uniform_same_B_u_W_lower_bound": 959}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-parameter", type=int, default=80)
    parser.add_argument("--extra-parameter", type=int, action="append", default=[])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.max_parameter < 13 or any(n < 13 for n in args.extra_parameter):
        parser.error("all parameters must be >= 13")
    ns = sorted(set(range(13, args.max_parameter + 1)) | set(args.extra_parameter))
    cases = [verify_case(n) for n in ns]
    result = {"script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "finite_checks_only": True, "checked_parameters": ns,
              "case_count": len(cases), "all_passed": True,
              "smallest_member_of_this_family": cases[0],
              "largest_checked_member": cases[-1],
              "independent_n13_check": independent_small_check()}
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
