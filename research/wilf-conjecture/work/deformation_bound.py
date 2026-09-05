"""Independently check the quantitative lower-set deficit bound.

Finite checks support the audit; they do not prove an unbounded theorem or Wilf.
Only the Python standard library is required. Run from the repository root:

UV_CACHE_DIR=/private/tmp/uv-ray-audit-cache uv run --no-project python \
    research/wilf-conjecture/work/deformation_bound.py \
    --output research/wilf-conjecture/work/deformation-bound-verification.json
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb
from pathlib import Path


WEIGHTS = (1, 2, 5, 11, 37, 100)


def simplex(dimension: int, radius: int) -> frozenset[tuple[int, ...]]:
    return frozenset(
        point
        for point in product(range(radius + 1), repeat=dimension)
        if sum(point) <= radius
    )


def next_lower_sets(
    level: set[frozenset[tuple[int, ...]]], dimension: int
) -> set[frozenset[tuple[int, ...]]]:
    """Add every point whose immediate coordinate predecessors are present."""
    result = set()
    for lower_set in level:
        for point in lower_set:
            for direction in range(dimension):
                candidate = tuple(
                    value + int(index == direction)
                    for index, value in enumerate(point)
                )
                if candidate in lower_set:
                    continue
                if all(
                    tuple(
                        value - int(index == predecessor_direction)
                        for index, value in enumerate(candidate)
                    )
                    in lower_set
                    for predecessor_direction in range(dimension)
                    if candidate[predecessor_direction]
                ):
                    result.add(lower_set | {candidate})
    return result


def fiber_tops(
    lower_set: frozenset[tuple[int, ...]], dimension: int
) -> list[tuple[int, ...]]:
    """List each directional top once for each point in its fiber."""
    result = []
    for direction in range(dimension):
        for point in sorted(lower_set):
            result.append(
                max(
                    (
                        other
                        for other in lower_set
                        if all(
                            other[index] == point[index]
                            for index in range(dimension)
                            if index != direction
                        )
                    ),
                    key=lambda other: other[direction],
                )
            )
    return result


def dot(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(left, right))


def check_simplex_cardinality() -> list[dict[str, int]]:
    """Explicitly count C = B_1 - B_(k-1), including boundary cases."""
    results = []
    for dimension in range(1, 5):
        for radius in range(1, 5):
            unit_simplex = simplex(dimension, 1)
            previous_simplex = simplex(dimension, radius - 1)
            differences = {
                tuple(a - b for a, b in zip(left, right))
                for left in unit_simplex
                for right in previous_simplex
            }
            expected = comb(dimension + radius - 1, dimension) + dimension * comb(
                dimension + radius - 2, dimension - 1
            )
            original_size = len(simplex(dimension, radius))
            excess = (radius - 1) * comb(dimension + radius - 2, radius)
            assert len(differences) == expected
            assert original_size == comb(dimension + radius, radius)
            assert expected - original_size == excess
            assert (excess > 0) == (dimension >= 2 and radius >= 2)
            results.append(
                {
                    "dimension": dimension,
                    "radius": radius,
                    "simplex_cardinality": original_size,
                    "difference_set_cardinality": len(differences),
                    "excess": excess,
                }
            )
    return results


def run_checks(max_cardinality: int) -> dict:
    total_cases = 0
    shape_counts = []
    minimum_ratio = None
    minimum_example = None
    for dimension in (2, 3):
        level = {frozenset({(0,) * dimension})}
        unit_points = [
            tuple(int(index == direction) for index in range(dimension))
            for direction in range(dimension)
        ]
        for cardinality in range(1, max_cardinality + 1):
            active_count = 0
            excluded_simplex_count = 0
            checked_shape_count = 0
            for lower_set in sorted(level, key=lambda value: sorted(value)):
                assert len(lower_set) == cardinality
                if not all(point in lower_set for point in unit_points):
                    continue
                active_count += 1
                height = max(map(sum, lower_set))
                assert height <= cardinality - dimension
                if cardinality == comb(dimension + height, dimension):
                    assert lower_set == simplex(dimension, height)
                    excluded_simplex_count += 1
                    continue
                checked_shape_count += 1
                tops = fiber_tops(lower_set, dimension)
                totals = tuple(
                    sum(point[index] for point in lower_set)
                    for index in range(dimension)
                )
                for weights in product(WEIGHTS, repeat=dimension):
                    maximum = max(dot(point, weights) for point in lower_set)
                    deficit = (
                        dimension * cardinality * maximum
                        - (dimension + 1) * dot(totals, weights)
                    )
                    direct_deficit = sum(maximum - dot(top, weights) for top in tops)
                    assert deficit == direct_deficit
                    assert deficit * (height + 1) >= max(weights)
                    assert deficit * height * (height + 1) >= maximum
                    assert (
                        deficit
                        * (cardinality - dimension)
                        * (cardinality - dimension + 1)
                        >= maximum
                    )
                    ratio = Fraction(deficit, max(weights))
                    if minimum_ratio is None or ratio < minimum_ratio:
                        minimum_ratio = ratio
                        minimum_example = {
                            "ratio": str(ratio),
                            "dimension": dimension,
                            "cardinality": cardinality,
                            "height": height,
                            "weights": list(weights),
                            "deficit": deficit,
                            "maximum_weight": maximum,
                            "lower_set": [list(point) for point in sorted(lower_set)],
                        }
                    total_cases += 1
            shape_counts.append(
                {
                    "dimension": dimension,
                    "cardinality": cardinality,
                    "all_lower_sets": len(level),
                    "all_coordinates_active": active_count,
                    "excluded_complete_simplices": excluded_simplex_count,
                    "checked_shapes": checked_shape_count,
                    "weight_cases": checked_shape_count * len(WEIGHTS) ** dimension,
                }
            )
            if cardinality < max_cardinality:
                level = next_lower_sets(level, dimension)
    return {
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": (
            "Every lower set in dimensions 2 and 3 up to max_cardinality, "
            "with every coordinate present and complete simplices excluded; "
            "every ordered weight tuple from the stated finite alphabet."
        ),
        "limitation": "Finite verification only; not an unbounded proof or a Wilf proof.",
        "dimensions": [2, 3],
        "max_cardinality": max_cardinality,
        "weight_alphabet": list(WEIGHTS),
        "checked_weight_cases": total_cases,
        "assertions": [
            "h <= m-d",
            "D = sum over directional fiber tops of (M - weight(top))",
            "D*(h+1) >= max(weights)",
            "D*h*(h+1) >= M",
            "D*(m-d)*(m-d+1) >= M",
        ],
        "shape_counts": shape_counts,
        "minimum_observed_deficit_to_maximum_generator_weight": minimum_example,
        "simplex_cardinality_checks": check_simplex_cardinality(),
        "status": "passed",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-cardinality", type=int, default=8)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    if arguments.max_cardinality < 1:
        parser.error("--max-cardinality must be positive")
    result = run_checks(arguments.max_cardinality)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if arguments.output:
        arguments.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    print(
        json.dumps(
            {
                "status": result["status"],
                "checked_weight_cases": result["checked_weight_cases"],
                "simplex_cardinality_cases": len(result["simplex_cardinality_checks"]),
                "source_sha256": result["source_sha256"],
            }
        )
    )


if __name__ == "__main__":
    main()
