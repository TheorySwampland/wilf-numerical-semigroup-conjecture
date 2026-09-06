"""Check two predeclared semigroups and both declared shared-top assignments."""

from __future__ import annotations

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


WORK = Path(__file__).resolve().parent
CPU_LIMIT_SECONDS = 10.0
FIXED_CASES = (
    {
        "name": "two_axes_below_half_density_with_both_right_branches",
        "generators": (14, 15, 27, 106),
        "apery": (0, 15, 30, 45, 60, 75, 90, 105, 106, 121, 108, 81, 54, 27),
        "conductor": 108,
        "left_composite": (30, 45, 54, 60, 75, 81, 90, 105),
        "n": 49,
        "W": 88,
        "assignments": ({15: (30, 45, 60, 75, 90, 105), 27: (54, 81)},),
        "right_owner": {108: 27},
        "chain_bounds": ((62, 20),),
    },
    {
        "name": "shared_left_top_in_both_ownerships",
        "generators": (10, 12, 18, 41, 43, 45, 47, 49),
        "apery": (0, 41, 12, 43, 24, 45, 36, 47, 18, 49),
        "conductor": 40,
        "left_composite": (24, 36),
        "n": 13,
        "W": 64,
        "assignments": ({12: (24, 36)}, {12: (24,), 18: (36,)}),
        "right_owner": {},
        "chain_bounds": ((10, 8), (16, 13)),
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
    """All unordered primitive factorizations; no degree cutoff."""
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
    assert tuple(apery) == case["apery"]
    A = set(apery)
    c = max(apery) - m + 1
    assert c == case["conductor"] and c > m

    def member(value: int) -> bool:
        return value >= 0 and value >= apery[value % m]

    # Independent integer closure on a fixed interval covering this example.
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
    left = [value for value in range(c) if member(value)]
    left_primitive = [value for value in primitive if value < c]
    atoms = [value for value in left_primitive if value != m]
    left_apery = sorted(value for value in apery if 0 < value < c)
    Z = [value for value in left_apery if value not in primitive]
    assert tuple(Z) == case["left_composite"]
    h, n, e, p = len(Z), len(left), len(primitive), len(left_primitive)
    q = ceil_div(c, m)
    rho = q * m - c
    length = {value: ceil_div(c - value, m) for value in left_apery}
    NP = sum(length[value] for value in atoms)
    ND = sum(length[value] for value in Z)
    N = NP + ND
    D = sum(value not in primitive for value in range(c, c + m))
    RP = m - D
    R = sorted(value for value in apery if value >= c and value not in primitive)
    assert n == q + N == case["n"] and e == p + RP
    assert D == p + h + len(R)
    W = e * n - c
    assert W == RP * N + p * n - q * D + rho == case["W"]
    assert e >= 4

    # Enumerate every factorization of every positive Apéry value, not one word.
    factors = {
        value: all_factorizations(value, primitive)
        for value in sorted(A - {0})
    }
    assert all(factors.values())
    assert all(m not in factorization for options in factors.values() for factorization in options)
    assert all(
        u + v not in set(left_apery)
        for index, u in enumerate(atoms)
        for v in atoms[index + 1 :]
    )
    assert all(
        len(set(factorization)) == 1
        for value in left_apery
        for factorization in factors[value]
    )
    assert all(
        len(set(factorization)) == 1
        for options in factors.values()
        for factorization in options
        if len(factorization) >= 3
    )
    pure_chains = {
        atom: tuple(value for value in Z if (atom,) * (value // atom) in factors[value])
        for atom in atoms
        if 2 * atom in Z
    }
    for atom, values in pure_chains.items():
        assert values == tuple(j * atom for j in range(2, len(values) + 2))
    shared = {
        value: [atom for atom, values in pure_chains.items() if value in values]
        for value in Z
        if sum(value in values for values in pure_chains.values()) > 1
    }
    assert all(
        pure_chains[atom][-1] == value
        for value, owners in shared.items()
        for atom in owners
    )

    # Pairs are actual elements with PP / PD role tags, not factorization words.
    pool = [
        ("PP", u, v)
        for index, u in enumerate(atoms)
        for v in atoms[index:]
    ] + [("PD", u, z) for u in atoms for z in Z]
    assert len(pool) == len(set(pool))
    weight = {pair: length[pair[1]] + length[pair[2]] for pair in pool}
    fibers = {}
    for pair in pool:
        fibers.setdefault(pair[1] + pair[2], []).append(pair)
    T = sum(weight.values())
    assert T == p * NP + h * NP + (p - 1) * ND == p * N + h * NP - ND
    assert all(fibers.get(value) for value in Z + R)
    QL = sum(weight[pair] for value in Z for pair in fibers[value])
    bad_weight = sum(weight[pair] for pair in pool if pair[1] + pair[2] not in A)
    omega = bad_weight + sum(
        sum(weight[pair] for pair in fibers[value])
        - max(weight[pair] for pair in fibers[value])
        for value in R
    )
    for value, pairs in fibers.items():
        base = ceil_div(2 * c - value, m)
        assert all(weight[pair] in (base, base + 1) for pair in pairs)
        assert sum(weight[pair] for pair in pairs) - max(weight[pair] for pair in pairs) >= (len(pairs) - 1) * base
        if value in R:
            assert base >= q - 1
    Epar = sum((len(fibers[value]) - 1) * (q + length[value] - 1) for value in Z)
    eta = [
        weight[pair] - q - length[value] + 1
        for value in Z
        for pair in fibers[value]
    ]
    assert all(value in (0, 1, 2) for value in eta)
    assert rho != 0 or all(value in (1, 2) for value in eta)
    Hround = sum(eta)
    assert QL == h * (q - 1) + ND + Epar + Hround
    selection_records = []
    for chosen in itertools.product(*(fibers[value] for value in R)):
        assert len(set(chosen)) == len(R)
        selected_weight = sum(weight[pair] for pair in chosen)
        U = T - selected_weight
        V = sum(max(weight[pair] - q, 0) for pair in chosen)
        b = sum(weight[pair] == q - 1 for pair in chosen)
        assert all(weight[pair] >= q - 1 for pair in chosen)
        assert all(
            c + m - rho <= pair[1] + pair[2] < c + m
            for pair in chosen
            if weight[pair] == q - 1
        )
        assert b <= rho
        assert q * len(R) == T - U - V + b
        fiber_remainder = bad_weight + sum(
            sum(weight[pair] for pair in fibers[value]) - weight[selected]
            for value, selected in zip(R, chosen)
        )
        assert U - QL == fiber_remainder >= omega >= 0
        assert W == RP * N + ND - h * (NP + q) + QL + (U - QL) + V + rho - b
        assert W == (RP - h) * NP + (RP + 2) * ND - h + Epar + Hround + (U - QL) + V + rho - b
        selection_records.append({"chosen": chosen, "U_minus_Q_L": U - QL, "V": V, "b": b})
    assert min(record["U_minus_Q_L"] for record in selection_records) == omega

    pair_values = [value for value in R if any(len(option) == 2 for option in factors[value])]
    extra_values = [value for value in R if value not in pair_values]
    assert set(extra_values) == set(case["right_owner"])
    selected_PP = [next(pair for pair in fibers[value] if pair[0] == "PP") for value in pair_values]
    selected_PP_weight = sum(weight[pair] for pair in selected_PP)
    PP_tail = sum(weight[pair] == q - 1 for pair in selected_PP)
    assert PP_tail <= rho
    assert all(weight[pair] >= q - 1 for pair in selected_PP)
    assert q * len(pair_values) <= selected_PP_weight + PP_tail
    assert sum(weight[pair] for pair in pool if pair[0] == "PP") == p * NP
    assert D == p + h + len(pair_values) + len(extra_values)
    assignment_records = []
    for assignment_index, assignment in enumerate(case["assignments"]):
        assigned_values = [value for values in assignment.values() for value in values]
        assert len(assigned_values) == len(set(assigned_values)) == h
        assert sorted(assigned_values) == Z
        for atom, values in pure_chains.items():
            assigned = assignment.get(atom, ())
            assert assigned == values or (values[-1] in shared and assigned == values[:-1])
        assert sum(sum(length[value] for value in values) for values in assignment.values()) == ND
        epsilon = {atom: 0 for atom in assignment}
        for value, atom in case["right_owner"].items():
            assert atom in assignment
            assert assignment[atom] == pure_chains[atom]
            assert pure_chains[atom][-1] not in shared
            assert (atom,) * (value // atom) in factors[value]
            assert value == (len(assignment[atom]) + 2) * atom
            epsilon[atom] += 1
        assert all(value in (0, 1) for value in epsilon.values())
        cross_pairs = [
            ("PD", other, value)
            for atom, values in assignment.items()
            for value in values
            for other in atoms
            if other != atom
        ]
        assert len(cross_pairs) == len(set(cross_pairs))
        assert all(pair in weight and pair[1] + pair[2] not in A for pair in cross_pairs)
        cross_weight = sum(weight[pair] for pair in cross_pairs)
        assert cross_weight == h * NP - sum(len(values) * length[atom] for atom, values in assignment.items()) + (p - 2) * ND
        assert all(record["U_minus_Q_L"] >= cross_weight for record in selection_records)
        retained_diagonals = [("PP", atom, atom) for atom in assignment]
        assert all(pair not in selected_PP and pair[1] + pair[2] in Z for pair in retained_diagonals)
        retained_weight = 2 * sum(length[atom] for atom in assignment)
        assert selected_PP_weight <= p * NP - retained_weight
        assert q * len(pair_values) <= p * NP - retained_weight + rho
        raw_bound = RP * N + p * ND + retained_weight - q * (h + len(extra_values))
        four_bound = 4 * ND + retained_weight - q * (h + len(extra_values))
        assert W >= raw_bound >= four_bound
        chains = []
        for atom, values in assignment.items():
            t = len(values)
            assert t >= 1 and values == tuple(j * atom for j in range(2, t + 2))
            K, residue = divmod(atom, m)
            ell = length[atom]
            chain_ND = sum(length[value] for value in values)
            eps = epsilon[atom]
            assert K >= 1 and 0 < residue < m and q - ell <= K + 1
            chain_bound = 4 * chain_ND + 2 * ell - q * (t + eps)
            if eps:
                assert c <= (t + 2) * atom < c + m
                assert chain_ND >= K * t * (t + 1) // 2
                assert q <= (t + 2) * (K + 1)
                final_bound = t * (t + 1) * (K - 1)
                branch = "right_nonpair_power"
            elif t >= 2:
                u = length[(t + 1) * atom]
                assert u >= 1
                assert chain_ND >= t * u + K * t * (t - 1) // 2
                assert q <= u + (t + 1) * (K + 1)
                final_bound = (3 * t + 2) * u + t * (t - 1) * (K - 1)
                branch = "no_assigned_right_nonpair_t_at_least_two"
            else:
                assert 2 * ell >= q + length[2 * atom] - 1
                final_bound = 5 * length[2 * atom] - 1
                assert final_bound >= 4
                branch = "no_assigned_right_nonpair_t_one"
            assert chain_bound >= final_bound >= 0
            chains.append({"atom": atom, "values": values, "h_a": t, "N_D_a": chain_ND, "lambda_a": ell, "epsilon_a": eps, "branch": branch, "four_chain_bound": chain_bound, "final_bound": final_bound})
        assert sum(chain["four_chain_bound"] for chain in chains) == four_bound
        final_total = sum(chain["final_bound"] for chain in chains)
        assert (four_bound, final_total) == case["chain_bounds"][assignment_index]
        assignment_records.append({"assignment": assignment, "cross_PD_weight": cross_weight, "retained_PP_weight": retained_weight, "raw_bound": raw_bound, "four_chain_bound": four_bound, "final_bound": final_total, "chain": chains})
    if case["name"] == "two_axes_below_half_density_with_both_right_branches":
        assert RP == 0 < h == 8 and e == 4 < m / 2
        assert NP == 14 and ND == 27 and q == 8 and rho == 4
        assert not any(all(value % atom == 0 for value in Z) for atom in atoms)
        assert pair_values == [121] and extra_values == [108]
    else:
        assert shared == {36: [12, 18]}
        assert p == 3 and RP == 5 and h == 2 and NP == 6 and ND == 3
        assert not R and not pair_values and not extra_values
    return {
        "name": case["name"], "minimal_generators": primitive,
        "m": m, "c": c, "e": e, "n": n, "W": W, "q": q, "rho": rho,
        "p": p, "h": h, "R_P": RP, "D": D, "N_P": NP, "N_D": ND,
        "apery_by_residue": apery, "left_primitive": left_primitive,
        "left_apery_composite": Z, "left_chain_length": length,
        "all_positive_apery_factorizations": factors, "pure_left_chain": pure_chains,
        "shared_left_top": shared, "right_apery_composite": R,
        "right_pair_value": pair_values, "right_nonpair_value": extra_values,
        "allowed_pair_count": len(pool), "T": T, "Q_L": QL,
        "E_par": Epar, "H_round": Hround,
        "non_apery_pair_weight": bad_weight, "Omega": omega,
        "all_right_pair_selections": selection_records,
        "assignment": assignment_records,
    }


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (9, 10))
    started_cpu = time.process_time()
    cases = [reconstruct(case) for case in FIXED_CASES]
    elapsed_cpu = time.process_time() - started_cpu
    assert elapsed_cpu < CPU_LIMIT_SECONDS
    report = {
        "status": "PASS",
        "scope": "exactly two predeclared semigroups and two predeclared ownerships for the second; no parameter search; all positive Apery factorizations without degree cutoff",
        "not_checked_by_program": "the general exchange-forest proof and theorem outside the two fixed semigroups; these require paper review",
        "cpu_limit_seconds": CPU_LIMIT_SECONDS,
        "elapsed_cpu_seconds": elapsed_cpu,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "case_count": len(cases),
        "case": cases,
    }
    destination = WORK / "additive-capacity-verification.json"
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "cases": len(cases), "cpu_seconds": elapsed_cpu}))


if __name__ == "__main__":
    main()
