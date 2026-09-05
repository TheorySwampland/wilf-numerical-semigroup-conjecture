"""Check the quadratic residue identity for all representative choices in a finite range."""

from __future__ import annotations

import argparse
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb
from pathlib import Path
from time import monotonic


def check_case(m, residues, pairs):
    d, q = len(residues), len(pairs)
    labels = [(residues[i] + residues[j]) % m for i, j in pairs]
    if sorted([0, *residues, *labels]) != list(range(m)):
        raise ValueError('The selected points are not a complete residue transversal.')
    degree = [0] * d
    for i, j in pairs:
        degree[i] += 1
        degree[j] += 1
    masses = [0] + [d + 1 - value for value in degree] + [d + 2] * q
    C = sum(d + 1 - value for value in degree if value)
    Q = (d - 1) * m * (m - 1) // 2
    sorted_lower = sum(index * value for index, value in enumerate(sorted(masses, reverse=True)))
    H_values = []
    positive_carry_counts = []
    for target in range(m):
        single = [(target - value) % m for value in residues]
        quadratic = [(target - value) % m for value in labels]
        R = sum((d + 1 - degree[i]) * single[i] for i in range(d)) + (d + 2) * sum(quadratic)
        if (Q - R) % m:
            raise ArithmeticError('Nonintegral H.')
        H = (Q - R) // m
        carries = [
            (single[i] + single[j] - target - quadratic[index]) // m
            for index, (i, j) in enumerate(pairs)
        ]
        if any(value not in (-1, 0, 1) for value in carries):
            raise ArithmeticError('Carry outside the derived range.')
        positive_sums = [residues[i] + residues[j] for (i, j), value in zip(pairs, carries) if value == 1]
        for (i, j), value in zip(pairs, carries):
            equivalent = residues[i] > target and residues[j] > target and residues[i] + residues[j] <= m + target
            if (value == 1) != equivalent:
                raise ArithmeticError('Positive-carry characterization failed.')
        if len(positive_sums) != len(set(positive_sums)):
            raise ArithmeticError('Selected pair sums are not distinct.')
        if any(not 2 * target + 2 <= value <= m + target for value in positive_sums):
            raise ArithmeticError('Positive pair sum outside the packing interval.')
        if len(positive_sums) > m - 1 - target:
            raise ArithmeticError('Interval packing bound failed.')
        if H != target - (m - 1) + sum(carries) or H > 0:
            raise ArithmeticError('Quadratic H identity or nonpositivity failed.')
        H_values.append(H)
        positive_carry_counts.append(len(positive_sums))
    return {
        'm': m, 'd': d, 'residues': residues, 'pairs': pairs,
        'degree': degree, 'C': C, 'Q': Q, 'R_sort': sorted_lower,
        'raw_sorting_margin': sorted_lower + m * C - Q,
        'H_values': H_values, 'positive_carry_counts': positive_carry_counts,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-dimension', type=int, default=4)
    parser.add_argument('--seconds', type=float, default=45)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = monotonic()
    sets = bases = shapes = targets = 0
    levels = []
    stopped = False
    for d in range(2, args.max_dimension + 1):
        for m in range(d + 2, comb(d + 2, 2) + 1):
            level = {'d': d, 'm': m, 'bases': 0, 'representative_choices': 0, 'complete': True}
            for residues in combinations(range(1, m), d):
                sets += 1
                missing = set(range(m)) - {0, *residues}
                options = {value: [] for value in sorted(missing)}
                for i, j in combinations_with_replacement(range(d), 2):
                    label = (residues[i] + residues[j]) % m
                    if label in options:
                        options[label].append((i, j))
                if any(not value for value in options.values()):
                    continue
                bases += 1
                level['bases'] += 1
                for pairs in product(*options.values()):
                    check_case(m, residues, pairs)
                    shapes += 1
                    targets += m
                    level['representative_choices'] += 1
                    if monotonic() - started > args.seconds:
                        stopped = True
                        level['complete'] = False
                        break
                if stopped:
                    break
            levels.append(level)
            if stopped:
                break
        if stopped:
            break

    residues = (1, 3, 12, 14, 15)
    missing_pairs = {(0, 3), (1, 2)}
    pairs = tuple(pair for pair in combinations_with_replacement(range(5), 2) if pair not in missing_pairs)
    raw_counterexample = check_case(19, residues, pairs)
    if raw_counterexample['raw_sorting_margin'] >= 0:
        raise ArithmeticError('The independent raw-sorting counterexample was not reproduced.')
    result = {
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Every nonzero residue subset in the completed ranges; every possible choice of one quadratic representative for each missing residue; all target residues. No assumption of positive-cost realizability is needed.',
        'limitation': 'Finite audit of an independently proved general quadratic identity and interval-packing argument.',
        'tested_sets': sets, 'two_sum_bases': bases,
        'representative_choices': shapes, 'target_cases': targets,
        'levels': levels, 'timed_out': stopped,
        'raw_sorting_counterexample': raw_counterexample,
        'elapsed_seconds': monotonic() - started,
        'status': 'passed',
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'representative_choices', 'target_cases', 'timed_out', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
