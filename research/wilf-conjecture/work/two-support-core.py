"""Verify the finite four-generator core in two-support-budget.md.

This is a bounded shape and cyclic-label certificate, not a semigroup scan.
The paper proves that every remaining shape occurs in the finite domain here.
Only Python's standard library is used. Run with uv from the repository root.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import resource
import time


CPU_LIMIT_SECONDS = 12
ROW_REPRESENTATIVES = (
    (1,), (2,), (2, 1), (3, 1), (3, 2), (3, 1, 1),
    (3, 2, 1), (4, 2, 1), (4, 3, 2, 1),
)
AXIS_PAIRS = tuple(combinations(range(3), 2))
AXIS_PERMUTATIONS = tuple(permutations(range(3)))


def transpose(rows):
    return tuple(sum(width > i for width in rows) for i in range(rows[0]))


def geometry(points, dimension):
    """Compute exact upper-path height and original boundary multiplicity."""
    heights = {}
    capacity = 0
    for point in sorted(points, key=sum, reverse=True):
        children = [point[:i] + (point[i] + 1,) + point[i + 1:]
                    for i in range(dimension)]
        heights[point] = max((heights[q] + 1 for q in children if q in points), default=0)
        boundary = sum(point[i] + 1 for i, q in enumerate(children) if q not in points)
        capacity += boundary * heights[point]
    return heights, capacity


def plane(rows):
    points = {(x, y) for y, width in enumerate(rows) for x in range(width)}
    heights, _ = geometry(points, 2)
    defect = -len(points)
    for x, y in points:
        boundary = 1
        boundary += (x + 2) * ((x + 1, y) not in points)
        boundary += (y + 2) * ((x, y + 1) not in points)
        defect += boundary * heights[x, y]
    return points, defect


def orbit_key(points):
    return min(tuple(sorted(tuple(point[i] for i in order) for point in points))
               for order in AXIS_PERMUTATIONS)


def decode_shape(points):
    lengths = tuple(max(p[i] for p in points if sum(p) == p[i]) for i in range(3))
    rows = []
    for i, j in AXIS_PAIRS:
        pairs = {(p[i], p[j]) for p in points
                 if p[i] > 0 and p[j] > 0 and sum(p) == p[i] + p[j]}
        rows.append(tuple(max(x for x, y in pairs if y == level)
                          for level in range(1, max((y for x, y in pairs), default=0) + 1)))
    return lengths, tuple(rows)


def label_certificate(points, m):
    """Check every ordered triple of distinct, nonzero labels modulo m."""
    checked = 0
    feasible = []
    for labels in permutations(range(1, m), 3):
        checked += 1
        residues = {(p[0] * labels[0] + p[1] * labels[1] + p[2] * labels[2]) % m
                    for p in points}
        if len(residues) == m:
            feasible.append(labels)
    return {'ordered_triples_checked': checked,
            'feasible_count': len(feasible), 'feasible': feasible}


def verify():
    resource.setrlimit(resource.RLIMIT_CPU, (CPU_LIMIT_SECONDS, CPU_LIMIT_SECONDS + 1))
    started = time.process_time()
    shapes = ((),) + tuple(sorted(set(ROW_REPRESENTATIVES)
                                 | {transpose(rows) for rows in ROW_REPRESENTATIVES}))
    plane_data = {rows: plane(rows) for rows in shapes}
    assert len(shapes) == 14
    assert all(defect <= 3 for _, defect in plane_data.values())
    counts = {'plane_shapes_including_empty': len(shapes), 'plane_triples': 0,
              'axis_length_choices': 0, 'shapes_modulo_coordinate_permutation': 0,
              'support_budget_paid': 0, 'degree_budget_paid': 0,
              'weight_box_paid': 0, 'cyclic_label_excluded': 0,
              'ordered_label_triples_checked': 0}
    seen = set()
    records = []
    for rows_by_pair in product(shapes, repeat=3):
        if sum(plane_data[rows][1] for rows in rows_by_pair) >= 0:
            continue
        if not any(any(x + y >= 2 for x, y in plane_data[rows][0]) for rows in rows_by_pair):
            continue
        counts['plane_triples'] += 1
        mixed = set()
        maximum_incident = [0, 0, 0]
        for (i, j), rows in zip(AXIS_PAIRS, rows_by_pair):
            for x, y in plane_data[rows][0]:
                point = [0, 0, 0]
                point[i], point[j] = x + 1, y + 1
                mixed.add(tuple(point))
                maximum_incident[i] = max(maximum_incident[i], x + 1)
                maximum_incident[j] = max(maximum_incident[j], y + 1)
        length_ranges = [range(max(1, p), p + 3) for p in maximum_incident]
        for lengths in product(*length_ranges):
            counts['axis_length_choices'] += 1
            points = mixed | {(0, 0, 0)}
            for i, length in enumerate(lengths):
                for a in range(1, length + 1):
                    point = [0, 0, 0]
                    point[i] = a
                    points.add(tuple(point))
            key = orbit_key(points)
            if key in seen:
                continue
            seen.add(key)
            counts['shapes_modulo_coordinate_permutation'] += 1
            points = set(key)
            lengths, canonical_rows = decode_shape(points)
            _, capacity = geometry(points, 3)
            support_bound = sum(sum(value > 0 for value in p) == 2 for p in points)
            degree_bound = sum(max(sum(p) - 2, 0) for p in points)
            if capacity >= support_bound:
                counts['support_budget_paid'] += 1
                continue
            if capacity >= degree_bound:
                counts['degree_budget_paid'] += 1
                continue
            m = len(points)
            degree = max(map(sum, points))
            coefficients = tuple(sum(p[i] for p in points) for i in range(3))
            ratio = sum(Fraction(a, length) for a, length in zip(coefficients, lengths))
            slope = 3 - 4 * ratio / m
            lower_bound = slope * degree * (m + 1) - (m - 1)
            record = {'id': len(records), 'm': m, 'axis_length': lengths,
                      'plane_rows': canonical_rows, 'capacity': capacity,
                      'support_bound': support_bound, 'degree_bound': degree_bound,
                      'maximum_degree': degree, 'weight_coefficient': coefficients,
                      'weight_box_slope': str(slope), 'weight_box_lower_bound': str(lower_bound),
                      'canonical_points': key}
            if slope >= 0 and lower_bound > -1:
                record['certificate'] = 'weight_box_and_integrality'
                counts['weight_box_paid'] += 1
            else:
                label_check = label_certificate(points, m)
                record['certificate'] = 'cyclic_label_exclusion'
                record['label_check'] = label_check
                counts['ordered_label_triples_checked'] += label_check['ordered_triples_checked']
                if label_check['feasible_count']:
                    raise AssertionError(('unresolved shape', record))
                counts['cyclic_label_excluded'] += 1
            records.append(record)
            if time.process_time() - started > CPU_LIMIT_SECONDS - 1:
                raise RuntimeError('soft CPU limit exceeded; no complete certificate emitted')
    assert len(records) == counts['weight_box_paid'] + counts['cyclic_label_excluded']
    assert counts['shapes_modulo_coordinate_permutation'] == (
        counts['support_budget_paid'] + counts['degree_budget_paid'] + len(records))
    source = Path(__file__).resolve()
    return {'schema_version': 1, 'complete': True, 'source_sha256': sha256(source.read_bytes()).hexdigest(),
            'purpose': 'finite shape certificate after the paper reduction; no semigroup or genus scan',
            'cpu_limit_seconds': CPU_LIMIT_SECONDS, 'cpu_seconds': time.process_time() - started,
            'counts': counts, 'nonnegative_geometric_budget_failures': records}


if __name__ == '__main__':
    result = verify()
    destination = Path(__file__).with_suffix('.json')
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items()
                      if key != 'nonnegative_geometric_budget_failures'}, indent=2))
