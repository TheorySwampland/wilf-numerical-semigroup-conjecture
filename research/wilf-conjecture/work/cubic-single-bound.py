"""Exhaust the d <= 3 cubic shapes violating the sharper C >= cubic_count bound."""

from __future__ import annotations

import argparse
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
from time import monotonic

from cubic_bound_check import known_complete_core, shapes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seconds', type=float, default=15)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = monotonic()
    levels = []
    shape_records = []
    counterexample = None
    stop_reason = 'completed_requested_range'
    for dimension in (2, 3):
        record = {'dimension': dimension, 'candidate_shapes': 0, 'known_core_exclusions': 0, 'coefficient_tuples_tested': 0, 'complete': True}
        for points, stats in shapes(dimension):
            if stats['C'] >= stats['cubic_count']:
                continue
            record['candidate_shapes'] += 1
            m = len(points)
            shape_record = {'dimension': dimension, 'm': m, 'B': points, **stats, 'coefficient_tuples_tested': 0}
            if known_complete_core(points, dimension):
                record['known_core_exclusions'] += 1
                shape_record['exclusion'] = 'proved_complete_core_or_full_simplex_obstruction'
                shape_records.append(shape_record)
                continue
            totals = tuple(sum(point[i] for point in points) for i in range(dimension))
            expected = m * (m - 1) // 2 % m
            possible_last = {}
            for value in range(1, m):
                possible_last.setdefault(totals[-1] * value % m, []).append(value)
            for prefix in permutations(range(1, m), dimension - 1):
                target = (expected - sum(a * b for a, b in zip(prefix, totals))) % m
                for last in possible_last.get(target, ()):
                    if last in prefix:
                        continue
                    residues = prefix + (last,)
                    record['coefficient_tuples_tested'] += 1
                    shape_record['coefficient_tuples_tested'] += 1
                    labels = set()
                    for point in points:
                        value = sum(a * b for a, b in zip(point, residues)) % m
                        if value in labels:
                            break
                        labels.add(value)
                    if len(labels) == m:
                        counterexample = {'dimension': dimension, 'm': m, 'residues': residues, 'B': points, **stats}
                        stop_reason = 'counterexample'
                        record['complete'] = False
                        break
                if stop_reason != 'completed_requested_range':
                    break
                if monotonic() - start >= args.seconds:
                    stop_reason = 'time_limit'
                    record['complete'] = False
                    break
            shape_record['exclusion'] = 'full_coefficient_check' if record['complete'] else stop_reason
            shape_records.append(shape_record)
            if not record['complete']:
                break
        levels.append(record)
        if not record['complete']:
            break
    result = {
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'shape_helper_sha256': sha256(Path(__file__).with_name('cubic_bound_check.py').read_bytes()).hexdigest(),
        'requested_scope': 'All full-axis lower sets of maximum degree 3 in dimensions 2 and 3 with C < cubic_count, up to coordinate permutation; every cyclic coefficient tuple after the necessary total-label-sum congruence.',
        'limitation': 'No dimension >= 4 claim. Complete core cases invoke existing proved exclusions; other listed cases use exhaustive integer checks.',
        'levels': levels, 'shape': shape_records,
        'counterexample': counterexample,
        'stop_reason': stop_reason,
        'elapsed_seconds': monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('levels', 'counterexample', 'stop_reason', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
