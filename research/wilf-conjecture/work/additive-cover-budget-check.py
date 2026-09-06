"""Fixed reconstruction of the direct additive budgets; no semigroup search."""

from __future__ import annotations

import hashlib
import heapq
import json
import math
from pathlib import Path
import time


CPU_LIMIT_SECONDS = 10.0
WORK = Path(__file__).resolve().parent
FIXED_CASES = (
    ("natural", (1,), 0),
    ("ordinary", (5, 6, 7, 8, 9), 5),
    ("empty_nonzero_left_apery", (5, 16, 17, 18, 19), 15),
    ("primitive_left_shifted_window", (6, 10, 11, 15), 20),
    ("primitive_left_deep_conductor", (6, 9, 52, 56), 60),
    ("primitive_left_four_layers", (10, 21, 22, 27, 33, *range(40, 50)), 40),
    ("two_left_primitive_long_chain", (5, 7), 24),
    ("one_left_composite_two_generators", (4, 7), 18),
    ("one_left_composite_mixed", (6, 9, 16, *range(30, 36)), 30),
    ("one_left_composite_square_without_cube", (8, 11, 18, *range(24, 32)), 24),
    ("one_left_composite_cube_with_right_primitive", (8, 11, 13, *range(26, 34)), 26),
    ("one_left_composite_cube_four_left_primitive", (10, 16, 27, 29, *range(42, 52)), 42),
    ("one_left_composite_cube_embedding_three", (5, 7, 13), 17),
)


