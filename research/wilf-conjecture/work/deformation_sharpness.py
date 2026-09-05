"""Exact low-dimensional minimization of D / max(weight) on lower sets.

No numerical LP dependency: evaluate every vertex of the maximum-weight
envelope on the normalized weight interval or square. Zero weights are
included only as boundary limits. All labeled lower sets are enumerated,
so normalizing the first weight to be the maximum loses no global case.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path
from time import monotonic

from deformation_bound import next_lower_sets


def partitions(total, maximum=None):
    if total == 0:
        yield ()
        return
    if maximum is None:
        maximum = total
    for first in range(min(total, maximum), 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def primitive(weights):
    divisor = 0
    for value in weights:
        divisor = gcd(divisor, value)
    return tuple(value // divisor for value in weights)


def candidates_2(corners):
    weights = {(1, 0), (1, 1)}
    for left, right in combinations(corners, 2):
        numerator = left[0] - right[0]
        denominator = right[1] - left[1]
        if denominator < 0:
            numerator, denominator = -numerator, -denominator
        if denominator > 0 and 0 < numerator < denominator:
            weights.add(primitive((denominator, numerator)))
    return weights


def candidates_3(points):
    weights = {(1, x, y) for x in (0, 1) for y in (0, 1)}
    for left, right in combinations(points, 2):
        a = left[1] - right[1]
        b = left[2] - right[2]
        c = right[0] - left[0]
        for x in (0, 1):
            if b:
                numerator, denominator = c - a * x, b
                if denominator < 0:
                    numerator, denominator = -numerator, -denominator
                if 0 <= numerator <= denominator:
                    weights.add(primitive((denominator, x * denominator, numerator)))
        for y in (0, 1):
            if a:
                numerator, denominator = c - b * y, a
                if denominator < 0:
                    numerator, denominator = -numerator, -denominator
                if 0 <= numerator <= denominator:
                    weights.add(primitive((denominator, numerator, y * denominator)))
    for left, middle, right in combinations(points, 3):
        a, b = left[1] - middle[1], left[2] - middle[2]
        c = middle[0] - left[0]
        d, e = left[1] - right[1], left[2] - right[2]
        f = right[0] - left[0]
        determinant = a * e - b * d
        if determinant:
            x, y = c * e - b * f, a * f - c * d
            if determinant < 0:
                determinant, x, y = -determinant, -x, -y
            if 0 <= x <= determinant and 0 <= y <= determinant:
                weights.add(primitive((determinant, x, y)))
    return weights


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-size-2', type=int, default=30)
    parser.add_argument('--max-size-3', type=int, default=10)
    parser.add_argument('--seconds', type=float, default=50)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = monotonic()
    checked = 0
    best = None
    witness = None
    levels = []
    timeout = False

    def consider(points, weights):
        nonlocal checked, best, witness
        dimension, cardinality = len(points[0]), len(points)
        totals = tuple(sum(point[i] for point in points) for i in range(dimension))
        for weight in weights:
            maximum = max(sum(a * b for a, b in zip(point, weight)) for point in points)
            deficit = dimension * cardinality * maximum - (dimension + 1) * sum(
                a * b for a, b in zip(totals, weight)
            )
            ratio = Fraction(deficit, weight[0])
            checked += 1
            if best is None or ratio < best:
                best = ratio
                witness = {
                    'dimension': dimension,
                    'cardinality': cardinality,
                    'points': sorted(points),
                    'weights': weight,
                    'deficit': deficit,
                    'maximum_weight': maximum,
                    'ratio': str(ratio),
                    'positive_weights': all(weight),
                }

    for cardinality in range(4, args.max_size_2 + 1):
        count = 0
        for rows in partitions(cardinality):
            if rows[0] < 2 or len(rows) < 2:
                continue
            height = max(length - 1 + y for y, length in enumerate(rows))
            if cardinality == comb(2 + height, 2):
                continue
            points = tuple((x, y) for y, length in enumerate(rows) for x in range(length))
            corners = tuple(
                (length - 1, y)
                for y, length in enumerate(rows)
                if y == len(rows) - 1 or rows[y + 1] < length
            )
            consider(points, candidates_2(corners))
            count += 1
            if monotonic() - started > args.seconds:
                timeout = True
                break
        levels.append({'dimension': 2, 'cardinality': cardinality, 'shapes': count, 'complete': not timeout})
        if timeout:
            break

    level = {frozenset({(0, 0, 0)})}
    if not timeout:
        for cardinality in range(1, args.max_size_3 + 1):
            count = 0
            for lower_set in level:
                if not all(unit in lower_set for unit in ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
                    continue
                height = max(map(sum, lower_set))
                if cardinality == comb(3 + height, 3):
                    continue
                points = tuple(sorted(lower_set))
                consider(points, candidates_3(points))
                count += 1
                if monotonic() - started > args.seconds:
                    timeout = True
                    break
            levels.append({'dimension': 3, 'cardinality': cardinality, 'shapes': count, 'complete': not timeout})
            if timeout or cardinality == args.max_size_3:
                break
            level = next_lower_sets(level, 3)

    result = {
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Exact piecewise-linear minimization over all positive weights, normalized first weight=1 and other weights in [0,1], on all labeled nonsimplex lower sets with every axis active in completed levels.',
        'limitation': 'Finite shape range; does not prove a dimension- or cardinality-uniform half-gap bound.',
        'levels': levels,
        'candidate_weight_cases': checked,
        'minimum_ratio': str(best),
        'witness': witness,
        'counterexample_to_half_gap': witness if best is not None and best < Fraction(1, 2) else None,
        'timed_out': timeout,
        'elapsed_seconds': monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('candidate_weight_cases', 'minimum_ratio', 'timed_out', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
