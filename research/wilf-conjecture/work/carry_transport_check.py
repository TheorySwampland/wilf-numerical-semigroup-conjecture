"""Verify layered ancestor transport on three fixed Apéry certificates."""

from __future__ import annotations

import argparse
from collections import Counter, deque
import hashlib
import heapq
import json
from pathlib import Path
from time import perf_counter


def increment(point, axis, amount=1):
    return point[:axis] + (point[axis] + amount,) + point[axis + 1 :]


def below(left, right):
    return all(a <= b for a, b in zip(left, right))


def canonical_apery(m, weights):
    """Use a shortest path calculation, then choose lexicographic decompositions."""
    infinity = m * max(weights) + 1
    distance = [infinity] * m
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        cost, residue = heapq.heappop(queue)
        if distance[residue] != cost:
            continue
        for weight in weights:
            target = (residue + weight) % m
            candidate = cost + weight
            if candidate < distance[target]:
                distance[target] = candidate
                heapq.heappush(queue, (candidate, target))
    assert max(distance) < infinity
    representative = {0: (0,) * len(weights)}
    for residue in sorted(range(1, m), key=distance.__getitem__):
        choices = []
        for axis, weight in enumerate(weights):
            previous = (residue - weight) % m
            if distance[previous] + weight == distance[residue]:
                choices.append(increment(representative[previous], axis))
        representative[residue] = min(choices)
    B = set(representative.values())
    assert len(B) == m
    for point in B:
        value = sum(a * b for a, b in zip(point, weights))
        assert distance[value % m] == value
        for axis, coordinate in enumerate(point):
            if coordinate:
                assert increment(point, axis, -1) in B
    return B, distance


def geometry(B, dimension):
    boundary = {
        point: sum(
            point[axis] + 1
            for axis in range(dimension)
            if increment(point, axis) not in B
        )
        for point in B
    }
    height = {}
    for point in sorted(B, key=sum, reverse=True):
        height[point] = max(
            [0]
            + [
                1 + height[increment(point, axis)]
                for axis in range(dimension)
                if increment(point, axis) in B
            ]
        )
    return boundary, height


def fiber_demand(B, residues, m, target):
    dimension = len(residues)

    def phi(point):
        return sum(a * b for a, b in zip(point, residues)) % m

    values = {point: (target - phi(point)) % m for point in B}
    assert set(values.values()) == set(range(m))
    positive = Counter()
    negative_mass = 0
    fiber_record = []
    for axis in range(dimension):
        lengths = {}
        for point in B:
            key = point[:axis] + point[axis + 1 :]
            lengths[key] = max(lengths.get(key, -1), point[axis])
        for key, length in sorted(lengths.items()):
            prefix = key[:axis] + (0,) * (dimension - axis)
            tip = key[:axis] + (length,) + key[axis:]
            q = values[prefix]
            s = values[tip]
            beta = [
                phi((0,) * axis + (index,) + key[axis:])
                for index in range(length)
            ]
            psi = sum(int(q < value) - int(value >= m - s) for value in beta)
            if psi > 0:
                positive[tip] += psi
            elif psi < 0:
                negative_mass -= psi
            if psi:
                fiber_record.append(
                    {"axis": axis + 1, "tip": list(tip), "Psi": psi}
                )
    gamma_total = 0
    for point in B:
        degree = sum(point)
        if not degree:
            continue
        numerator = sum(
            coordinate * values[increment(point, axis, -1)]
            for axis, coordinate in enumerate(point)
            if coordinate
        ) - (degree - 1) * values[point] - target
        assert numerator % m == 0
        gamma_total += numerator // m
    assert sum(positive.values()) - negative_mass == gamma_total
    return positive, negative_mass, gamma_total, values, fiber_record