def ceil_div(value: int, divisor: int) -> int:
    return -((-value) // divisor)


def apery_distances(generators: tuple[int, ...]) -> list[int]:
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


def pair_representations(value: int, atoms: list[int]) -> list[tuple[int, int]]:
    return [
        (a, b)
        for index, a in enumerate(atoms)
        for b in atoms[index:]
        if a + b == value
    ]


def reconstruct(name: str, raw_generators: tuple[int, ...], expected_c: int) -> dict:
    assert raw_generators and min(raw_generators) > 0
    assert math.gcd(*raw_generators) == 1
    generators = tuple(sorted(set(raw_generators)))
    m = generators[0]
    apery = apery_distances(generators)
    c = max(apery) - m + 1
    assert c == expected_c, (name, c, expected_c)

    def member(value: int) -> bool:
        return value >= 0 and value >= apery[value % m]

    # An independent Boolean closure checks every integer used below.
    limit = max(c + m, max(generators)) + m
    closure = [False] * (limit + 1)
    closure[0] = True
    for value in range(1, limit + 1):
        closure[value] = any(
            value >= generator and closure[value - generator]
            for generator in generators
        )
    assert all(closure[value] == member(value) for value in range(limit + 1))
    assert all(member(value) for value in range(c, c + m))
    if c:
        assert not member(c - 1)
    positive = [value for value in range(1, max(c + m, m + 1)) if member(value)]
    primitive = [
        value
        for value in positive
        if not any(member(a) and member(value - a) for a in range(1, value))
    ]
    assert all(value in generators for value in primitive)
    assert apery_distances(tuple(primitive)) == apery
    left = [value for value in range(c) if member(value)]
    gaps = [value for value in range(c) if not member(value)]
    n, e, g = len(left), len(primitive), len(gaps)
    W = e * n - c
    result = {
        "name": name,
        "raw_generators": list(raw_generators),
        "minimal_generators": primitive,
        "m": m,
        "c": c,
        "e": e,
        "n": n,
        "g": g,
        "W": W,
        "apery_by_residue": apery,
    }
    if c == 0:
        assert m == e == 1 and n == g == W == 0
        result["boundary"] = "S=N; no Frobenius number used"
        return result

    F = c - 1
    double_gaps = [x for x in gaps if not member(F - x)]
    assert len(double_gaps) == c - 2 * n
    assert (e - 2) * n - len(double_gaps) == W
    result["double_gap_count"] = len(double_gaps)
    result["double_gap_budget"] = (e - 2) * n
    if c == m:
        assert n == 1 and e == m and W == 0
        result["boundary"] = "ordinary"
        return result

    q = ceil_div(c, m)
    rho = q * m - c
    left_primitive = [value for value in primitive if value < c]
    p = len(left_primitive)
    atoms = [value for value in left_primitive if value != m]
    left_apery = sorted(value for value in apery if 0 < value < c)
    left_composite = [value for value in left_apery if value not in primitive]
    length = {value: ceil_div(c - value, m) for value in left_apery}
    N = sum(length.values())
    assert n == q + N and all(value >= 1 for value in length.values())
    right_decomposable = [
        value for value in range(c, c + m) if value not in primitive
    ]
    D = len(right_decomposable)
    right_apery_composite = [
        value
        for value in right_decomposable
        if value == apery[value % m]
    ]
    right_nonapery = [value for value in right_decomposable if value not in right_apery_composite]
    assert len(right_nonapery) == len(left_apery) + 1
    assert D == p + len(left_composite) + len(right_apery_composite)
    R_P = m - D
    assert e == p + R_P and R_P >= 0
    assert W == p * n - q * D + rho + R_P * N
    result.update(
        q=q,
        rho=rho,
        left_primitive=left_primitive,
        left_apery=left_apery,
        left_apery_composite=left_composite,
        left_chain_lengths=length,
        p=p,
        N=N,
        D=D,
        right_primitive_count=R_P,
        right_apery_composite=right_apery_composite,
    )

    if not left_composite:
        pairs = []
        for value in right_apery_composite:
            representations = pair_representations(value, atoms)
            assert representations
            a, b = representations[0]
            weight = length[a] + length[b]
            assert weight >= q - 1
            if weight == q - 1:
                assert c + m - rho <= value < c + m
            pairs.append(
                {"value": value, "pair": [a, b], "chain_weight": weight}
            )
        assert len({tuple(item["pair"]) for item in pairs}) == len(pairs)
        exceptional = sum(item["chain_weight"] == q - 1 for item in pairs)
        U = p * N - sum(item["chain_weight"] for item in pairs)
        V = sum(max(0, item["chain_weight"] - q) for item in pairs)
        terms = [U, V, rho - exceptional, R_P * N]
        assert all(value >= 0 for value in terms)
        assert sum(terms) == W
        result["primitive_left_budget"] = {
            "selected_pairs": pairs,
            "exceptional_count": exceptional,
            "four_terms": terms,
            "first_window_budget": p * n - q * D + rho,
        }

    if p <= 2:
        if p == 1:
            assert n == q and D == 1 and e == m and W == rho
            result["two_left_budget"] = {"branch": "only_m", "slack": rho}
        else:
            assert p == 2
            a = atoms[0]
            M = m // math.gcd(m, a)
            r = sum(j * a < c + m for j in range(M))
            height = [ceil_div(c - j * a, m) for j in range(r)]
            window = [j * a + height[j] * m for j in range(r)]
            assert r == D and sum(height) == n
            assert len(set(window)) == r
            assert sorted(window) == right_decomposable
            bad = []
            for j in range(r):
                value = height[j] + height[r - 1 - j]
                assert value >= q - 1
                if value == q - 1:
                    assert c <= window[j] < c + rho
                    bad.append(j)
            assert len(bad) <= rho
            slack = 2 * n - q * r + rho
            assert slack >= 0 and W == slack + (m - r) * N
            result["two_left_budget"] = {
                "branch": "two_left_primitive",
                "a": a,
                "column_count": r,
                "column_heights": height,
                "window_values": window,
                "exceptional_indices": bad,
                "slack": slack,
            }

    if len(left_composite) == 1:
        z = left_composite[0]
        h = length[z]
        z_representations = pair_representations(z, atoms)
        assert z_representations
        pairs = []
        exceptional_cube = []
        for value in right_apery_composite:
            representations = pair_representations(value, atoms)
            if representations:
                a, b = representations[0]
                pairs.append(
                    {"value": value, "pair": [a, b], "chain_weight": length[a] + length[b]}
                )
            else:
                assert value % 3 == 0
                a = value // 3
                assert a in atoms and 2 * a == z
                exceptional_cube.append(value)
        assert len(exceptional_cube) <= 1
        epsilon = len(exceptional_cube)
        if epsilon:
            a = exceptional_cube[0] // 3
            z_pair = (a, a)
        else:
            z_pair = z_representations[0]
        assert z_pair in z_representations
        z_weight = sum(length[a] for a in z_pair)
        N_P = sum(length[a] for a in atoms)
        assert N == N_P + h and z_weight >= q + h - 1
        assert D == p + 1 + len(pairs) + epsilon
        assert len({tuple(item["pair"]) for item in pairs}) == len(pairs)
        assert all(tuple(item["pair"]) != z_pair for item in pairs)
        selected_weight = sum(item["chain_weight"] for item in pairs)
        assert selected_weight <= p * N_P - z_weight
        assert all(item["chain_weight"] >= q - 1 for item in pairs)
        assert sum(item["chain_weight"] == q - 1 for item in pairs) <= rho
        assert q * len(pairs) <= p * N_P - z_weight + rho
        bound = R_P * N + p * h + z_weight - q * (1 + epsilon)
        assert W >= bound
        witness = {
            "z": z,
            "z_pair": list(z_pair),
            "z_chain_weight": z_weight,
            "h": h,
            "N_P": N_P,
            "selected_right_pairs": pairs,
            "exceptional_cube": exceptional_cube,
            "epsilon": epsilon,
            "pair_budget_lower_bound": bound,
        }
        if p <= 2:
            witness["proof_branch"] = "two_left_primitive_theorem"
        elif not epsilon:
            positive_bound = R_P * N + (p + 1) * h - 1
            assert W >= bound >= positive_bound >= 0
            witness["proof_branch"] = "all_right_elements_have_pair_representation"
            witness["nonnegative_lower_bound"] = positive_bound
        else:
            a = exceptional_cube[0] // 3
            K, residue = divmod(a, m)
            assert K >= 1 and 0 < residue < m
            assert h >= K and q - length[a] <= K + 1
            coarse_bound = R_P * N + (p - 2) * K - 2
            assert bound >= coarse_bound
            witness["K"] = K
            witness["coarse_lower_bound"] = coarse_bound
            if p >= 4:
                assert coarse_bound >= 0
                witness["proof_branch"] = "cube_at_least_four_left_primitive"
            elif R_P:
                assert p == 3 and coarse_bound >= 0
                witness["proof_branch"] = "cube_three_left_with_right_primitive"
            else:
                assert p == e == 3
                witness["proof_branch"] = "local_embedding_three_theorem"
        assert W >= 0
        result["one_left_composite_budget"] = witness

    assert "primitive_left_budget" in result or "two_left_budget" in result or "one_left_composite_budget" in result
    assert W >= 0
    return result


def main() -> None:
    if not __debug__:
        raise RuntimeError("Assertions must be enabled for this certificate check.")
    started = time.process_time()
    results = []
    for name, generators, expected_c in FIXED_CASES:
        results.append(reconstruct(name, generators, expected_c))
        assert time.process_time() - started < CPU_LIMIT_SECONDS
    elapsed = time.process_time() - started
    report = {
        "description": "One fixed reconstruction of predeclared semigroups; no search or tree optimization.",
        "fixed_case_count": len(results),
        "cpu_limit_seconds": CPU_LIMIT_SECONDS,
        "cpu_seconds_verification": elapsed,
        "source_sha256": {
            name: hashlib.sha256((WORK / name).read_bytes()).hexdigest()
            for name in ("additive-cover-budget-check.py", "modular-proof.md", "quadratic-apery.md")
        },
        "cases": results,
    }
    output = WORK / "additive-cover-budget-verification.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "fixed_case_count": len(results),
        "cpu_seconds_verification": elapsed,
        "case_summary": [
            {
                "name": item["name"],
                "c": item["c"],
                "e": item["e"],
                "n": item["n"],
                "W": item["W"],
                "left_apery_composite_count": len(item.get("left_apery_composite", [])),
                "branch": item.get("one_left_composite_budget", {}).get("proof_branch"),
            }
            for item in results
        ],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
