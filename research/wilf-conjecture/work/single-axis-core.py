"""Finite certificate for the paper-proved single-axis triple-support domain.

Enumerates shapes, not numerical semigroups. All arithmetic is exact; the
infinite reduction and the actual-weight criterion are in single-axis-core.md.
Run from the repository root with uv run python and this file's relative path.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import resource
import time


CPU_SOFT = 20
CPU_HARD = 21
PAIRS = ((0, 1), (0, 2), (1, 2))
PERMUTATIONS = tuple(permutations(range(3)))
BOUNDS = {1: (7, 7, 9, 9, 4, 146),
          2: (8, 7, 8, 9, 4, 168),
          3: (8, 6, 3, 5, 3, 158)}


def reserve():
    if time.process_time() > CPU_SOFT - 1:
        raise RuntimeError('CPU reserve reached; no complete certificate emitted')


def partitions(degree, prefix=(), width=None):
    """Every nonempty nonincreasing positive row sequence in Delta_degree."""
    if prefix:
        yield prefix
    level = len(prefix)
    if level <= degree:
        upper = degree + 1 - level
        if width is not None:
            upper = min(upper, width)
        for size in range(1, upper + 1):
            yield from partitions(degree, prefix + (size,), size)


def plane(rows):
    points = {(x, y) for y, width in enumerate(rows) for x in range(width)}
    heights = {}
    boundary = {}
    for x, y in sorted(points, key=sum, reverse=True):
        heights[x, y] = max((heights[v] + 1
                            for v in ((x + 1, y), (x, y + 1)) if v in points), default=0)
        boundary[x, y] = (1 + (x + 2) * ((x + 1, y) not in points)
                          + (y + 2) * ((x, y + 1) not in points))
    return {'rows': rows, 'points': points, 'h': heights, 'b': boundary,
            'L': heights[0, 0],
            'F': sum(boundary[v] * heights[v] for v in points) - len(points)}


def corrected(plane_data, q, perpendicular):
    P = plane_data
    if perpendicular:
        missing = ((1, 0) not in P['points']) + ((0, 1) not in P['points'])
        return P['F'] - P['L'] + 2 * missing * max(q - P['L'], 0)
    return (P['F'] - sum(P['h'][a, 0] for a in range(q))
            + sum((P['b'][a, 0] - 1) * max(q - a - P['h'][a, 0], 0)
                  for a in range(q)))


def orbit_key(points):
    return min(tuple(sorted(tuple(p[i] for i in order) for p in points))
               for order in PERMUTATIONS)


def direct_capacity(points):
    """Independent full-domain recurrence also checks each assembled shape."""
    heights = {}
    capacity = 0
    for p in sorted(points, key=sum, reverse=True):
        children = [p[:i] + (p[i] + 1,) + p[i + 1:] for i in range(3)]
        heights[p] = max((heights[v] + 1 for v in children if v in points), default=0)
        capacity += sum(p[i] + 1 for i, v in enumerate(children) if v not in points) * heights[p]
    return capacity


def labels(points, m, coefficients):
    """Enumerate all distinct nonzero labels satisfying the necessary first moment.

    Solve a_2*w = target-a_0*u-a_1*v modulo m by the gcd formula, including
    nonunit labels and every solution when a_2 is not invertible modulo m.
    """
    common = gcd(coefficients[2], m)
    modulus = m // common
    inverse = pow(coefficients[2] // common, -1, modulus) if modulus > 1 else 0
    target = (m * (m - 1) // 2) % m
    ordered = sorted(points, key=lambda p: (sum(p), p))
    candidate_count = 0
    for u in range(1, m):
        for v in range(1, m):
            if u == v:
                continue
            rhs = (target - coefficients[0] * u - coefficients[1] * v) % m
            if rhs % common:
                continue
            root = (rhs // common * inverse) % modulus if modulus > 1 else 0
            for offset in range(common):
                w = root + offset * modulus
                if not w or w == u or w == v:
                    continue
                candidate_count += 1
                occupied = 0
                for x, y, z in ordered:
                    bit = 1 << ((u * x + v * y + w * z) % m)
                    if occupied & bit:
                        break
                    occupied |= bit
                else:
                    raise AssertionError(('unpaid shape with complete cyclic labels', m, u, v, w, points))
        reserve()
    return {'moment_candidates': candidate_count, 'feasible_labels': 0}


def verify_case(q, all_planes):
    degree_inc, degree_perp, max_inc, max_perp, tail, max_m = BOUNDS[q]
    incident = [(P, corrected(P, q, False)) for P in all_planes[degree_inc]
                if P['rows'][0] >= q]
    incident = [(P, g) for P, g in incident if g <= max_inc]
    perpendicular = [(P, corrected(P, q, True)) for P in all_planes[degree_perp]]
    perpendicular = [(P, g) for P, g in perpendicular if g <= max_perp]
    counts = Counter({'incident_planes': len(incident), 'perpendicular_planes': len(perpendicular),
                      'negative_plane_triples': 0, 'negative_oriented_shapes': 0,
                      'negative_orbits': 0, 'degree_paid': 0, 'weight_box_paid': 0,
                      'cyclic_label_excluded': 0, 'moment_candidates': 0})
    seen = set()
    records = []
    core_net = 2 * q * (q - 2)
    for selected in product(incident, incident, perpendicular):
        net = core_net + sum(g for _, g in selected)
        if net >= 0:
            continue
        counts['negative_plane_triples'] += 1
        mixed = set()
        pair_extent = [[0] * 3 for _ in range(3)]
        upper_degree = [{} for _ in range(3)]
        for (i, j), (P, _) in zip(PAIRS, selected):
            for x0, y0 in P['points']:
                x, y = x0 + 1, y0 + 1
                p = [0, 0, 0]
                p[i], p[j] = x, y
                mixed.add(tuple(p))
                pair_extent[i][j] = max(pair_extent[i][j], x)
                pair_extent[j][i] = max(pair_extent[j][i], y)
                for a in range(1, x + 1):
                    upper_degree[i][a] = max(upper_degree[i].get(a, 0), x + y)
                for a in range(1, y + 1):
                    upper_degree[j][a] = max(upper_degree[j].get(a, 0), x + y)
        for a in range(1, q + 1):
            upper_degree[0][a] = max(upper_degree[0].get(a, 0), q + 2)
        for i in (1, 2):
            upper_degree[i][1] = max(upper_degree[i].get(1, 0), q + 2)
        choices = []
        for i in range(3):
            minimum = max(pair_extent[i])
            local = []
            for length in range(minimum, minimum + tail + 1):
                pure = sum(((a + 1) * (a == length)
                            + sum(a > pair_extent[i][j] for j in range(3) if j != i))
                           * (max(length, upper_degree[i].get(a, 0)) - a)
                           for a in range(1, length + 1))
                if pure + net < 0:
                    local.append((length, pure))
            choices.append(local)
        for axis_choice in product(*choices):
            pure = sum(value for _, value in axis_choice)
            if pure + net >= 0:
                continue
            B = {(0, 0, 0)} | mixed | {(a, 1, 1) for a in range(1, q + 1)}
            for i, (length, _) in enumerate(axis_choice):
                for a in range(1, length + 1):
                    p = [0, 0, 0]
                    p[i] = a
                    B.add(tuple(p))
            counts['negative_oriented_shapes'] += 1
            key = orbit_key(B)
            if key in seen:
                continue
            seen.add(key)
            points = set(key)
            capacity = direct_capacity(points)
            support_bound = sum(max(sum(v > 0 for v in p) - 1, 0) for p in points)
            assert capacity - support_bound == pure + net < 0
            m = len(points)
            assert m <= max_m
            degree_bound = sum(max(sum(p) - 2, 0) for p in points)
            lengths = tuple(max(p[i] for p in points) for i in range(3))
            coefficients = tuple(sum(p[i] for p in points) for i in range(3))
            degree = max(map(sum, points))
            rec = {'id': len(records), 'm': m, 'points': key, 'axis_lengths': lengths,
                   'capacity': capacity, 'support_bound': support_bound, 'degree_bound': degree_bound,
                   'maximum_degree': degree, 'coefficients': coefficients}
            if capacity >= degree_bound:
                counts['degree_paid'] += 1
                rec['certificate'] = 'degree_budget'
            else:
                slope = 3 - Fraction(4, m) * sum((Fraction(a, n) for a, n in zip(coefficients, lengths)), Fraction())
                lower = slope * degree * (m + 1) - (m - 1)
                rec.update(weight_box_slope=str(slope), weight_box_lower_bound=str(lower))
                if slope >= 0 and lower > -1:
                    counts['weight_box_paid'] += 1
                    rec['certificate'] = 'weight_box_and_integrality'
                else:
                    check = labels(points, m, coefficients)
                    counts['cyclic_label_excluded'] += 1
                    counts['moment_candidates'] += check['moment_candidates']
                    rec.update(certificate='cyclic_label_exclusion', label_check=check)
            records.append(rec)
        reserve()
    counts['negative_orbits'] = len(seen)
    assert len(records) == len(seen) == sum(counts[k] for k in ('degree_paid', 'weight_box_paid', 'cyclic_label_excluded'))
    return {'q': q, 'counts': dict(counts), 'records': records}


def verify():
    resource.setrlimit(resource.RLIMIT_CPU, (CPU_SOFT, CPU_HARD))
    started = time.process_time()
    all_planes = {degree: [plane(rows) for rows in partitions(degree)] for degree in (6, 7, 8)}
    cases = [verify_case(q, all_planes) for q in (1, 2, 3)]
    source = Path(__file__).resolve()
    return {'schema_version': 1, 'complete': True,
            'purpose': 'complete paper-bounded q=1,2,3 shape domain; no semigroup scan',
            'source_sha256': sha256(source.read_bytes()).hexdigest(),
            'raw_plane_count': {degree: len(data) for degree, data in all_planes.items()},
            'bounds': BOUNDS, 'cases': cases,
            'cpu_soft_seconds': CPU_SOFT, 'cpu_hard_seconds': CPU_HARD,
            'cpu_seconds': time.process_time(), 'body_cpu_seconds': time.process_time() - started}


if __name__ == '__main__':
    result = verify()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: ([{'q': row['q'], 'counts': row['counts']} for row in value]
                           if key == 'cases' else value) for key, value in result.items()}, indent=2))