class IntegerFlow:
    def __init__(self, size):
        self.graph = [[] for _ in range(size)]

    def edge(self, source, target, capacity):
        position = len(self.graph[source])
        reverse = len(self.graph[target])
        self.graph[source].append([target, capacity, reverse, capacity])
        self.graph[target].append([source, 0, position, 0])
        return source, position

    def used(self, reference):
        source, position = reference
        edge = self.graph[source][position]
        return edge[3] - edge[1]

    def maximum(self, source, sink):
        result = 0
        while True:
            previous = [None] * len(self.graph)
            previous[source] = (-1, -1)
            queue = deque([source])
            while queue and previous[sink] is None:
                node = queue.popleft()
                for position, edge in enumerate(self.graph[node]):
                    target, capacity = edge[:2]
                    if capacity and previous[target] is None:
                        previous[target] = node, position
                        queue.append(target)
            if previous[sink] is None:
                break
            amount = None
            node = sink
            while node != source:
                parent, position = previous[node]
                capacity = self.graph[parent][position][1]
                amount = capacity if amount is None else min(amount, capacity)
                node = parent
            node = sink
            while node != source:
                parent, position = previous[node]
                edge = self.graph[parent][position]
                edge[1] -= amount
                self.graph[node][edge[2]][1] += amount
                node = parent
            result += amount
        reachable = {source}
        queue = [source]
        for node in queue:
            for target, capacity, _, _ in self.graph[node]:
                if capacity and target not in reachable:
                    reachable.add(target)
                    queue.append(target)
        cut_capacity = sum(
            original
            for node in reachable
            for target, _, _, original in self.graph[node]
            if target not in reachable
        )
        assert cut_capacity == result
        return result, reachable, cut_capacity


def ancestor_transport(B, boundary, height, positive, free_pool):
    """Supply (y, level) only reaches t >= y with level <= |t-y|."""
    tips = sorted(positive)
    supplies = [
        (point, level)
        for point in sorted(B)
        if boundary[point]
        for level in range(1, height[point] + 1)
    ]
    source = 0
    supply_node = {supply: index + 1 for index, supply in enumerate(supplies)}
    tip_node = {
        tip: len(supplies) + index + 1 for index, tip in enumerate(tips)
    }
    sink = len(supplies) + len(tips) + 1
    network = IntegerFlow(sink + 1)
    demand_total = sum(positive.values())
    infinity = demand_total + sum(boundary[p] for p, _ in supplies) + 1
    for supply in supplies:
        network.edge(source, supply_node[supply], boundary[supply[0]])
    delivery_edge = {}
    for supply in supplies:
        point, level = supply
        for tip in tips:
            if below(point, tip) and level <= sum(tip) - sum(point):
                delivery_edge[supply, tip] = network.edge(
                    supply_node[supply], tip_node[tip], infinity
                )
    for tip in tips:
        network.edge(tip_node[tip], sink, positive[tip])
    value, reachable, min_cut = network.maximum(source, sink)
    sink_side_tips = [tip for tip in tips if tip_node[tip] not in reachable]
    ideal = {point for point in B if any(below(point, tip) for tip in sink_side_tips)}
    ideal_height = {
        point: max(sum(top) - sum(point) for top in ideal if below(point, top))
        for point in ideal
    }
    ideal_capacity = sum(boundary[p] * ideal_height[p] for p in ideal)
    ideal_demand = sum(positive[p] for p in ideal)
    maximum_deficit = demand_total - value
    assert maximum_deficit == ideal_demand - ideal_capacity

    atom_cursor = Counter()
    received = Counter()
    atoms = []
    for (supply, tip), reference in delivery_edge.items():
        point, level = supply
        amount = network.used(reference)
        assert isinstance(amount, int) and amount >= 0
        boundary_copies = [
            (axis, copy)
            for axis in range(len(point))
            if increment(point, axis) not in B
            for copy in range(point[axis] + 1)
        ]
        for _ in range(amount):
            axis, copy = boundary_copies[atom_cursor[supply]]
            atom_cursor[supply] += 1
            received[tip] += 1
            atoms.append(
                {
                    "source": list(point),
                    "axis": axis + 1,
                    "copy": copy,
                    "level": level,
                    "tip": list(tip),
                }
            )
    assert len(atoms) == value
    assert len({(tuple(a["source"]), a["axis"], a["copy"], a["level"]) for a in atoms}) == value
    for atom in atoms:
        point, tip = tuple(atom["source"]), tuple(atom["tip"])
        axis, level = atom["axis"] - 1, atom["level"]
        assert increment(point, axis) not in B
        assert 0 <= atom["copy"] <= point[axis]
        assert below(point, tip)
        assert 1 <= level <= sum(tip) - sum(point) <= height[point]
    remaining = {tip: positive[tip] - received[tip] for tip in tips}
    assert min(remaining.values(), default=0) >= 0
    assert sum(remaining.values()) == maximum_deficit
    free_delivery = []
    free_remaining = free_pool
    for tip in tips:
        amount = min(remaining[tip], free_remaining)
        if amount:
            free_delivery.append({"tip": list(tip), "amount": amount})
            free_remaining -= amount
    return {
        "supply_node_count": len(supplies),
        "allowed_supply_tip_edge_count": len(delivery_edge),
        "maximum_geometric_integer_flow": value,
        "minimum_cut_capacity": min_cut,
        "maximum_lower_ideal_deficit": maximum_deficit,
        "min_cut_ideal": [list(point) for point in sorted(ideal)],
        "min_cut_ideal_demand": ideal_demand,
        "min_cut_ideal_capacity_with_original_boundary": ideal_capacity,
        "geometric_transport_atom": atoms,
        "free_pool_delivery": free_delivery,
        "free_pool_used": free_pool - free_remaining,
        "unmatched_after_free_pool": max(0, maximum_deficit - free_pool),
        "candidate_holds": maximum_deficit <= free_pool,
    }


