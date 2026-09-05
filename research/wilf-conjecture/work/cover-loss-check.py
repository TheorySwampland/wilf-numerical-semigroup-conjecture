#!/usr/bin/env python3
"""Check fixed instances of the analytic cover-loss families; do not search."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from verify_semigroup import Semigroup


def factorizations(value: int, generator: tuple[int, ...]) -> set[tuple[int, ...]]:
    if len(generator) == 1:
        return {(value // generator[0],)} if value % generator[0] == 0 else set()
    return {
        (coefficient, *tail)
        for coefficient in range(value // generator[0] + 1)
        for tail in factorizations(value - coefficient * generator[0], generator[1:])
    }


def check_unbounded_basis(parameter: int, deadline: float) -> dict:
    n = parameter
    a, b, c, d = n * (n - 1), n * n - 1, n * (n + 1), n * n + 2 * n - 1
    original = Semigroup.from_generators((a, b, c, d))
    assert original.generators == (a, b, c, d)
    values = [(n + 1 - j) * a + j * c for j in range(n - 1)]
    for j, value in enumerate(values):
        if perf_counter() > deadline:
            raise TimeoutError("Fixed family verification exceeded its time cap")
        assert value == (n - j) * b + j * d
        expected = {(n + 1 - j, 0, j, 0), (0, n - j, 0, j)}
        if j == 0:
            expected.add((0, 0, n - 1, 0))
        assert factorizations(value, (a, b, c, d)) == expected
        assert value - a in original and value - b in original
        assert not any(
            value - p - a in original and value - p - b in original
            for p in original.generators
        )
    h = 2 * values[-1] + 3
    lifted = Semigroup.from_generators((2 * a, 2 * b, 2 * c, 2 * d, h))
    assert lifted.e == 5
    p, q = 2 * a, 2 * b
    start = {
        max(p + lifted.apery[(r - p) % lifted.m],
            q + lifted.apery[(r - q) % lifted.m])
        for r in range(lifted.m)
    }
    ideal_basis = {
        value for value in start
        if not any(value != other and value - other in lifted for other in start)
    }
    surviving_global_basis = {1 + value for value in ideal_basis if 1 + value not in lifted}
    all_future = {1 + value for value in start if 1 + value not in lifted}
    local_minimal = {
        value for value in all_future
        if not any(value != other and value - other in lifted for other in all_future)
    }
    expected_future = {1 + 2 * value for value in values}
    assert local_minimal == surviving_global_basis
    assert expected_future <= local_minimal
    assert all(value < h for value in expected_future)
    return {
        "N": n, "generator": list(lifted.generators), "embedding_dimension": lifted.e,
        "guaranteed_future_count": n - 1, "actual_future_count": len(local_minimal),
        "global_ideal_basis_count": len(ideal_basis),
        "guaranteed_future_gap": sorted(expected_future),
        "factorization_lists_and_minimality_checked": True,
        "global_basis_survival_identity_checked": True,
    }


def check_resonance(r: int, deadline: float) -> dict:
    m = r * r + r - 1
    a, b, c = 2 * m - r, 2 * m - r + 1, 2 * m + 1
    s = Semigroup.from_generators((m, a, b, c))
    assert s.e == 4
    height = []
    for residue in range(m):
        if residue <= r - 1:
            height.append(2 * residue)
        elif residue <= 2 * r - 2:
            height.append(2 * r - 1)
        else:
            k = (m - residue + r - 1) // r
            v = r * k - (m - residue)
            height.append(2 * max(k, v) - 1)
    assert tuple(m * q + residue for residue, q in enumerate(height)) == s.apery
    top = (r - 1) * c
    high = [top + j for j in range(1, r)]
    low_reverse = [top - m - r * i for i in range(r - 1)]
    low = list(reversed(low_reverse))
    pf = low + high
    assert tuple(pf) == s.pseudofrobenius
    assert s.c == 2 * r**3 - 2 * r + 1
    assert 3 * s.L == r * (2 * r * r + 1)
    assert 3 * s.wilf == 2 * r**3 + 10 * r - 3

    def support(x: int) -> set[int]:
        return {f for f in pf if f - x in s}

    hole_gap = []
    for k in range(r - 3):
        x = (k + 3) * r + 1
        assert 0 < x < m
        expected = set(pf) - {low[k + 1], low[k + 2]}
        actual = support(x)
        assert actual == expected
        components = sum(
            f in actual and (i == 0 or pf[i - 1] not in actual)
            for i, f in enumerate(pf)
        )
        assert components == 2
        hole_gap.append(x)

    patch_count = 0
    for size in range(4, r - 1):
        for offset in range(2, size - 1):
            if perf_counter() > deadline:
                raise TimeoutError("Fixed family verification exceeded its time cap")
            x = top - size * a - offset
            assert x not in s
            prefix = {top + j for j in range(1, size - offset + 1)}
            tail = {top + j for j in range(r - offset, r)}
            other = {top - m - r * i for i in range(r + 1 - size, r - 1)}
            expected = prefix | tail | other
            assert support(x) == expected
            first_other = top - m - r * (r + 1 - size)
            first_tail = top + r - offset
            expected_child = {
                a: expected - {top + size - offset, first_other},
                b: expected - {first_tail, first_other},
                m: tail | other,
                c: (tail - {first_tail}) | other,
            }
            for p, target in expected_child.items():
                assert x + p not in s and support(x + p) == target
            assert set.intersection(*expected_child.values())
            assert len(expected) == 2 * size - 2
            assert max(map(len, expected_child.values())) == 2 * size - 4
            assert support(x + b) | support(x + m) == support(x)
            assert support(x + b) & support(x + m) == support(x + b + m)
            patch_count += 1
    assert patch_count == max(0, (r - 5) * (r - 4) // 2)
    return {
        "r": r, "generator": list(s.generators), "conductor": s.c,
        "left_count": s.L, "wilf": s.wilf, "type": len(pf),
        "ordered_path_disconnected_support_gap": hole_gap,
        "weight_budget_loss_patch_count": patch_count,
        "guaranteed_weight_budget_total_loss": 2 * patch_count,
        "exact_apery_pf_and_support_formula_checked": True,
        "scope_note": "The patch concerns nonnegative singleton-weight budgets, not the upgraded two-sided certificate.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=10)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("cover-loss-verification.json"))
    args = parser.parse_args()
    if not __debug__:
        parser.error("Python optimization would disable the mathematical assertions")
    if not 0 < args.seconds <= 10:
        parser.error("--seconds must lie in (0, 10]")
    started = perf_counter()
    deadline = started + args.seconds
    result = {
        "status": "passed", "seconds_limit": args.seconds,
        "scope": "Six fixed instances of proved families, not a counterexample search",
        "unbounded_basis": [check_unbounded_basis(n, deadline) for n in (4, 6, 8)],
        "resonance": [check_resonance(r, deadline) for r in (4, 9, 13)],
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "helper_sha256": sha256(Path(__file__).with_name("verify_semigroup.py").read_bytes()).hexdigest(),
    }
    result["elapsed_seconds"] = perf_counter() - started
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"], "elapsed_seconds": result["elapsed_seconds"],
        "future_count": [row["actual_future_count"] for row in result["unbounded_basis"]],
        "patch_count": [row["weight_budget_loss_patch_count"] for row in result["resonance"]],
    }, indent=2))


if __name__ == "__main__":
    main()
