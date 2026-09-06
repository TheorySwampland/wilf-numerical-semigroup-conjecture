"""Four predeclared h=2 Apéry checks; no semigroup or tree search."""

from __future__ import annotations

import hashlib
import heapq
import json
import math
from pathlib import Path
import time


WORK = Path(__file__).resolve().parent
CPU_LIMIT = 10.0
FIXED_CASES = (
    ("two_pure_cubes", (11, 15, 18, 46, 49, 50, 53), 44, "two_pure_cubes"),
    ("mixed_and_pure_cube", (10, 13, 15, 34, 37, 42), 33, "mixed"),
    ("quartic_without_pair", (8, 9, 29, 39), 32, "quartic_extra"),
    ("quartic_with_pair", (7, 8, 13, 19), 26, "left_chain_without_extra"),
)


def ceil_div(x: int, m: int) -> int:
    return -((-x) // m)


def apery(generators: tuple[int, ...]) -> list[int]:
    m = min(generators)
    infinity = 10**30
    distance = [infinity] * m
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        current, residue = heapq.heappop(queue)
        if current != distance[residue]:
            continue
        for generator in generators:
            candidate = current + generator
            target = candidate % m
            if candidate < distance[target]:
                distance[target] = candidate
                heapq.heappush(queue, (candidate, target))
    assert all(value < infinity for value in distance)
    return distance


def all_factorizations(value: int, generators: tuple[int, ...]) -> list[tuple[int, ...]]:
    """All nondecreasing primitive lists, with no imposed degree cutoff."""
    result = []

    def visit(remaining: int, start: int, prefix: tuple[int, ...]) -> None:
        if remaining == 0:
            result.append(prefix)
            return
        for index in range(start, len(generators)):
            generator = generators[index]
            if generator > remaining:
                break
            visit(remaining - generator, index, prefix + (generator,))

    visit(value, 0, ())
    return result


def check_case(name, generators, expected_c, expected_branch):
    assert tuple(sorted(set(generators))) == generators
    assert math.gcd(*generators) == 1
    m = generators[0]
    ap = apery(generators)
    c = max(ap) - m + 1
    assert c == expected_c

    def member(value):
        return value >= 0 and value >= ap[value % m]

    limit = c + m
    closure = [False] * (limit + 1)
    closure[0] = True
    for value in range(1, limit + 1):
        closure[value] = any(
            value >= generator and closure[value - generator]
            for generator in generators
        )
    assert all(member(value) == closure[value] for value in range(limit + 1))
    assert not member(c - 1) and all(member(value) for value in range(c, c + m))
    primitive = tuple(
        value
        for value in range(m, c + m)
        if member(value)
        and not any(member(x) and member(value - x) for x in range(1, value))
    )
    assert primitive == generators
    e = len(primitive)
    left = [value for value in range(c) if member(value)]
    n = len(left)
    left_primitive = [value for value in primitive if value < c]
    p = len(left_primitive)
    atoms = [value for value in left_primitive if value != m]
    left_apery = sorted(value for value in ap if 0 < value < c)
    composites = [value for value in left_apery if value not in primitive]
    assert len(composites) == 2 and p >= 3 and e >= 4
    lengths = {value: ceil_div(c - value, m) for value in left_apery}
    assert all(length >= 1 for length in lengths.values())
    q = ceil_div(c, m)
    rho = q * m - c
    NP = sum(lengths[a] for a in atoms)
    ND = sum(lengths[z] for z in composites)
    N = NP + ND
    assert n == q + N
    right_decomposable = [value for value in range(c, c + m) if value not in primitive]
    D = len(right_decomposable)
    RP = m - D
    right_apery_composite = [
        value for value in right_decomposable if ap[value % m] == value
    ]
    assert D == p + 2 + len(right_apery_composite)
    assert e == p + RP
    W = e * n - c
    assert W == RP * N + p * n - q * D + rho

    factorizations = {value: all_factorizations(value, primitive) for value in ap if value}
    assert all(factorizations.values())
    for value, rows in factorizations.items():
        assert all(m not in row and sum(row) == value for row in rows)
        assert all(len(row) <= (3 if value < c else 4) for row in rows)
    for value in right_apery_composite:
        for row in factorizations[value]:
            assert all(generator in atoms for generator in row)

    right_pairs = {
        value: next((row for row in factorizations[value] if len(row) == 2), None)
        for value in right_apery_composite
    }
    extra = [value for value, pair in right_pairs.items() if pair is None]
    selected_pairs = [(value, pair) for value, pair in right_pairs.items() if pair is not None]
    assert len({pair for _, pair in selected_pairs}) == len(selected_pairs)
    epsilon = len(extra)
    left_triples = [
        row
        for value in composites
        for row in factorizations[value]
        if len(row) == 3
    ]
    branch_data = {}

    if left_triples:
        assert all(len(set(row)) == 1 for row in left_triples)
        a = left_triples[0][0]
        assert composites == [2 * a, 3 * a]
        for value in right_apery_composite:
            for row in factorizations[value]:
                if len(row) >= 3:
                    assert row == (a, a, a, a) and value == 4 * a
        assert set(extra).issubset({4 * a}) and epsilon <= 1
        reserved = [(a, a)]
        K, residue = divmod(a, m)
        assert K >= 1 and 0 < residue < m
        assert lengths[2 * a] >= lengths[3 * a] + K
        assert q - lengths[a] <= K + 1
        bound = RP * N + p * ND + 2 * lengths[a] - q * (2 + epsilon)
        if epsilon:
            assert extra == [4 * a]
            assert c <= 4 * a < c + m
            assert lengths[2 * a] >= 2 * K and lengths[3 * a] >= K
            assert q <= 4 * K + 4
            coarse = RP * N + 3 * (p - 2) * K - 6
            branch = "quartic_extra"
        else:
            coarse = RP * N + (p - 2) * K + 2 * p - 2
            branch = "left_chain_without_extra"
        branch_data.update(a=a, K=K)
    else:
        assert all(len(row) == 2 for value in composites for row in factorizations[value])
        assert all(
            len(row) <= 3
            for value in right_apery_composite
            for row in factorizations[value]
        )
        assert epsilon <= 2
        mixed = [
            row for value in extra for row in factorizations[value]
            if len(row) == 3 and len(set(row)) == 2
        ]
        if mixed:
            row = mixed[0]
            a = next(value for value in row if row.count(value) == 2)
            b = next(value for value in row if value != a)
            assert set(composites) == {2 * a, a + b}
            assert factorizations[2 * a] == [(a, a)]
            assert factorizations[a + b] == [tuple(sorted((a, b)))]
            assert set(extra).issubset({3 * a, 2 * a + b})
            reserved = [(a, a), tuple(sorted((a, b)))]
            K, ra = divmod(a, m)
            J, rb = divmod(b, m)
            assert K >= 1 and J >= 1 and 0 < ra < m and 0 < rb < m
            assert lengths[2 * a] >= J and lengths[a + b] >= K
            assert q - lengths[a] <= K + 1 and q - lengths[b] <= J + 1
            coarse = RP * N + (p - 3) * K + (p - 1) * J - 4
            branch = "mixed"
            branch_data.update(a=a, b=b, K=K, J=J)
        else:
            roots = []
            for value in extra:
                rows = factorizations[value]
                assert all(len(row) == 3 and len(set(row)) == 1 for row in rows)
                a = rows[0][0]
                assert 2 * a in composites
                roots.append(a)
                assert lengths[2 * a] >= a // m
                assert q - lengths[a] <= a // m + 1
            reserved = [
                (value // 2, value // 2) if value // 2 in roots and value % 2 == 0
                else factorizations[value][0]
                for value in composites
            ]
            if epsilon == 2:
                coarse = RP * N + (p - 2) * sum(a // m for a in roots) - 4
                branch = "two_pure_cubes"
            elif epsilon == 1:
                a = roots[0]
                other = next(value for value in composites if value != 2 * a)
                coarse = RP * N + (p - 2) * (a // m) - 2 + (p + 1) * lengths[other] - 1
                branch = "one_pure_cube"
            else:
                coarse = RP * N + (p + 1) * ND - 2
                branch = "no_extra"
            branch_data["cube_roots"] = roots
        reserved_weight = sum(lengths[a] + lengths[b] for a, b in reserved)
        bound = RP * N + p * ND + reserved_weight - q * (2 + epsilon)

    assert branch == expected_branch, (name, branch, expected_branch)
    assert len(set(reserved)) == len(reserved)
    assert {pair for _, pair in selected_pairs}.isdisjoint(reserved)
    reserved_weight = sum(lengths[a] + lengths[b] for a, b in reserved)
    selected_weight = sum(lengths[a] + lengths[b] for _, (a, b) in selected_pairs)
    assert selected_weight <= p * NP - reserved_weight
    exceptional = 0
    for value, (a, b) in selected_pairs:
        weight = lengths[a] + lengths[b]
        assert weight >= q - 1
        if weight == q - 1:
            assert c + m - rho <= value < c + m
            exceptional += 1
    assert exceptional <= rho
    assert q * len(selected_pairs) <= p * NP - reserved_weight + rho
    assert W >= bound >= coarse >= 0

    # Independently select all permitted P-P/P-D pairs for the general identity.
    allowed = [
        (a, b)
        for index, a in enumerate(atoms)
        for b in atoms[index:]
    ] + [(a, z) for a in atoms for z in composites]
    total_weight = sum(lengths[a] + lengths[b] for a, b in allowed)
    assert total_weight == p * N + 2 * NP - ND
    selected_general = []
    for value in right_apery_composite:
        pair = next((pair for pair in allowed if sum(pair) == value), None)
        assert pair is not None
        selected_general.append((value, pair))
    assert len({pair for _, pair in selected_general}) == len(selected_general)
    U = total_weight - sum(lengths[a] + lengths[b] for _, (a, b) in selected_general)
    V = sum(max(0, lengths[a] + lengths[b] - q) for _, (a, b) in selected_general)
    bad = sum(lengths[a] + lengths[b] == q - 1 for _, (a, b) in selected_general)
    assert U >= 0 and V >= 0 and bad <= rho
    raw_general_bound = RP * N + ND - 2 * (NP + q)
    assert W == raw_general_bound + U + V + rho - bad
    double_gaps = [x for x in range(c) if not member(x) and not member(c - 1 - x)]
    assert len(double_gaps) == c - 2 * n
    assert (e - 2) * n - len(double_gaps) == W

    return {
        "name": name, "minimal_generators": primitive, "m": m, "c": c,
        "e": e, "n": n, "W": W, "p": p, "q": q, "rho": rho,
        "apery_by_residue": ap, "left_apery_composite": composites,
        "left_chain_lengths": lengths, "N_P": NP, "N_D": ND, "N": N,
        "D": D, "right_primitive_count": RP,
        "all_nonzero_apery_primitive_factorizations": factorizations,
        "right_apery_composite": right_apery_composite,
        "selected_right_pairs": selected_pairs, "extra": extra, "epsilon": epsilon,
        "reserved_left_pairs": reserved, "reserved_chain_weight": reserved_weight,
        "pair_budget_lower_bound": bound, "nonnegative_lower_bound": coarse,
        "proof_branch": branch, "branch_parameter": branch_data,
        "general_budget": {
            "allowed_pair_chain_weight": total_weight,
            "selected_pairs": selected_general, "unused_weight": U,
            "positive_excess": V, "exceptional_count": bad,
            "raw_lower_bound": raw_general_bound,
            "identity_value": raw_general_bound + U + V + rho - bad,
        },
        "double_gap_count": len(double_gaps),
    }


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    started = time.process_time()
    cases = []
    for case in FIXED_CASES:
        cases.append(check_case(*case))
        assert time.process_time() - started < CPU_LIMIT
    elapsed = time.process_time() - started
    report = {
        "scope": "Four predeclared h=2 semigroups, one run; no parameter, semigroup or tree search.",
        "case_count": len(cases), "cpu_seconds": elapsed, "cpu_limit_seconds": CPU_LIMIT,
        "source_sha256": {
            name: hashlib.sha256((WORK / name).read_bytes()).hexdigest()
            for name in ("additive-two-composite-check.py", "additive-cover-budget.md", "modular-proof.md")
        },
        "case": cases,
    }
    output = WORK / "additive-two-composite-verification.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "case_count": len(cases), "cpu_seconds": elapsed,
        "summary": [
            {key: case[key] for key in (
                "name", "m", "c", "e", "n", "W", "p", "epsilon",
                "proof_branch", "pair_budget_lower_bound", "nonnegative_lower_bound"
            )}
            for case in cases
        ],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
