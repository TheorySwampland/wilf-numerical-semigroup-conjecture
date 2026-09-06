"""Reconstruct exactly three declared cases; no semigroup or parameter search."""

from __future__ import annotations

if not __debug__:
    raise SystemExit("Assertions are required; do not run with -O.")

import hashlib
import heapq
import json
import math
from pathlib import Path
import resource
import time


WORK = Path(__file__).resolve().parent
CPU_LIMIT_SECONDS = 10.0
FIXED_CASES = (
    {
        "name": "chain_h3_nonpair_right_power",
        "generators": (9, 10, 42, 53),
        "conductor": 45,
        "left_composite": (20, 30, 40),
        "chain_generator": 10,
        "epsilon": 1,
        "W": 19,
    },
    {
        "name": "chain_h3_all_right_composites_have_pairs",
        "generators": (9, 10, 41, 52, 53),
        "conductor": 45,
        "left_composite": (20, 30, 40),
        "chain_generator": 10,
        "epsilon": 0,
        "W": 35,
    },
    {
        "name": "outside_chain_two_triples_same_value",
        "generators": (11, 12, 15, 18, 32),
        "conductor": 32,
        "left_composite": (24, 27, 30),
        "chain_generator": None,
        "epsilon": None,
        "W": 28,
    },
)


