"""Check exact subideal heights and transport cuts on fixed semigroup inputs."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import combinations
import json
from pathlib import Path
import sys
from time import perf_counter, process_time

if not __debug__:
    raise SystemExit("Run without -O so certificate assertions stay enabled.")

sys.dont_write_bytecode = True
from carry_transport_check import ancestor_transport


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


def independently_rebuild(m, weights):
    """Use integer membership and value DP, without the old shortest path code."""
    generators = (m,) + weights
    for index, generator in enumerate(generators):
        other = generators[:index] + generators[index + 1 :]
        assert not additive_closure(other, generator)[generator]
    member = additive_closure(generators, m * max(weights))
    apery = [next(value for value in range(residue, len(member), m) if member[value])
             for residue in range(m)]
    maximum = max(apery)
    assert max(value for value in range(maximum + 1) if not member[value]) == maximum - m
    decomposition = {0: (0,) * len(weights)}
    for value in range(1, maximum + 1):
        choices = [step(decomposition[value - weight], axis)
                   for axis, weight in enumerate(weights) if value - weight in decomposition]
        if choices:
            decomposition[value] = min(choices)
    B = {decomposition[value] for value in apery}
    assert len(B) == m
    assert all(step(point, axis, -1) in B
               for point in B for axis, coordinate in enumerate(point) if coordinate)
    conductor = maximum - m + 1
    left_count = sum(member[:conductor])
    return B, maximum, conductor, left_count


def boundary(B, dimension):
    return {point: sum(point[axis] + 1 for axis in range(dimension)
                       if step(point, axis) not in B) for point in B}


def true_height(D):
    return {point: max(sum(top) - sum(point) for top in D if below(point, top))
            for point in D}


def positive_atoms(B, weights, m, target):
    dimension = len(weights)

    def phi(point):
        return sum(a * b for a, b in zip(point, weights)) % m

    values = {point: (target - phi(point)) % m for point in B}
    assert set(values.values()) == set(range(m))
    tree_sum = Counter()
    gamma_sum = 0
    for root in B:
        degree = sum(root)
        if not degree:
            continue
        numerator = sum(root[axis] * values[step(root, axis, -1)]
                        for axis in range(dimension) if root[axis])
        numerator -= (degree - 1) * values[root] + target
        assert numerator % m == 0
        gamma_sum += numerator // m
        prefix = (0,) * dimension
        for axis in range(dimension):
            key = root[:axis] + root[axis + 1 :]
            for _ in range(root[axis]):
                numerator = values[step(prefix, axis)] + values[step(root, axis, -1)]
                numerator -= values[root] + values[prefix]
                assert numerator % m == 0
                tree_sum[axis, key] += numerator // m
                prefix = step(prefix, axis)
        assert prefix == root
    assert sum(tree_sum.values()) == gamma_sum
    atoms = []
    positive = Counter()
    negative_mass = 0
    for axis in range(dimension):
        length = {}
        for point in B:
            key = point[:axis] + point[axis + 1 :]
            length[key] = max(length.get(key, -1), point[axis])
        for key, top_coordinate in sorted(length.items()):
            prefix = key[:axis] + (0,) * (dimension - axis)
            tip = key[:axis] + (top_coordinate,) + key[axis:]
            signed_terms = []
            for coordinate in range(top_coordinate):
                point = key[:axis] + (coordinate,) + key[axis:]
                suffix = (0,) * axis + (coordinate,) + key[axis:]
                beta = phi(suffix)
                term = int(values[prefix] < beta) - int(beta >= m - values[tip])
                signed_terms.append(term)
                if term == 1:
                    assert any(point) and step(point, axis) in B
                    atoms.append({"axis": axis, "source": point, "tip": tip, "beta": beta})
            psi = sum(signed_terms)
            assert psi == tree_sum[axis, key]
            assert not (1 in signed_terms and -1 in signed_terms)
            if psi > 0:
                positive[tip] += psi
            else:
                negative_mass -= psi
    assert len(atoms) == sum(positive.values())
    assert sum(positive.values()) - negative_mass == gamma_sum
    return atoms, positive, negative_mass, gamma_sum, values


def all_support_cuts(B, original_boundary, positive, H, free_pool):
    support = sorted(positive)
    assert len(support) <= 3, "This verifier only checks the stated small supports"
    total = sum(positive.values())
    ideal_cache = {}
    support_capacity = {}
    for mask in range(1 << len(support)):
        chosen = [point for index, point in enumerate(support) if mask >> index & 1]
        D = frozenset(point for point in B if any(below(point, tip) for tip in chosen))
        heights = true_height(D)
        capacity = sum(original_boundary[point] * heights[point] for point in D)
        demand = sum(positive[point] for point in D)
        ideal_cache[D] = (demand, capacity)
        support_capacity[mask] = capacity
    for left in support_capacity:
        for right in support_capacity:
            assert support_capacity[left] + support_capacity[right] >= (
                support_capacity[left | right] + support_capacity[left & right])
    maximum = max(demand - capacity for demand, capacity in ideal_cache.values())
    omission = min(total - demand + capacity for demand, capacity in ideal_cache.values())
    assert maximum == total - omission
    assert (maximum > free_pool) == (omission <= H - 1)
    full_height = true_height(B)
    C = sum(original_boundary[point] * full_height[point] for point in B)
    records = []
    for D, (demand, capacity) in sorted(ideal_cache.items(), key=lambda pair: (len(pair[0]), sorted(pair[0]))):
        heights = true_height(D)
        outside_capacity = sum(original_boundary[point] * full_height[point] for point in B - D)
        lost_height_capacity = sum(original_boundary[point] * (full_height[point] - heights[point])
                                   for point in D)
        omitted = total - demand
        assert demand - capacity - free_pool == H - C + outside_capacity + lost_height_capacity - omitted
        records.append({
            "ideal": [list(point) for point in sorted(D)],
            "positive_demand": demand,
            "capacity_using_original_boundary_and_subideal_height": capacity,
            "omitted_positive_demand": omitted,
            "omission_plus_capacity": omitted + capacity,
            "deficit_before_free_pool": demand - capacity,
        })
    zero_neighborhood = []
    for tip in support:
        D = {point for point in B if below(point, tip)}
        capacity = sum(original_boundary[point] * (sum(tip) - sum(point)) for point in D)
        predecessor_capacity = sum(original_boundary[step(tip, axis, -1)]
                                   for axis, coordinate in enumerate(tip) if coordinate)
        assert (capacity > 0) == (predecessor_capacity > 0)
        if capacity == 0:
            zero_neighborhood.append(list(tip))
    return {
        "positive_support": [{"tip": list(point), "demand": positive[point]} for point in support],
        "comparable_positive_tip_pair": [[list(left), list(right)] for left, right in combinations(support, 2)
                                          if below(left, right) or below(right, left)],
        "zero_neighborhood_positive_tip": zero_neighborhood,
        "support_subset_count": 1 << len(support),
        "distinct_generated_ideal_count": len(ideal_cache),
        "maximum_exact_cut_deficit": maximum,
        "minimum_omission_plus_capacity": omission,
        "cut": records,
    }


def first_layer_check(B, original_boundary, atoms, target, m):
    nonzero = [point for point in B if any(point)]
    structural = all(original_boundary[point] >= sum(step(point, axis) in B
                                                     for axis in range(1, len(point)))
                     for point in nonzero)
    loads = Counter(atom["source"] for atom in atoms if atom["axis"] != 0)
    actual = all(amount <= original_boundary[point] for point, amount in loads.items())
    if structural:
        assert actual
    root_labels = [atom["beta"] for atom in atoms if atom["axis"] == 0]
    assert len(set(root_labels)) == len(root_labels)
    assert all(target < label < m for label in root_labels)
    assert len(root_labels) <= m - 1 - target
    if actual:
        used = set()
        for point, amount in loads.items():
            slots = [(axis, copy) for axis in range(len(point)) if step(point, axis) not in B
                     for copy in range(point[axis] + 1)]
            selected = [atom for atom in atoms if atom["axis"] != 0 and atom["source"] == point]
            assert len(selected) == amount
            for atom, (axis, copy) in zip(selected, slots):
                assert below(point, atom["tip"]) and sum(atom["tip"]) - sum(point) >= 1
                slot = point, axis, copy, 1
                assert slot not in used
                used.add(slot)
    return {"structural_first_layer_condition": structural,
            "actual_positive_atom_first_layer_condition": actual,
            "first_axis_root_label": sorted(root_labels)}


def pure_branch_match(B, atoms, core_axis, target, m):
    core = set(core_axis)
    external = [axis for axis in range(len(next(iter(B)))) if axis not in core]
    assert len(external) >= len(core) - 1
    for point in B:
        if any(point[axis] for axis in external):
            assert sum(coordinate != 0 for coordinate in point) == 1
    first_core = min(core)
    assigned_external = dict(zip(sorted(core - {first_core}), external))
    root_labels = []
    slots = set()
    for atom in atoms:
        axis, point, tip = atom["axis"], atom["source"], atom["tip"]
        if axis == first_core or axis in external:
            assert all(point[earlier] == 0 for earlier in range(axis))
            root_labels.append(atom["beta"])
        else:
            destination_axis = assigned_external[axis]
            assert any(point) and step(point, destination_axis) not in B
            assert below(point, tip) and sum(tip) - sum(point) >= 1
            slot = point, destination_axis, 0, 1
            assert slot not in slots
            slots.add(slot)
    assert len(root_labels) == len(set(root_labels))
    assert all(target < value < m for value in root_labels)
    assert len(root_labels) <= m - 1 - target
    assert len(slots) + len(root_labels) == len(atoms)
    return {"earliest_core_axis": first_core + 1,
            "root_label": sorted(root_labels), "geometric_atom_count": len(slots),
            "geometric_slot": [{"source": list(point), "axis": axis + 1, "copy": copy, "level": level}
                               for point, axis, copy, level in sorted(slots)]}


def check_case(name, m, original_weights, order, core_original=None):
    weights = tuple(original_weights[index] for index in order)
    B, maximum, conductor, left_count = independently_rebuild(m, weights)
    target = maximum % m
    b = boundary(B, len(weights))
    h = true_height(B)
    atoms, positive, negative, G, values = positive_atoms(B, weights, m, target)
    L0 = m - 1 - target
    pool = L0 + negative
    H = G - L0
    C = sum(b[point] * h[point] for point in B)
    K = sum(b[point] * ((maximum - sum(a * w for a, w in zip(point, weights))) // m) for point in B)
    R = sum(b[point] * values[point] for point in B)
    Q = (len(weights) - 1) * m * (m - 1) // 2
    assert Q - R == m * H
    assert K - H == (len(weights) + 1) * left_count - conductor
    cuts = all_support_cuts(B, b, positive, H, pool)
    network = ancestor_transport(B, b, h, positive, pool)
    assert network["maximum_lower_ideal_deficit"] == cuts["maximum_exact_cut_deficit"]
    assert network["maximum_geometric_integer_flow"] == cuts["minimum_omission_plus_capacity"]
    result = {"name": name, "m": m, "weights": list(weights),
              "original_axis_order": [index + 1 for index in order], "M": maximum, "r": target,
              "H": H, "C": C, "K": K, "P_Psi": sum(positive.values()),
              "negative_Psi_mass": negative, "L0": L0, "free_pool": pool,
              "maximum_geometric_flow": network["maximum_geometric_integer_flow"],
              "free_pool_used": network["free_pool_used"],
              "candidate_holds": network["candidate_holds"]}
    result.update(cuts)
    result.update(first_layer_check(B, b, atoms, target, m))
    if core_original is not None:
        core_axis = [position for position, original in enumerate(order) if original in core_original]
        result["any_order_pure_branch_match"] = pure_branch_match(B, atoms, core_axis, target, m)
        assert cuts["maximum_exact_cut_deficit"] <= L0
    return result, B, atoms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    started = perf_counter()
    started_cpu = process_time()
    w14 = (22, 23, 57, 61, 62, 63)
    w20 = (32, 33, 81, 82, 83, 87, 88, 89, 90, 91, 94, 95)
    case_input = [
        ("14_core_first", 14, w14, tuple(range(6)), {0, 1}),
        ("14_interleaved", 14, w14, (2, 0, 3, 4, 5, 1), {0, 1}),
        ("20_core_first", 20, w20, tuple(range(12)), {0, 1}),
        ("20_interleaved", 20, w20, (2, 0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 1), {0, 1}),
        ("6_comparable_tip", 6, (8, 9), (0, 1), None),
        ("28_product", 28, (44, 46, 114, 122, 124, 126, 141), tuple(range(7)), None),
    ]
    records = []
    built = {}
    for item in case_input:
        record, B, atoms = check_case(*item)
        records.append(record)
        built[item[0]] = B, atoms
        assert perf_counter() - started < 15, "Fixed certificate wall-clock budget exceeded"
    base, _ = built["14_core_first"]
    product, product_atoms = built["28_product"]
    assert product == {point + (level,) for point in base for level in range(2)}
    assert len(product_atoms) == 2
    assert {atom["tip"] for atom in product_atoms} == {
        (1, 2, 0, 0, 0, 0, level) for level in range(2)
    }
    for atom in product_atoms:
        layer = atom["tip"][-1]
        source = (1, 0, 0, 0, 0, 0, layer)
        assert step(source, 2) not in product
        assert below(source, atom["tip"]) and sum(atom["tip"]) - sum(source) == 2
    comparable = next(record for record in records if record["name"] == "6_comparable_tip")
    assert comparable["positive_support"] == [{"tip": [2, 0], "demand": 1}, {"tip": [2, 1], "demand": 2}]
    assert comparable["zero_neighborhood_positive_tip"] == [[2, 0]]
    assert comparable["maximum_exact_cut_deficit"] == 1
    assert comparable["maximum_geometric_flow"] == 2 and comparable["free_pool_used"] == 1
    source = Path(__file__)
    dependency = source.with_name("carry_transport_check.py")
    output = {"scope": "Six fixed presentations: 14/20 in two orders, 6, and one product of factor two.",
              "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "flow_dependency_sha256": hashlib.sha256(dependency.read_bytes()).hexdigest(),
              "elapsed_seconds": perf_counter() - started,
              "cpu_seconds": process_time() - started_cpu,
              "all_checks_pass": True, "case": records}
    arguments.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"all_checks_pass": True, "elapsed_seconds": output["elapsed_seconds"],
                      "cpu_seconds": output["cpu_seconds"],
                      "case": [{key: record[key] for key in (
                          "name", "m", "r", "H", "C", "P_Psi", "maximum_exact_cut_deficit",
                          "minimum_omission_plus_capacity", "free_pool", "free_pool_used")}
                               for record in records]}))


if __name__ == "__main__":
    main()
