"""Verify four fixed zero-neighborhood certificates without searching shapes."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations, product
import json
from math import gcd, prod
from pathlib import Path
from time import perf_counter, process_time


def step(point, axis, amount=1):
    return point[:axis] + (point[axis] + amount,) + point[axis + 1 :]


def below(left, right):
    return all(a <= b for a, b in zip(left, right))


def support(point):
    return {axis for axis, coordinate in enumerate(point) if coordinate}


def additive_closure(generators, limit):
    member = [False] * (limit + 1)
    member[0] = True
    for value in range(limit + 1):
        if member[value]:
            for generator in generators:
                if value + generator <= limit:
                    member[value + generator] = True
    return member


def rebuild_semigroup(m, original_weights, order):
    weights = tuple(original_weights[axis] for axis in order)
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
    return B, tuple(weight % m for weight in weights), {
        "minimal_generator": list(generators),
        "original_axis_order": [axis + 1 for axis in order],
        "apery_by_residue": apery,
        "actual_maximum_apery_value": maximum,
        "actual_maximum_target": maximum % m,
        "conductor": conductor,
        "left_count": sum(member[:conductor]),
    }


def analyze(name, B, u, m, r, axis_names, semigroup=None):
    d = len(u)
    origin = (0,) * d
    units = [step(origin, axis) for axis in range(d)]
    assert len(B) == m and all(unit in B for unit in units)
    assert all(step(point, axis, -1) in B
               for point in B for axis in support(point))
    phi = lambda point: sum(a * b for a, b in zip(point, u)) % m
    representative = {phi(point): point for point in B}
    assert len(representative) == m and set(representative) == set(range(m))
    f = {point: (r - phi(point)) % m for point in B}
    b = {point: sum(point[axis] + 1 for axis in range(d) if step(point, axis) not in B)
         for point in B}
    gamma = {}
    for point in B - {origin}:
        degree = sum(point)
        numerator = sum(point[axis] * f[step(point, axis, -1)] for axis in support(point))
        numerator -= (degree - 1) * f[point] + r
        assert numerator % m == 0
        gamma[point] = numerator // m
    fibers = []
    atoms = {1: [], -1: []}
    positive = Counter()
    psi_sum = 0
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
                    atoms[term].append({"axis": axis, "h": h, "source": source,
                                        "tip": tip, "beta": beta})
            assert not (1 in terms and -1 in terms)
            psi = sum(terms)
            psi_sum += psi
            if psi > 0:
                positive[tip] += psi
            fibers.append({"axis": axis + 1, "tip": list(tip), "length": length,
                           "q": q, "s": s, "beta": beta_values, "signed_atom": terms,
                           "Psi": psi})
    P, N = len(atoms[1]), len(atoms[-1])
    L0 = m - 1 - r
    A = L0 + N
    H = P - A
    assert P == sum(positive.values())
    assert psi_sum == P - N == sum(gamma.values())
    Q = (d - 1) * m * (m - 1) // 2
    R = sum(b[point] * f[point] for point in B)
    assert Q - R == m * H and sum(b.values()) == d * m

    zero_boundary = set()
    for tip in B:
        predecessors = [step(tip, axis, -1) for axis in support(tip)]
        capacity = sum(b[point] * (sum(tip) - sum(point))
                       for point in B if below(point, tip))
        direct_zero = all(b[point] == 0 for point in predecessors)
        proper_zero = all(b[point] == 0 for point in B if point != tip and below(point, tip))
        assert (capacity == 0) == direct_zero == proper_zero
        if b[tip] and direct_zero:
            zero_boundary.add(tip)
    assert all(not below(left, right) and not below(right, left)
               for left, right in combinations(zero_boundary, 2))
    assert all(b[tip] for tip in positive)
    zero_positive = {tip: positive[tip] for tip in zero_boundary if positive[tip]}
    Zmass = sum(zero_positive.values())
    if Zmass > A:
        raise RuntimeError(f"ZERO-NEIGHBOR COUNTEREXAMPLE: {name}: Zmass={Zmass} > A={A}")

    border = {step(point, axis) for point in B for axis in range(d)
              if step(point, axis) not in B}
    minimal_forbidden = {point for point in border
                         if all(step(point, axis, -1) in B for axis in support(point))}
    forbidden_record = []
    for corner in sorted(minimal_forbidden):
        other = representative[phi(corner)]
        assert support(corner).isdisjoint(support(other))
        forbidden_record.append({"point": list(corner), "label": phi(corner),
                                 "representative": list(other),
                                 "integer_label_sum": sum(a * b for a, b in zip(corner, u))})
    for left, right in combinations(minimal_forbidden, 2):
        if phi(left) == phi(right):
            assert support(left).isdisjoint(support(right))

    zero_record = []
    for tip in sorted(zero_boundary):
        active = support(tip)
        missing = [axis for axis in range(d) if step(tip, axis) not in B]
        assert all(step(tip, axis) in minimal_forbidden for axis in missing)
        box = set(product(*(range(coordinate + 1) for coordinate in tip)))
        forced = set(box)
        for axis in range(d):
            forced.update(step(point, axis) for point in box if point[axis] == tip[axis]
                          and (point != tip or axis not in missing))
        V = prod(coordinate + 1 for coordinate in tip)
        face_sum = sum(V // (coordinate + 1) for coordinate in tip)
        a, s = len(missing), len(active)
        assert len(forced) == V + face_sum - a and forced <= B
        face = {point for point in B if support(point).isdisjoint(active)}
        assert forced & face == {origin} | {units[axis] for axis in range(d) if axis not in active}
        images = {representative[phi(step(tip, axis))] for axis in missing}
        assert len(images) == a and images <= face
        outside = images - forced
        assert len(outside) >= max(0, a - (d - s + 1))
        thick_bound = V + face_sum - min(a, d - s + 1)
        assert m >= len(forced | images) >= thick_bound
        sidon_record = None
        if sum(tip) >= 2:
            labels = [0] + list(u)
            labels += [(label - u[axis]) % m for axis in active
                       for index, label in enumerate((0,) + u) if index != axis + 1]
            assert len(labels) == d * (s + 1) + 1
            assert len(set(labels)) == len(labels)
            sidon_record = {"label": labels, "lower_bound": len(labels)}
        codimension_one = None
        if s == d - 1:
            external = next(axis for axis in range(d) if axis not in active)
            if external in missing:
                assert representative[phi(step(tip, external))] == origin
                axis_tip = max((point for point in B if support(point) <= {external}),
                               key=lambda point: point[external])
                assert all(representative[phi(step(tip, axis))] == axis_tip
                           for axis in missing if axis != external)
                assert a <= 2
                codimension_one = {"external_axis": external + 1,
                                    "external_axis_tip": list(axis_tip)}
        zero_record.append({"tip": list(tip), "positive_demand": positive[tip],
                            "support_size": s, "missing_axis": [axis + 1 for axis in missing],
                            "box_size": V, "forced_thick_box_size": len(forced),
                            "representative_outside_forced_box": [list(point) for point in sorted(outside)],
                            "thick_box_lower_bound": thick_bound,
                            "partial_Sidon": sidon_record, "codimension_one": codimension_one})

    dense_record = {"condition_m_at_most_3d": m <= 3 * d, "root_match": []}
    if m <= 3 * d:
        root_points = set()
        for atom in atoms[1]:
            if atom["tip"] not in zero_boundary:
                continue
            assert len(support(atom["tip"])) == 1
            assert atom["source"] != origin and support(atom["source"]) <= support(atom["tip"])
            assert phi(atom["source"]) > r and atom["source"] not in root_points
            root_points.add(atom["source"])
            dense_record["root_match"].append({"tip": list(atom["tip"]),
                                                "source": list(atom["source"]),
                                                "root_label": phi(atom["source"])})
        assert len(root_points) == Zmass <= L0

    winding_one = {corner for corner in minimal_forbidden
                   if sum(a * b for a, b in zip(corner, u)) == m}
    root_match, root_points = [], set()
    for atom in atoms[1]:
        axis = atom["axis"]
        corner = step(atom["tip"], axis)
        if corner not in winding_one:
            continue
        prefix_sum = sum(corner[j] * u[j] for j in range(axis))
        beta = atom["beta"]
        assert beta < m - prefix_sum and prefix_sum <= r
        assert phi(atom["source"]) == prefix_sum + beta > r
        assert atom["source"] not in root_points
        root_points.add(atom["source"])
        root_match.append({"corner": list(corner), "axis": axis + 1, "h": atom["h"],
                           "tip": list(atom["tip"]), "source": list(atom["source"]),
                           "root_label": phi(atom["source"])})
    assert len(root_match) <= L0

    negative_index = {(atom["axis"], atom["source"]): atom for atom in atoms[-1]}
    assert len(negative_index) == N
    negative_match, used_negative = [], set()
    if r == m - 1:
        for atom in atoms[1]:
            axis = atom["axis"]
            corner = step(atom["tip"], axis)
            if corner not in minimal_forbidden or phi(corner) != 0:
                continue
            suffix = corner[axis + 1 :]
            reflected_fiber = [point for point in B
                               if point[:axis] == (0,) * axis and point[axis + 1 :] == suffix]
            length = max(point[axis] for point in reflected_fiber)
            assert length >= corner[axis]
            if length != corner[axis]:
                continue
            prefix = corner[:axis] + (0,) * (d - axis)
            prefix_label = phi(prefix)
            assert prefix_label > 0 and atom["beta"] >= m - prefix_label + 1
            negative_source = (0,) * axis + (atom["h"],) + suffix
            key = axis, negative_source
            assert key in negative_index and key not in used_negative
            negative = negative_index[key]
            assert negative["beta"] == atom["beta"] and negative["tip"][axis] == corner[axis]
            used_negative.add(key)
            negative_match.append({"corner": list(corner), "axis": axis + 1, "h": atom["h"],
                                   "positive_tip": list(atom["tip"]),
                                   "positive_source": list(atom["source"]),
                                   "negative_tip": list(negative["tip"]),
                                   "negative_source": list(negative_source),
                                   "beta": atom["beta"]})
    assert len(negative_match) <= N
    return {"name": name, "provenance": "actual Apéry shape, specified target" if semigroup else "hand-specified legal cyclic transversal",
            "axis_name": axis_names, "m": m, "d": d, "u": list(u), "r": r,
            "semigroup": semigroup,
            "target_is_actual_maximum": (r == semigroup["actual_maximum_target"]) if semigroup else None,
            "B": [list(point) for point in sorted(B)],
            "P_Psi": P, "N_Psi": N, "L0": L0, "A": A, "H": H,
            "Zmass": Zmass, "zero_mass_bound_holds": Zmass <= A,
            "Gamma_sum": sum(gamma.values()), "Psi_sum": psi_sum, "Q": Q, "R": R,
            "fiber": fibers, "minimal_forbidden": forbidden_record,
            "zero_neighborhood_boundary_tip": zero_record,
            "dense_certificate": dense_record,
            "one_winding_root_match": root_match,
            "exact_prefix_removal_negative_match": negative_match}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must remain enabled for this certificate verifier")
    started_wall, started_cpu = perf_counter(), process_time()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    records = []
    fixed_semigroup = [
        ("6_actual_target", 6, (8, 9), (0, 1), 1, ["x", "y"]),
        ("7_one_winding", 7, (8, 12), (0, 1), 0, ["x", "y"]),
        ("11_negative_pool_needed", 11, (15, 21), (1, 0), 10, ["y", "x"]),
    ]
    for name, m, weights, order, target, axis_names in fixed_semigroup:
        B, u, semigroup = rebuild_semigroup(m, weights, order)
        records.append(analyze(name, B, u, m, target, axis_names, semigroup))
    column_lengths = ((6, 6, 5), (6, 6, 2), (6, 6, 2), (3, 3, 2))
    B53 = {(x, y, z) for x, row in enumerate(column_lengths)
           for y, length in enumerate(row) for z in range(length)}
    records.append(analyze("53_legal_cyclic_transversal", B53, (40, 15, 18), 53, 52, ["x", "y", "z"]))
    assert len(records) == 4
    assert records[0]["Zmass"] == 1 and records[0]["dense_certificate"]["root_match"]
    assert any(match["corner"] == [2, 1] for match in records[1]["one_winding_root_match"])
    assert (records[2]["P_Psi"], records[2]["N_Psi"], records[2]["Zmass"], records[2]["L0"]) == (2, 6, 1, 0)
    assert records[2]["semigroup"]["actual_maximum_target"] == 6
    assert any(match["positive_tip"] == [1, 1, 2]
               and match["negative_tip"] == [0, 2, 2]
               for match in records[3]["exact_prefix_removal_negative_match"])
    elapsed_wall = perf_counter() - started_wall
    elapsed_cpu = process_time() - started_cpu
    process_cpu = process_time()
    assert process_cpu < 10, "The fixed verifier exceeded its total process CPU budget"
    output = {"scope": "Exactly four fixed presentations; no shape scan or random input.",
              "assertions_enabled": __debug__,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "elapsed_seconds_perf_counter": elapsed_wall,
              "cpu_seconds_process_time": elapsed_cpu,
              "total_process_cpu_seconds": process_cpu,
              "all_checks_pass": True, "case": records}
    arguments.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"all_checks_pass": True,
                      "elapsed_seconds_perf_counter": elapsed_wall,
                      "cpu_seconds_process_time": elapsed_cpu,
                      "total_process_cpu_seconds": process_cpu,
                      "case": [{key: record[key] for key in ("name", "m", "r", "P_Psi", "N_Psi", "H", "Zmass", "A")}
                               for record in records]}))


if __name__ == "__main__":
    main()