def ceil_div(value: int, divisor: int) -> int:
    return -((-value) // divisor)


def apery_distances(generators: tuple[int, ...]) -> list[int]:
    m = min(generators)
    infinity = 10**20
    distances = [0] + [infinity] * (m - 1)
    queue = [(0, 0)]
    while queue:
        value, residue = heapq.heappop(queue)
        if distances[residue] != value:
            continue
        for generator in generators:
            candidate = value + generator
            target = candidate % m
            if candidate < distances[target]:
                distances[target] = candidate
                heapq.heappush(queue, (candidate, target))
    assert all(value < infinity for value in distances)
    return distances


def all_factorizations(value: int, atoms: list[int]) -> list[tuple[int, ...]]:
    """All unordered primitive factorizations; no degree bound."""
    found = []

    def visit(remaining: int, start: int, factors: tuple[int, ...]) -> None:
        if remaining == 0:
            found.append(factors)
            return
        for index in range(start, len(atoms)):
            atom = atoms[index]
            if atom > remaining:
                break
            visit(remaining - atom, index, factors + (atom,))

    visit(value, 0, ())
    return found


def reconstruct(case: dict) -> dict:
    generators = case["generators"]
    assert tuple(sorted(set(generators))) == generators
    assert math.gcd(*generators) == 1
    m = generators[0]
    apery = apery_distances(generators)
    c = max(apery) - m + 1
    assert c == case["conductor"] and c > m

    def member(value: int) -> bool:
        return value >= 0 and value >= apery[value % m]

    # Independent integer closure, covering every value used in the report.
    limit = max(c + m, max(generators)) + m
    closure = [False] * (limit + 1)
    closure[0] = True
    for value in range(1, limit + 1):
        closure[value] = any(
            value >= generator and closure[value - generator]
            for generator in generators
        )
    assert all(closure[value] == member(value) for value in range(limit + 1))
    assert not member(c - 1)
    assert all(member(value) for value in range(c, c + m))
    primitive = [
        value
        for value in range(1, c + m)
        if member(value)
        and not any(member(a) and member(value - a) for a in range(1, value))
    ]
    assert tuple(primitive) == generators
    assert apery_distances(tuple(primitive)) == apery
    left = [value for value in range(c) if member(value)]
    left_primitive = [value for value in primitive if value < c]
    atoms = [value for value in left_primitive if value != m]
    left_apery = sorted(value for value in apery if 0 < value < c)
    Z = [value for value in left_apery if value not in primitive]
    assert tuple(Z) == case["left_composite"]
    h = len(Z)
    n, e, p = len(left), len(primitive), len(left_primitive)
    q = ceil_div(c, m)
    rho = q * m - c
    length = {value: ceil_div(c - value, m) for value in left_apery}
    NP = sum(length[value] for value in atoms)
    ND = sum(length[value] for value in Z)
    N = NP + ND
    D = sum(value not in primitive for value in range(c, c + m))
    RP = m - D
    right_composite = sorted(
        value for value in apery if c <= value < c + m and value not in primitive
    )
    factors = {value: all_factorizations(value, primitive) for value in right_composite}
    pairs = {
        value: [factorization for factorization in options if len(factorization) == 2]
        for value, options in factors.items()
    }
    assert all(options for options in factors.values())
    assert all(
        atom in atoms
        for options in factors.values()
        for factorization in options
        for atom in factorization
    )
    assert n == q + N and e == p + RP
    assert D == p + h + len(right_composite)
    W = e * n - c
    assert W == RP * N + p * n - q * D + rho == case["W"]
    gaps = [value for value in range(c) if not member(value)]
    double_gap_count = sum(not member(c - 1 - value) for value in gaps)
    assert double_gap_count == c - 2 * n
    assert W == (e - 2) * n - double_gap_count
    result = {
        "name": case["name"],
        "minimal_generators": primitive,
        "m": m,
        "c": c,
        "e": e,
        "n": n,
        "W": W,
        "q": q,
        "rho": rho,
        "p": p,
        "h": h,
        "R_P": RP,
        "D": D,
        "N_P": NP,
        "N_D": ND,
        "apery_by_residue": apery,
        "left_primitive": left_primitive,
        "left_apery_composite": Z,
        "left_chain_length": length,
        "right_apery_composite": right_composite,
        "right_apery_factorization": factors,
        "double_gap_count": double_gap_count,
    }

    a = case["chain_generator"]
    if a is None:
        assert not any(all(value % atom == 0 for value in Z) for atom in atoms)
        assert not pairs[42]
        assert factors[42] == [(12, 12, 18), (12, 15, 15)]
        assert [value for value in right_composite if not pairs[value]] == [39, 42]
        result["scope"] = "outside theorem: actual left composites are not one primitive's multiples"
        return result

    assert a in atoms and Z == [j * a for j in range(2, h + 2)]
    assert all(
        factorization == (a,) * (h + 2)
        for options in factors.values()
        for factorization in options
        if len(factorization) >= 3
    )
    pair_values = [value for value in right_composite if pairs[value]]
    extra_values = [value for value in right_composite if not pairs[value]]
    epsilon = len(extra_values)
    assert epsilon == case["epsilon"]
    assert extra_values == ([(h + 2) * a] if epsilon else [])
    assert D == p + h + len(pair_values) + epsilon
    chosen = [(value, pairs[value][0]) for value in pair_values]
    chosen_weight = 0
    tail_count = 0
    for value, (u, v) in chosen:
        assert (u, v) != (a, a)
        weight = length[u] + length[v]
        assert weight >= q - 1
        chosen_weight += weight
        if weight == q - 1:
            tail_count += 1
            assert c + m - rho <= value < c + m
    assert tail_count <= rho
    all_pair_weight = sum(
        length[u] + length[v]
        for index, u in enumerate(atoms)
        for v in atoms[index:]
    )
    assert all_pair_weight == p * NP
    assert chosen_weight <= p * NP - 2 * length[a]
    assert q * len(pair_values) <= chosen_weight + tail_count
    assert q * len(pair_values) <= p * NP - 2 * length[a] + rho
    raw_bound = RP * N + p * ND + 2 * length[a] - q * (h + epsilon)
    four_chain_bound = 4 * ND + 2 * length[a] - q * (h + epsilon)
    assert W >= raw_bound >= four_chain_bound
    K, r = divmod(a, m)
    assert K >= 1 and 0 < r < m and q - length[a] <= K + 1
    if epsilon:
        assert c <= (h + 2) * a < c + m
        assert ND >= K * h * (h + 1) // 2
        assert q <= (h + 2) * (K + 1)
        final_bound = h * (h + 1) * (K - 1)
    else:
        u = length[(h + 1) * a]
        assert ND >= h * u + K * h * (h - 1) // 2
        assert q <= u + (h + 1) * (K + 1)
        final_bound = (3 * h + 2) * u + h * (h - 1) * (K - 1)
    assert four_chain_bound >= final_bound >= 0
    result["power_chain_budget"] = {
        "a": a,
        "K": K,
        "epsilon": epsilon,
        "selected_pair": [{"value": value, "pair": pair} for value, pair in chosen],
        "all_pair_weight": all_pair_weight,
        "chosen_pair_weight": chosen_weight,
        "tail_count": tail_count,
        "raw_lower_bound": raw_bound,
        "four_chain_lower_bound": four_chain_bound,
        "final_lower_bound": final_bound,
    }
    if case["name"] == "chain_h3_nonpair_right_power":
        b, d = c - 3, c + m - 1
        assert m == h + 6 and a == m + 1 and c == (h + 2) * m
        assert set(apery) == {j * a for j in range(h + 3)} | {b, a + b, d}
        assert e == 4 and p == 3 and RP == 1 < h
        assert n == (h * h + 5 * h + 8) // 2 and W == h * h + 2 * h + 4
    return result


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (9, 10))
    started_cpu = time.process_time()
    cases = [reconstruct(case) for case in FIXED_CASES]
    elapsed_cpu = time.process_time() - started_cpu
    assert elapsed_cpu < CPU_LIMIT_SECONDS
    source = Path(__file__).read_bytes()
    report = {
        "status": "PASS",
        "scope": "three predeclared examples only; no search and no factorization degree cutoff",
        "cpu_limit_seconds": CPU_LIMIT_SECONDS,
        "elapsed_cpu_seconds": elapsed_cpu,
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "case_count": len(cases),
        "case": cases,
    }
    destination = WORK / "additive-shadow-budget-verification.json"
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "cases": len(cases), "cpu_seconds": elapsed_cpu}))


if __name__ == "__main__":
    main()
