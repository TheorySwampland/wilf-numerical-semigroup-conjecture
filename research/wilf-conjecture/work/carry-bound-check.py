"""Check geometric lower bounds for Apéry fiber-top carries using exact integers."""

import argparse
import hashlib
import heapq
import json
import math
import random
from pathlib import Path


def apery(m, weights):
    dimension = len(weights)
    zero = (0,) * dimension
    best = [None] * m
    best[0] = (0, zero)
    queue = [(0, zero, 0)]
    while queue:
        value, point, residue = heapq.heappop(queue)
        if best[residue] != (value, point):
            continue
        for i, weight in enumerate(weights):
            successor = list(point)
            successor[i] += 1
            successor = tuple(successor)
            target = (residue + weight) % m
            candidate = (value + weight, successor)
            if best[target] is None or candidate < best[target]:
                best[target] = candidate
                heapq.heappush(queue, (*candidate, target))
    return best


def analyze(m, weights, include_points=False):
    dimension = len(weights)
    best = apery(m, weights)
    if any(item is None for item in best):
        return None
    values = [item[0] for item in best]
    # Ensure d+1 really is the embedding dimension, including multiplicity m.
    for weight in weights:
        residue = weight % m
        if values[residue] != weight or any(
            values[j] + values[(residue - j) % m] == weight
            for j in range(1, m) if (residue - j) % m
        ):
            return None
    points = {item[1] for item in best}
    point_weight = {point: value for value, point in best}
    residue_weight = [weight % m for weight in weights]
    maximum = max(values)
    target_residue = maximum % m
    threshold = (dimension - 1) * m * (m - 1) // 2
    boundary = {}
    height = {}
    successor_map = {}
    descending = sorted(points, key=lambda point: (-sum(point), point))
    for point in descending:
        successors = []
        multiplicity = 0
        for i in range(dimension):
            successor = list(point)
            successor[i] += 1
            successor = tuple(successor)
            if successor in points:
                successors.append((i, successor))
            else:
                multiplicity += point[i] + 1
            if point[i]:
                predecessor = list(point)
                predecessor[i] -= 1
                assert tuple(predecessor) in points
        boundary[point] = multiplicity
        successor_map[point] = successors
        height[point] = max((height[child] + 1 for _, child in successors), default=0)
    assert sum(boundary.values()) == dimension * m
    geometric = sum(boundary[point] * height[point] for point in points)
    histogram = [0] * m
    for point in points:
        histogram[point_weight[point] % m] += boundary[point]
    residual_sum = [sum(count * (-residue % m)
                        for residue, count in enumerate(histogram))]
    for residue in range(1, m):
        residual_sum.append(residual_sum[-1] + dimension * m - m * histogram[residue])
    assert all((threshold - value) % m == 0 for value in residual_sum)
    defect = [(threshold - value) // m for value in residual_sum]

    def dynamic_bound(target):
        level = {}
        for point in descending:
            remainder = (target - point_weight[point]) % m
            level[point] = max((level[child] + 1 + int(remainder < residue_weight[i])
                               for i, child in successor_map[point]), default=0)
        return sum(boundary[point] * level[point] for point in points)

    carry = sum(boundary[point] * ((maximum - point_weight[point]) // m)
                for point in points)
    indicator_bound = sum(boundary[point] * (
        height[point] + int((maximum - point_weight[point]) % m < height[point]))
        for point in points)
    dynamic = dynamic_bound(target_residue)
    assert carry >= dynamic >= indicator_bound >= geometric
    value_set = set(values)
    graph_level = {}
    quotient_graph_level = {}
    minimum_terminal_carry = {}
    terminal = []
    for value in sorted(values, reverse=True):
        edges = [(i, value + weight) for i, weight in enumerate(weights)
                 if value + weight in value_set]
        remainder = (maximum - value) % m
        graph_level[value] = max((graph_level[child] + 1
                                  + int(remainder < residue_weight[i])
                                  for i, child in edges), default=0)
        quotient_graph_level[value] = max((quotient_graph_level[child]
                                           + weights[i] // m
                                           + int(remainder < residue_weight[i])
                                           for i, child in edges), default=0)
        if edges:
            minimum_terminal_carry[value] = min(minimum_terminal_carry[child]
                                               for _, child in edges)
        else:
            terminal.append(value)
            minimum_terminal_carry[value] = (maximum - value) // m
        assert ((maximum - value) // m - quotient_graph_level[value]
                == minimum_terminal_carry[value])
    graph_bound = sum(boundary[point] * graph_level[point_weight[point]] for point in points)
    quotient_graph_bound = sum(boundary[point] * quotient_graph_level[point_weight[point]]
                               for point in points)
    terminal_remainder = sum(boundary[point] * minimum_terminal_carry[point_weight[point]]
                             for point in points)
    assert carry >= quotient_graph_bound >= graph_bound >= dynamic
    assert carry == quotient_graph_bound + terminal_remainder
    total_deficit = sum(boundary[point] * (maximum - point_weight[point]) for point in points)
    assert total_deficit == residual_sum[target_residue] + m * carry
    assert total_deficit == dimension * m * maximum - (dimension + 1) * sum(values)
    conductor = maximum - m + 1
    genus = (2 * sum(values) - m * (m - 1)) // (2 * m)
    wilf = (dimension + 1) * (conductor - genus) - conductor
    assert wilf == carry - defect[target_residue]
    minimum_residue = max(range(m), key=lambda residue: defect[residue])
    failing_geometric = [residue for residue in range(m) if geometric < defect[residue]]
    failing_dynamic = [residue for residue in failing_geometric
                       if dynamic_bound(residue) < defect[residue]]
    result = {
        "m": m, "dimension": dimension, "weights": weights,
        "M": maximum, "actual_target": target_residue,
        "threshold": threshold, "conductor": conductor, "genus": genus,
        "wilf_slack": wilf, "K": carry, "C": geometric,
        "indicator_bound": indicator_bound, "dynamic_bound": dynamic,
        "apery_dynamic_bound": graph_bound,
        "apery_quotient_dynamic_bound": quotient_graph_bound,
        "terminal_carry_remainder": terminal_remainder,
        "pseudo_frobenius": sorted(value - m for value in terminal),
        "H_actual": defect[target_residue],
        "H_max": defect[minimum_residue], "H_max_target": minimum_residue,
        "R_actual": residual_sum[target_residue],
        "minimum_geometric_margin": geometric - defect[minimum_residue],
        "actual_geometric_margin": geometric - defect[target_residue],
        "geometric_failing_target": failing_geometric,
        "dynamic_failing_target": failing_dynamic,
    }
    if include_points:
        result["point"] = sorted(points)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations", type=int, default=12000)
    parser.add_argument("--seed", type=int, default=2026090617)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.iterations < 0:
        parser.error("iterations must be nonnegative")
    rng = random.Random(args.seed)
    report = {
        "seed": args.seed, "attempted_iterations": args.iterations,
        "scope": "canonical Apéry downsets of sampled minimal generator sets; geometric and dynamic compensation also checked at every arbitrary target residue",
        "accepted_semigroup": 0, "raw_residual_failure_count": 0,
        "geometric_failure_count": 0, "actual_geometric_failure_count": 0,
        "dynamic_failure_count": 0, "actual_dynamic_failure_count": 0,
        "counterexample": [], "example": [],
    }
    for m, weights in [(5, [7, 9]), (83, [558, 580, 823, 161, 817, 559]),
                       (14, [22, 23, 57, 61, 62, 63])]:
        report["example"].append(analyze(m, weights, include_points=True))
    for iteration in range(args.iterations):
        dimension = rng.randint(2, 12)
        m = rng.randint(dimension + 1, 180)
        residues = rng.sample(range(1, m), dimension)
        if math.gcd(m, *residues) != 1:
            continue
        mode = iteration % 3
        common = rng.randint(1, 12)
        quotients = ([common] * dimension if mode == 0 else
                     [rng.randint(1, 15) for _ in residues] if mode == 1 else
                     [rng.choice([1, 1, 2, 3]) for _ in residues])
        weights = [m * quotient + residue for quotient, residue in zip(quotients, residues)]
        result = analyze(m, weights)
        if result is None:
            continue
        report["accepted_semigroup"] += 1
        report["raw_residual_failure_count"] += int(result["H_max"] > 0)
        report["geometric_failure_count"] += int(bool(result["geometric_failing_target"]))
        report["actual_geometric_failure_count"] += int(result["actual_geometric_margin"] < 0)
        report["dynamic_failure_count"] += int(bool(result["dynamic_failing_target"]))
        report["actual_dynamic_failure_count"] += int(result["actual_target"] in result["dynamic_failing_target"])
        if result["geometric_failing_target"]:
            report["counterexample"].append(analyze(m, weights, include_points=True))
            if len(report["counterexample"]) >= 3:
                report["attempted_iterations"] = iteration + 1
                break
        if (iteration + 1) % 2000 == 0:
            print(f"attempt={iteration + 1} accepted={report['accepted_semigroup']}", flush=True)
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ["counterexample", "example"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
