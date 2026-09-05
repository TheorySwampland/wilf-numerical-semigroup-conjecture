"""Check four fixed targets on two realizations of one nine-point shape."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations
import json
from math import gcd
from pathlib import Path
from time import perf_counter, process_time


def step(point, axis, amount=1):
    return point[:axis] + (point[axis] + amount,) + point[axis + 1 :]


def below(left, right):
    return all(a <= b for a, b in zip(left, right))


def additive_closure(generators, limit):
    member = [False] * (limit + 1)
    member[0] = True
    for value in range(limit + 1):
        if member[value]:
            for generator in generators:
                if value + generator <= limit:
                    member[value + generator] = True
    return member


def rebuild(m, weights):
    generators = (m,) + weights
    assert gcd(*generators) == 1 and min(generators) == m
    for index, generator in enumerate(generators):
        other = generators[:index] + generators[index + 1 :]
        assert not additive_closure(other, generator)[generator]
    member = additive_closure(generators, m * max(weights))
    apery = [next(value for value in range(residue, len(member), m) if member[value])
             for residue in range(m)]
    maximum = max(apery)
    decomposition = {0: (0,) * len(weights)}
    for value in range(1, maximum + 1):
        choices = [step(decomposition[value - weight], axis)
                   for axis, weight in enumerate(weights) if value - weight in decomposition]
        if choices:
            decomposition[value] = min(choices)
    B = {decomposition[value] for value in apery}
    assert len(B) == m
    conductor = maximum - m + 1
    assert max(value for value in range(maximum + 1) if not member[value]) == conductor - 1
    expected_B = {(x, 0) for x in range(3)} | {(x, y) for x in range(2) for y in range(1, 4)}
    assert B == expected_B
    return B, {
        "minimal_generator": sorted(generators),
        "weight_in_coordinate_order": list(weights),
        "apery_by_residue": apery,
        "actual_maximum_apery_value": maximum,
        "actual_maximum_target": maximum % m,
        "conductor": conductor,
        "left_count": sum(member[:conductor]),
    }


def analyze(name, B, semigroup, r):
    m, d = len(B), len(next(iter(B)))
    origin = (0,) * d
    units = [step(origin, axis) for axis in range(d)]
    weights = tuple(semigroup["weight_in_coordinate_order"])
    u = tuple(weight % m for weight in weights)
    phi = lambda point: sum(a * b for a, b in zip(point, u)) % m
    assert all(unit in B for unit in units)
    assert all(step(point, axis, -1) in B for point in B
               for axis, coordinate in enumerate(point) if coordinate)
    assert {phi(point) for point in B} == set(range(m))
    f = {point: (r - phi(point)) % m for point in B}
    b = {point: sum(point[axis] + 1 for axis in range(d) if step(point, axis) not in B)
         for point in B}
    interior = {point for point in B if b[point] == 0}
    axis_interior_length = [max((point[axis] for point in interior
                                 if all(point[other] == 0 for other in range(d) if other != axis)), default=0)
                            for axis in range(d)]
    assert axis_interior_length == [1, 2]
    n = sum(axis_interior_length)
    E = {origin} | {step(origin, axis, h) for axis in range(d)
                    for h in range(1, axis_interior_length[axis] + 1)}
    U = {origin, *units}
    difference = {tuple(a - b for a, b in zip(left, right)) for left in U for right in E}
    assert E == interior == {(0, 0), (1, 0), (0, 1), (0, 2)}
    assert len(difference) == (n + 1) * d + 1 == 9
    assert len({phi(point) for point in difference}) == len(difference)
    assert m >= len(difference) and n == 3 and m < 5 * d

    gamma = {}
    for point in B - {origin}:
        degree = sum(point)
        numerator = sum(point[axis] * f[step(point, axis, -1)]
                        for axis, coordinate in enumerate(point) if coordinate)
        numerator -= (degree - 1) * f[point] + r
        assert numerator % m == 0
        gamma[point] = numerator // m
    fibers, positive_atoms, negative_atoms = [], [], []
    positive = Counter()
    psi_sum = 0
    fiber_value = {}
    for axis in range(d):
        lengths = {}
        for point in B:
            key = point[:axis] + point[axis + 1 :]
            lengths[key] = max(lengths.get(key, -1), point[axis])
        for key, length in sorted(lengths.items()):
            prefix = key[:axis] + (0,) * (d - axis)
            tip = key[:axis] + (length,) + key[axis:]
            q, s = f[prefix], f[tip]
            beta_values, terms = [], []
            for h in range(length):
                source = key[:axis] + (h,) + key[axis:]
                tail = (0,) * axis + (h,) + key[axis:]
                beta = phi(tail)
                term = int(q < beta) - int(beta >= m - s)
                beta_values.append(beta)
                terms.append(term)
                if term:
                    atom = {"axis": axis, "h": h, "source": source, "tip": tip, "beta": beta}
                    (positive_atoms if term > 0 else negative_atoms).append(atom)
            assert not (1 in terms and -1 in terms)
            psi = sum(terms)
            fiber_value[axis, tip] = psi
            psi_sum += psi
            if psi > 0:
                positive[tip] += psi
            fibers.append({"axis": axis + 1, "tip": list(tip), "length": length,
                           "q": q, "s": s, "beta": beta_values,
                           "signed_atom": terms, "Psi": psi})
    P, N = len(positive_atoms), len(negative_atoms)
    L0 = m - 1 - r
    H = P - N - L0
    Q = (d - 1) * m * (m - 1) // 2
    R = sum(b[point] * f[point] for point in B)
    assert P == sum(positive.values())
    assert psi_sum == P - N == sum(gamma.values())
    assert Q - R == m * H and sum(b.values()) == d * m

    zero_boundary = set()
    for tip in B:
        capacity = sum(b[point] * (sum(tip) - sum(point))
                       for point in B if below(point, tip))
        direct_zero = all(b[step(tip, axis, -1)] == 0
                          for axis, coordinate in enumerate(tip) if coordinate)
        proper_zero = all(b[point] == 0 for point in B if point != tip and below(point, tip))
        assert (capacity == 0) == direct_zero == proper_zero
        if b[tip] and direct_zero:
            zero_boundary.add(tip)
    assert zero_boundary == {(2, 0), (1, 1), (0, 3)}
    assert all(not below(left, right) and not below(right, left)
               for left, right in combinations(zero_boundary, 2))
    selected_atoms = [atom for atom in positive_atoms if atom["tip"] in zero_boundary]
    Zmass = sum(positive[tip] for tip in zero_boundary)
    assert Zmass == len(selected_atoms)
    if Zmass > L0:
        raise RuntimeError(f"COMMON ROOT BUDGET FAILED: {name}: Zmass={Zmass} > L0={L0}")

    def kappa(left, right):
        tip = tuple(a + b for a, b in zip(left, right))
        assert left in B and right in B and tip in B
        numerator = f[left] + f[right] - f[tip] - r
        assert numerator % m == 0
        value = numerator // m
        assert value in {-1, 0, 1}
        return value

    cube = (0, 3)
    cube_kappa = kappa((0, 1), (0, 2))
    cube_psi = fiber_value[1, cube]
    assert cube_psi == gamma[(0, 2)] + gamma[cube] == 2 * cube_kappa
    assert cube_psi in {-2, 0, 2}
    assert positive[cube] == max(cube_psi, 0)
    for tip in ((2, 0), (1, 1)):
        left = (1, 0)
        right = (1, 0) if tip == (2, 0) else (0, 1)
        assert positive[tip] == max(kappa(left, right), 0)

    root_match = []
    selected_tips = {atom["tip"] for atom in selected_atoms}
    if all(sum(tip) == 2 for tip in selected_tips):
        method = "one shared quadratic carry-position injection, normalized by subtracting r+1"
        for tip in sorted(selected_tips):
            assert positive[tip] == 1
            label = m - 1 - f[tip]
            raw_position = sum(coordinate * u[axis] for axis, coordinate in enumerate(tip))
            assert 2 * r + 2 <= raw_position <= m + r
            assert label == raw_position - r - 1
            assert r < label < m
            root_match.append({"tip": list(tip), "raw_integer_carry_position": raw_position,
                               "root_label": label})
    elif all(sum(coordinate != 0 for coordinate in tip) == 1 for tip in selected_tips):
        method = "one shared pure-axis source-label injection"
        for atom in selected_atoms:
            label = phi(atom["source"])
            assert r < label < m and atom["source"] != origin
            root_match.append({"tip": list(atom["tip"]), "axis": atom["axis"] + 1,
                               "h": atom["h"], "source": list(atom["source"]),
                               "root_label": label})
    else:
        raise RuntimeError("The four specified targets should use the stated explicit root certificates")
    root_labels = [match["root_label"] for match in root_match]
    assert len(root_labels) == len(set(root_labels)) == Zmass <= L0
    if L0 <= 3 and cube_psi > 0:
        deficit = m - u[1]
        assert 2 * deficit <= L0 and 3 * deficit >= L0 + 1
        assert L0 == 2 and deficit == 1 and positive[(1, 1)] == positive[(2, 0)] == 0

    return {"name": name, "m": m, "d": d, "axis_name": ["x", "y"],
            "u": list(u), "r": r, "semigroup": semigroup,
            "target_is_actual_maximum": r == semigroup["actual_maximum_target"],
            "B": [list(point) for point in sorted(B)],
            "interior": [list(point) for point in sorted(interior)],
            "axis_interior_length": axis_interior_length, "n": n,
            "difference_certificate": {"U": [list(point) for point in sorted(U)],
                                       "E": [list(point) for point in sorted(E)],
                                       "U_minus_E": [{"point": list(point), "label": phi(point)}
                                                     for point in sorted(difference)],
                                       "exact_count": len(difference)},
            "P_Psi": P, "N_Psi": N, "L0": L0, "H": H, "Zmass": Zmass,
            "Zmass_at_most_L0": Zmass <= L0,
            "Gamma_sum": sum(gamma.values()), "Psi_sum": psi_sum, "Q": Q, "R": R,
            "Gamma": [{"point": list(point), "value": gamma[point]} for point in sorted(gamma)],
            "fiber": fibers,
            "zero_neighborhood_tip": [{"tip": list(tip), "positive_demand": positive[tip]}
                                      for tip in sorted(zero_boundary)],
            "pure_cube_identity": {"tip": list(cube), "Gamma_2y": gamma[(0, 2)],
                                   "Gamma_3y": gamma[cube], "kappa_y_2y": cube_kappa,
                                   "Psi": cube_psi},
            "common_root_certificate": {"method": method, "match": root_match,
                                        "root_pool_used": Zmass, "root_pool_size": L0}}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must remain enabled for this certificate verifier")
    started_wall, started_cpu = perf_counter(), process_time()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    fixed = [((19, 16), 67, (("16_19_actual", 4), ("16_19_mixed_quadratic", 0))),
             ((23, 17), 74, (("17_23_actual", 2), ("17_23_full_root_cube", 6)))]
    records = []
    for weights, maximum, presentations in fixed:
        B, semigroup = rebuild(9, weights)
        assert semigroup["actual_maximum_apery_value"] == maximum
        for name, target in presentations:
            records.append(analyze(name, B, semigroup, target))
    assert len(records) == 4
    expected = [(4, 0, 0, 2, 4), (4, 2, -6, 2, 8),
                (4, 0, -2, 1, 6), (2, 2, -2, 2, 2)]
    for record, values in zip(records, expected):
        assert tuple(record[key] for key in ("P_Psi", "N_Psi", "H", "Zmass", "L0")) == values
    assert records[1]["zero_neighborhood_tip"][1] == {"tip": [1, 1], "positive_demand": 1}
    assert records[3]["pure_cube_identity"]["Psi"] == 2
    assert {match["root_label"] for match in records[3]["common_root_certificate"]["match"]} == {7, 8}
    elapsed_wall = perf_counter() - started_wall
    elapsed_cpu = process_time() - started_cpu
    process_cpu = process_time()
    if process_cpu >= 10:
        raise RuntimeError("The fixed verifier exceeded its total process CPU budget")
    output = {"scope": "Four specified targets on two semigroups realizing the same nine-point shape; no scan.",
              "finite_verification_limit": "All four H values are nonpositive; these checks do not numerically cover H=1 or prove the general theorem.",
              "assertions_enabled": __debug__,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "elapsed_seconds_perf_counter": elapsed_wall,
              "cpu_seconds_process_time": elapsed_cpu,
              "total_process_cpu_seconds_at_checkpoint": process_cpu,
              "all_checks_pass": True, "case": records}
    arguments.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"all_checks_pass": True,
                      "elapsed_seconds_perf_counter": elapsed_wall,
                      "cpu_seconds_process_time": elapsed_cpu,
                      "total_process_cpu_seconds_at_checkpoint": process_cpu,
                      "case": [{key: record[key] for key in ("name", "r", "P_Psi", "N_Psi", "H", "Zmass", "L0")}
                               for record in records]}))


if __name__ == "__main__":
    main()
