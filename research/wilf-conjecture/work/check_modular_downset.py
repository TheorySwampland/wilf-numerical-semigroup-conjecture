"""Enumerate finite downsets and check the modular fiber-top conjecture.

All labeled coordinate shapes are retained. Consequently, strictly increasing
nonzero residue vectors suffice: every possible counterexample can be permuted
to this form. Coordinates absent from a shape are excluded; their contribution
equals their contribution to the conjectured bound and can be removed.
"""

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path


def next_layer(shapes, dimension):
    """Add one admissible point; this generates every downset of the next size."""
    result = set()
    for shape in shapes:
        for point in shape:
            for direction in range(dimension):
                successor = list(point)
                successor[direction] += 1
                successor = tuple(successor)
                if successor in shape:
                    continue
                predecessors = (
                    tuple(successor[k] - int(k == i) for k in range(dimension))
                    for i in range(dimension) if successor[i] > 0
                )
                if all(predecessor in shape for predecessor in predecessors):
                    result.add(shape | {successor})
    return result


def verify(dimension, max_size):
    shapes = {frozenset([(0,) * dimension])}
    unit_vectors = [tuple(int(i == j) for i in range(dimension))
                    for j in range(dimension)]
    result = {
        "status": "verified_finite_range",
        "dimension": dimension,
        "min_size": 2,
        "max_size": max_size,
        "scope": "all labeled downsets with every coordinate present; all residue bijections up to simultaneous coordinate permutation; every target residue",
        "inequality": "2 * sum_{i,a} [r - phi(top_i(a))]_m >= (d - 1) * m * (m - 1)",
        "total_residue_maps": 0,
        "total_target_cases": 0,
        "counterexample": None,
        "layer": [],
    }
    for size in range(2, max_size + 1):
        shapes = next_layer(shapes, dimension)
        row = {
            "size": size,
            "all_shape_count": len(shapes),
            "full_dimension_shape_count": 0,
            "residue_map_count": 0,
            "target_case_count": 0,
            "minimum_twice_margin": None,
        }
        for shape in sorted(shapes, key=lambda item: tuple(sorted(item))):
            if not all(unit in shape for unit in unit_vectors):
                continue
            row["full_dimension_shape_count"] += 1
            points = sorted(shape)
            top_points = []
            for point in points:
                for direction in range(dimension):
                    height = max(other[direction] for other in points
                                 if all(point[j] == other[j]
                                        for j in range(dimension) if j != direction))
                    top = list(point)
                    top[direction] = height
                    top_points.append(tuple(top))
            for residue in combinations(range(1, size), dimension):
                images = {sum(x * y for x, y in zip(point, residue)) % size
                          for point in points}
                if len(images) != size:
                    continue
                row["residue_map_count"] += 1
                result["total_residue_maps"] += 1
                top_residues = [sum(x * y for x, y in zip(point, residue)) % size
                                for point in top_points]
                for target in range(size):
                    row["target_case_count"] += 1
                    result["total_target_cases"] += 1
                    remainder_sum = sum((target - value) % size
                                        for value in top_residues)
                    margin = 2 * remainder_sum - (dimension - 1) * size * (size - 1)
                    previous = row["minimum_twice_margin"]
                    row["minimum_twice_margin"] = margin if previous is None else min(previous, margin)
                    if margin < 0:
                        result["status"] = "counterexample_found"
                        result["counterexample"] = {
                            "size": size, "point": points, "residue": residue,
                            "target": target, "remainder_sum": remainder_sum,
                            "twice_margin": margin,
                        }
                        result["layer"].append(row)
                        return result
        result["layer"].append(row)
        print(f"size={size} shapes={len(shapes)} cumulative_cases={result['total_target_cases']}",
              flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=16)
    parser.add_argument("--dimension", type=int, default=3)
    parser.add_argument("--output", type=Path, required=True,
                        help="write the verification result as JSON")
    args = parser.parse_args()
    if args.dimension < 1 or args.max_size < 2:
        parser.error("dimension must be positive and max-size must be at least 2")
    result = verify(args.dimension, args.max_size)
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(f"{result['status']}: {result['total_target_cases']} target cases; {args.output}")
    return int(result["counterexample"] is not None)


if __name__ == "__main__":
    raise SystemExit(main())
