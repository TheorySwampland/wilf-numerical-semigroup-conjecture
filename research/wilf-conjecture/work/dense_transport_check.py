"""Verify four fixed targets for the saturated square and common-axis face union.

Only the two specified semigroups and their four specified targets are checked.
Canonical decompositions minimize their actual value, then maximize the vector
lexicographically in the original coordinate order, before any permutation.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations_with_replacement
import json
from math import gcd
from pathlib import Path
from time import perf_counter, process_time


def step(point, axis, amount=1):
    return point[:axis] + (point[axis] + amount,) + point[axis + 1 :]


def below(left, right):
    return all(a <= b for a, b in zip(left, right))


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def additive_closure(generators, limit):
    member = [False] * (limit + 1)
    member[0] = True
    for value in range(limit + 1):
        if member[value]:
            for generator in generators:
                if value + generator <= limit:
                    member[value + generator] = True
    return member


def rebuild(m, weights, expected_B, expected_maximum, permutation):
    generators = (m,) + weights
    assert gcd(*generators) == 1 and min(generators) == m
    for index, generator in enumerate(generators):
        others = generators[:index] + generators[index + 1 :]
        assert not additive_closure(others, generator)[generator]
    member = additive_closure(generators, m * max(weights))
    apery = [next(value for value in range(residue, len(member), m) if member[value])
             for residue in range(m)]
    maximum = max(apery)
    assert maximum == expected_maximum
    decomposition = {0: (0,) * len(weights)}
    for value in range(1, maximum + 1):
        choices = [step(decomposition[value - weight], axis)
                   for axis, weight in enumerate(weights) if value - weight in decomposition]
        if choices:
            decomposition[value] = max(choices)
    original_B = {decomposition[value] for value in apery}
    assert original_B == expected_B and len(original_B) == m
    B = {tuple(point[axis] for axis in permutation) for point in original_B}
    conductor = maximum - m + 1
    assert max(value for value in range(maximum + 1) if not member[value]) == conductor - 1
    border = {step(point, axis) for point in original_B for axis in range(len(weights))
              if step(point, axis) not in original_B}
    minimal_border = sorted(point for point in border
                            if all(step(point, axis, -1) in original_B
                                   for axis, coordinate in enumerate(point) if coordinate))
    by_residue = {sum(a * b for a, b in zip(point, weights)) % m: point for point in original_B}
    border_certificate = []
    for point in minimal_border:
        value = sum(a * b for a, b in zip(point, weights))
        representative = by_residue[value % m]
        reduced_value = sum(a * b for a, b in zip(representative, weights))
        difference = value - reduced_value
        assert difference >= 0 and difference % m == 0
        assert difference > 0 or representative > point
        border_certificate.append({"point_original_order": point,
                                   "representative_original_order": representative,
                                   "value_drop": difference,
                                   "lexmax_tie": difference == 0})
    return B, {
        "minimal_generator": sorted(generators),
        "original_weight": weights,
        "coordinate_permutation_zero_based": permutation,
        "weight_in_coordinate_order": [weights[axis] for axis in permutation],
        "canonical_rule": "least actual value in each residue, then lexicographically greatest decomposition in original coordinates",
        "apery_by_residue": apery,
        "actual_maximum_apery_value": maximum,
        "actual_maximum_target": maximum % m,
        "conductor": conductor,
        "left_count": sum(member[:conductor]),
        "minimal_forbidden_certificate": border_certificate,
    }


def slot_record(slot, atom):
    point, axis, copy, level = slot
    return {"atom_id": atom["id"], "positive_axis": atom["axis"] + 1,
            "positive_source": atom["source"], "tip": atom["tip"],
            "boundary_source": point, "boundary_axis": axis + 1,
            "boundary_copy": copy, "level": level,
            "distance_to_tip": sum(atom["tip"]) - sum(point)}


def verify_slot(slot, atom, B, height):
    point, axis, copy, level = slot
    assert point in B and step(point, axis) not in B
    assert 1 <= copy <= point[axis] + 1
    assert 1 <= level <= height[point]
    assert below(point, atom["tip"])
    assert level <= sum(atom["tip"]) - sum(point)


def maximum_geometric_matching(B, b, height, atoms):
    d = len(next(iter(B)))
    slots = [(point, axis, copy, level) for point in sorted(B)
             for axis in range(d) if step(point, axis) not in B
             for copy in range(1, point[axis] + 2)
             for level in range(1, height[point] + 1)]
    assert len(slots) == sum(b[point] * height[point] for point in B)
    neighbors = [[index for index, (point, _, _, level) in enumerate(slots)
                  if below(point, atom["tip"]) and level <= sum(atom["tip"]) - sum(point)]
                 for atom in atoms]
    owner = {}

    def augment(atom_index, visited):
        for slot_index in neighbors[atom_index]:
            if slot_index in visited:
                continue
            visited.add(slot_index)
            previous = owner.get(slot_index)
            if previous is None or augment(previous, visited):
                owner[slot_index] = atom_index
                return True
        return False

    for atom_index in range(len(atoms)):
        augment(atom_index, set())
    matched = set(owner.values())
    assert len(matched) == len(owner)
    certificate = []
    for slot_index, atom_index in sorted(owner.items()):
        verify_slot(slots[slot_index], atoms[atom_index], B, height)
        certificate.append(slot_record(slots[slot_index], atoms[atom_index]))
    return len(matched), matched, certificate


def exact_support_cut(B, b, positive):
    support = sorted(positive)
    assert len(support) <= 10
    best_defect, best_lower, best_capacity = 0, set(), 0
    all_cut = []
    for mask in range(1 << len(support)):
        selected = [tip for index, tip in enumerate(support) if mask & (1 << index)]
        lower = {point for point in B if any(below(point, tip) for tip in selected)}
        capacity = sum(b[point] * max(sum(tip) - sum(point) for tip in lower if below(point, tip))
                       for point in lower)
        demand = sum(positive[tip] for tip in lower)
        defect = demand - capacity
        all_cut.append({"support_mask": mask, "lower_size": len(lower),
                        "demand": demand, "true_height_capacity": capacity, "defect": defect})
        if defect > best_defect:
            best_defect, best_lower, best_capacity = defect, lower, capacity
    return {"Delta": best_defect, "worst_lower": sorted(best_lower),
            "worst_capacity": best_capacity, "positive_support": support,
            "cut_count": len(all_cut), "cut": all_cut}


def analyze(name, B, semigroup, r, shape):
    m, d = len(B), len(next(iter(B)))
    origin = (0,) * d
    units = [step(origin, axis) for axis in range(d)]
    u = tuple(weight % m for weight in semigroup["weight_in_coordinate_order"])
    phi = lambda point: sum(a * b for a, b in zip(point, u)) % m
    assert 0 <= r < m and all(unit in B for unit in units)
    assert all(step(point, axis, -1) in B for point in B
               for axis, coordinate in enumerate(point) if coordinate)
    assert {phi(point) for point in B} == set(range(m))
    f = {point: (r - phi(point)) % m for point in B}
    b = {point: sum(point[axis] + 1 for axis in range(d) if step(point, axis) not in B)
         for point in B}
    height = {point: max(sum(tip) - sum(point) for tip in B if below(point, tip)) for point in B}
    interior = {point for point in B if b[point] == 0}
    T = {origin, *units}
    difference = {tuple(a - c for a, c in zip(left, right)) for left in T for right in interior}
    assert len({phi(point) for point in difference}) == len(difference) <= m
    if shape == "square":
        assert interior == {origin, units[0], units[1], add(units[0], units[1])}
        assert B == {add(left, right) for left in interior for right in T}
        assert len(difference) == m == 12
    else:
        assert interior == {origin, units[2], step(origin, 2, 2)}
        assert all(sum(point[axis] != 0 for axis in range(d) if axis != 2) <= 1 for point in B)
        assert len(difference) == m == 13
    assert m < 5 * d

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
                    atoms = positive_atoms if term > 0 else negative_atoms
                    atoms.append({"id": len(atoms), "axis": axis, "h": h,
                                  "source": source, "tip": tip, "beta": beta})
            assert not (1 in terms and -1 in terms)
            psi = sum(terms)
            if psi > 0:
                positive[tip] += psi
            fibers.append({"axis": axis + 1, "tip": tip, "length": length,
                           "q": q, "s": s, "beta": beta_values,
                           "signed_atom": terms, "Psi": psi})
    P, N = len(positive_atoms), len(negative_atoms)
    L0 = m - 1 - r
    H = P - N - L0
    Q = (d - 1) * m * (m - 1) // 2
    R = sum(b[point] * f[point] for point in B)
    assert P == sum(positive.values())
    assert sum(fiber["Psi"] for fiber in fibers) == P - N == sum(gamma.values())
    assert Q - R == m * H and sum(b.values()) == d * m
    C = sum(b[point] * height[point] for point in B)
    zero_tip = {tip for tip in B if b[tip]
                and all(b[step(tip, axis, -1)] == 0
                        for axis, coordinate in enumerate(tip) if coordinate)}
    root_match, geometric_match = [], []
    matching_detail = {}
    if shape == "square":
        pure = {step(origin, 0, 2), step(origin, 1, 2)}
        assert zero_tip == pure | {units[2]}
        assert positive[units[2]] == 0
        F, matched, geometric_match = maximum_geometric_matching(B, b, height, positive_atoms)
        cut = exact_support_cut(B, b, positive)
        assert cut["Delta"] == P - F == sum(positive[tip] for tip in pure)
        for atom in positive_atoms:
            if atom["tip"] not in pure:
                assert atom["id"] in matched
                continue
            assert atom["id"] not in matched and positive[atom["tip"]] == 1
            label = m - 1 - f[atom["tip"]]
            assert r < label < m
            root_match.append({"atom_id": atom["id"], "tip": atom["tip"],
                               "root_label": label, "type": "shared_quadratic_position"})
        matching_detail = {"maximum_geometric_flow": F, "exact_cut": cut,
                           "Delta_equals_pure_quadratic_demand": True}
    else:
        common = 2
        external = [axis for axis in range(d) if axis != common]
        used_slots = set()
        for atom in positive_atoms:
            source, tip, axis = atom["source"], atom["tip"], atom["axis"]
            face_support = [other for other in external if tip[other]]
            assert len(face_support) <= 1
            if not face_support:
                assert axis == common
                root_type = "common_axis_pure_fiber"
                slot = None
            else:
                face = face_support[0]
                assert axis in {common, face}
                others = [other for other in external if other != face]
                assert len(others) >= 2
                source_off_common = source[face] > 0
                if axis == min(common, face) and source_off_common:
                    root_type = "face_earlier_color_off_common"
                    slot = None
                elif axis == max(common, face) and source_off_common:
                    slot = (source, others[0], 1, 1)
                    match_type = "A_later_color_own_source"
                else:
                    assert axis == face < common and atom["h"] == 0
                    assert source[common] >= 1 and not source_off_common
                    relocated = step(step(source, common, -1), face)
                    slot = (relocated, others[1], 1, 1)
                    match_type = "B_earlier_external_relocated_source"
            if slot is None:
                label = phi(source)
                assert source != origin and r < label < m
                root_match.append({"atom_id": atom["id"], "positive_axis": axis + 1,
                                   "source": source, "tip": tip,
                                   "root_label": label, "type": root_type})
            else:
                verify_slot(slot, atom, B, height)
                assert slot not in used_slots
                used_slots.add(slot)
                record = slot_record(slot, atom)
                record["type"] = match_type
                geometric_match.append(record)
        count_A = sum(record["type"].startswith("A_") for record in geometric_match)
        count_B = sum(record["type"].startswith("B_") for record in geometric_match)
        if r == 0:
            assert count_B > 0
        if r == 4:
            assert count_A > 0
        matching_detail = {"common_axis": common + 1, "geometric_type_A": count_A,
                           "geometric_type_B": count_B,
                           "Delta_upper_bound_from_explicit_matching": len(root_match)}
    root_labels = [record["root_label"] for record in root_match]
    assert len(root_labels) == len(set(root_labels)) <= L0
    allocated = [record["atom_id"] for record in root_match + geometric_match]
    assert len(allocated) == len(set(allocated)) == P
    assert set(allocated) == set(range(P))
    assert len(geometric_match) >= P - L0 == H + N >= H
    return {"name": name, "shape": shape, "m": m, "d": d, "r": r,
            "actual_maximum_target": semigroup["actual_maximum_target"],
            "is_actual_maximum_target": r == semigroup["actual_maximum_target"],
            "semigroup": semigroup, "residue_weight_in_coordinate_order": u,
            "point": [{"coordinate": point, "phi": phi(point), "f": f[point],
                       "boundary_multiplicity": b[point], "height": height[point],
                       "Gamma": gamma.get(point, 0)} for point in sorted(B)],
            "interior": sorted(interior), "T_minus_interior_size": len(difference),
            "T_minus_interior_label_injective": True,
            "P": P, "N_Psi": N, "L0": L0, "public_pool": L0 + N,
            "H": H, "Q": Q, "R": R, "C": C, "Gamma_sum": sum(gamma.values()),
            "zero_neighbor_tip": sorted(zero_tip),
            "zero_neighbor_positive_mass": sum(positive[tip] for tip in zero_tip),
            "fiber": fibers, "positive_atom": positive_atoms, "negative_atom": negative_atoms,
            "root_matching": root_match, "geometric_matching": geometric_match,
            "root_used": len(root_match), "geometric_used": len(geometric_match),
            "negative_public_pool_used": 0, "matching_detail": matching_detail,
            "all_checks_pass": True}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must remain enabled; do not use python -O")
    cpu_start, wall_start = process_time(), perf_counter()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    square_I = {(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)}
    square_T = {(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)}
    square_B = {add(left, right) for left in square_I for right in square_T}
    square_B, square_semigroup = rebuild(12, (13, 17, 15), square_B, 47, (0, 1, 2))
    column_B = {(h, 0, 0, 0) for h in range(4)}
    column_B |= {step((h, 0, 0, 0), axis) for h in range(3) for axis in (1, 2, 3)}
    column_B, column_semigroup = rebuild(13, (14, 17, 20, 23), column_B, 51, (1, 2, 0, 3))
    rows = [analyze("saturated_square_actual_r11", square_B, square_semigroup, 11, "square"),
            analyze("saturated_square_nonactual_r0", square_B, square_semigroup, 0, "square"),
            analyze("common_axis_nonactual_r0", column_B, column_semigroup, 0, "common_axis"),
            analyze("common_axis_nonactual_r4", column_B, column_semigroup, 4, "common_axis")]
    assert len(rows) == 4 and sum(row["is_actual_maximum_target"] for row in rows) == 1
    assert any(row["root_used"] for row in rows) and any(row["geometric_used"] for row in rows)
    elapsed, cpu = perf_counter() - wall_start, process_time() - cpu_start
    process_checkpoint = process_time()
    assert process_checkpoint < 10
    result = {"scope": "Four fixed targets on two fixed semigroups; no target or semigroup scan; finite checks do not establish a general theorem",
              "source_file": Path(__file__).name,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "assertion_enabled": __debug__, "cpu_seconds": cpu,
              "elapsed_seconds": elapsed, "process_cpu_seconds_at_prewrite_checkpoint": process_checkpoint,
              "cpu_budget_seconds": 10, "case_count": len(rows),
              "case": rows, "all_checks_pass": all(row["all_checks_pass"] for row in rows)}
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    assert process_time() < 10
    print(json.dumps({"all_checks_pass": result["all_checks_pass"], "case_count": len(rows),
                      "cpu_seconds": cpu, "elapsed_seconds": elapsed,
                      "case": [{key: row[key] for key in ("name", "m", "r", "P", "N_Psi", "H", "C",
                                                          "root_used", "geometric_used")} for row in rows]},
                     indent=2))


if __name__ == "__main__":
    main()