def fixed_case(m, weights, target):
    B, apery = canonical_apery(m, weights)
    dimension = len(weights)
    boundary, height = geometry(B, dimension)
    residues = tuple(weight % m for weight in weights)
    positive, negative, G, values, fibers = fiber_demand(B, residues, m, target)
    root_pool = m - 1 - target
    free_pool = root_pool + negative
    C = sum(boundary[point] * height[point] for point in B)
    R = sum(boundary[point] * values[point] for point in B)
    Q = (dimension - 1) * m * (m - 1) // 2
    assert Q - R == m * (G - root_pool)
    maximum = max(apery)
    K = sum(
        boundary[point]
        * ((maximum - sum(a * b for a, b in zip(point, weights))) // m)
        for point in B
    )
    result = {
        "m": m,
        "weights": list(weights),
        "target": target,
        "actual_maximum_target": maximum % m,
        "target_is_actual_maximum": target == maximum % m,
        "dimension": dimension,
        "C": C,
        "actual_K": K,
        "G": G,
        "H": G - root_pool,
        "positive_Psi_mass": sum(positive.values()),
        "negative_Psi_mass": negative,
        "root_pool_L0": root_pool,
        "free_pool_A": free_pool,
        "nonzero_fiber": fibers,
    }
    result.update(ancestor_transport(B, boundary, height, positive, free_pool))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    started = perf_counter()
    cases = [
        (14, (22, 23, 57, 61, 62, 63), 13),
        (20, (32, 33, 81, 82, 83, 87, 88, 89, 90, 91, 94, 95), 19),
        (83, (558, 580, 823, 161, 817, 559), 22),
    ]
    records = []
    for case in cases:
        records.append(fixed_case(*case))
        assert perf_counter() - started < 10, "Fixed certificate budget exceeded"
    source = Path(__file__)
    result = {
        "scope": "Three fixed certificates only; no enumeration or random search.",
        "candidate": "Layered ancestor transport using original boundary multiplicity.",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "elapsed_seconds": perf_counter() - started,
        "all_certificates_pass": all(record["candidate_holds"] for record in records),
        "case": records,
    }
    arguments.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "all_certificates_pass": result["all_certificates_pass"],
        "elapsed_seconds": result["elapsed_seconds"],
        "case": [{key: record[key] for key in (
            "m", "target", "H", "C", "positive_Psi_mass", "negative_Psi_mass",
            "maximum_geometric_integer_flow", "minimum_cut_capacity",
            "maximum_lower_ideal_deficit", "free_pool_A", "unmatched_after_free_pool",
        )} for record in records],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
