"""Bounded exact search for C < 2 * cubic_count on cyclic cubic transversals."""

from __future__ import annotations

import argparse
from hashlib import sha256
from heapq import heappop, heappush
from itertools import permutations, product
import json
from pathlib import Path
from time import monotonic


def layer(dimension, degree):
    return tuple(point for point in product(range(degree + 1), repeat=dimension) if sum(point) == degree)


def canonical(points, dimension):
    return min(tuple(sorted(tuple(point[i] for i in order) for point in points)) for order in permutations(range(dimension)))


def statistics(points, dimension):
    B = set(points)
    E = [point for point in points if sum(point) == 2]
    F = [point for point in points if sum(point) == 3]
    degree = [sum(point[i] for point in E) for i in range(dimension)]
    cubic_vertex = [any(point[i] for point in F) for i in range(dimension)]
    shadow_mass = {}
    for point in F:
        for i, value in enumerate(point):
            if value:
                predecessor = tuple(entry - int(j == i) for j, entry in enumerate(point))
                shadow_mass[predecessor] = shadow_mass.get(predecessor, 0) + value
    unit_C = sum((dimension + 1 - degree[i]) * (2 if cubic_vertex[i] else 1 if degree[i] else 0) for i in range(dimension))
    quadratic_C = sum(dimension + 2 - value for value in shadow_mass.values())
    C = unit_C + quadratic_C
    # Independent direct boundary/chain computation.
    direct = 0
    for point in points:
        mass = sum(point[i] + 1 for i in range(dimension) if tuple(value + int(j == i) for j, value in enumerate(point)) not in B)
        height = max(sum(other) - sum(point) for other in points if all(other[i] >= point[i] for i in range(dimension)))
        direct += mass * height
    if C != direct:
        raise ArithmeticError('The cubic shadow formula disagrees with direct C.')
    return {'quadratic_count': len(E), 'cubic_count': len(F), 'quadratic_shadow_count': len(shadow_mass), 'quadratic_degree': degree, 'unit_C': unit_C, 'quadratic_C': quadratic_C, 'C': C}


def known_complete_core(points, dimension):
    E = {point for point in points if sum(point) == 2}
    F = {point for point in points if sum(point) == 3}
    if E != set(layer(dimension, 2)):
        return False
    active = {i for point in F for i, value in enumerate(point) if value}
    return F == {point for point in layer(dimension, 3) if all(point[i] == 0 for i in range(dimension) if i not in active)}


def shapes(dimension):
    zero = (0,) * dimension
    units = tuple(tuple(int(i == j) for i in range(dimension)) for j in range(dimension))
    quadratics = layer(dimension, 2)
    cubics = layer(dimension, 3)
    seen = set()
    for edge_mask in range(1 << len(quadratics)):
        E = {point for index, point in enumerate(quadratics) if edge_mask >> index & 1}
        allowed = tuple(point for point in cubics if all(tuple(value - int(j == i) for j, value in enumerate(point)) in E for i, value in enumerate(point) if value))
        for cube_mask in range(1, 1 << len(allowed)):
            F = tuple(point for index, point in enumerate(allowed) if cube_mask >> index & 1)
            points = (zero,) + units + tuple(E) + F
            stats = statistics(points, dimension)
            if stats['C'] >= 2 * len(F):
                continue
            representative = canonical(points, dimension)
            if representative in seen:
                continue
            seen.add(representative)
            yield representative, statistics(representative, dimension)


def verify_realizer(points, weights):
    m, dimension = len(points), len(weights)
    zero = (0,) * dimension
    distance = [None] * m
    distance[0] = (0, zero)
    heap = [(0, zero, 0)]
    while heap:
        value, point, residue = heappop(heap)
        if distance[residue] != (value, point):
            continue
        for i, weight in enumerate(weights):
            new_point = tuple(entry + int(j == i) for j, entry in enumerate(point))
            new_residue = (residue + weight) % m
            candidate = (value + weight, new_point)
            if distance[new_residue] is None or candidate < distance[new_residue]:
                distance[new_residue] = candidate
                heappush(heap, (*candidate, new_residue))
    if {point for _, point in distance} != set(points):
        raise ArithmeticError('The independent canonical Dijkstra shape differs.')
    primitive = []
    generators = (m,) + tuple(weights)
    for generator in generators:
        reachable = [False] * (generator + 1)
        reachable[0] = True
        for value in range(1, generator + 1):
            reachable[value] = any(value >= other and reachable[value - other] for other in generators if other != generator)
        primitive.append(not reachable[generator])
    if not all(primitive):
        raise ArithmeticError('A proposed generator is redundant.')
    B = set(points)
    values = {point: sum(a * b for a, b in zip(point, weights)) for point in points}
    maximum = max(values.values())
    conductor = maximum - m + 1
    gaps = [value for value in range(conductor) if value < distance[value % m][0]]
    genus = len(gaps)
    if sum(value for value, _ in distance) != m * genus + m * (m - 1) // 2:
        raise ArithmeticError('Genus count disagrees with the Apery sum.')
    masses = {}
    border_gaps = []
    for point in points:
        masses[point] = 0
        for i, weight in enumerate(weights):
            successor = tuple(entry + int(j == i) for j, entry in enumerate(point))
            gap = values[point] + weight - distance[(values[point] + weight) % m][0]
            if gap < 0:
                raise ArithmeticError('A shortest-path edge inequality failed.')
            if successor not in B:
                masses[point] += point[i] + 1
                border_gaps.append(gap)
    Q = (dimension - 1) * m * (m - 1) // 2
    D = sum(masses[point] * (maximum - value) for point, value in values.items())
    R_values = [sum(masses[point] * ((target - value) % m) for point, value in values.items()) for target in range(m)]
    H_values = [(Q - value) // m for value in R_values]
    if any((Q - value) % m for value in R_values):
        raise ArithmeticError('Nonintegral residue deficit.')
    actual_R = R_values[maximum % m]
    K = sum(masses[point] * ((maximum - value) // m) for point, value in values.items())
    ell = {}
    for point in sorted(points, key=sum, reverse=True):
        options = []
        remainder = (maximum - values[point]) % m
        for i, weight in enumerate(weights):
            successor = tuple(entry + int(j == i) for j, entry in enumerate(point))
            if successor in B:
                options.append(ell[successor] + 1 + int(remainder < weight % m))
        ell[point] = max(options, default=0)
    L_B = sum(masses[point] * ell[point] for point in points)
    W = len(generators) * (conductor - genus) - conductor
    if D != actual_R + m * K or W != K - H_values[maximum % m]:
        raise ArithmeticError('The exact Wilf decomposition failed.')
    stats = statistics(points, dimension)
    J = 2 * stats['cubic_count']
    return {
        'weights_in_coordinate_order': weights, 'generators': sorted(generators),
        'apery_by_residue': [value for value, _ in distance],
        'M': maximum, 'c': conductor, 'g': genus, 'left_count': conductor - genus,
        'e': len(generators), 'W': W, 'Q': Q, 'D': D,
        'actual_R': actual_R, 'actual_H': H_values[maximum % m],
        'H_values': H_values, 'H_max': max(H_values), 'K': K,
        'C': stats['C'], 'L_B': L_B, 'J': J,
        'minimum_border_gap': min(border_gaps),
        'strict_border': min(border_gaps) > 0,
        'primitive_generators': primitive,
        'point_data': [{'point': point, 'value': values[point], 'mass': masses[point], 'ell': ell[point]} for point in sorted(points)],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seconds', type=float, default=30)
    parser.add_argument('--verify-certificate-only', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.verify_certificate_only:
        result = json.loads(args.output.read_text())
        points = tuple(tuple(point) for point in result['counterexample']['B'])
        result['search_source_sha256'] = result['source_sha256']
        result['source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
        result['realizer'] = [verify_realizer(points, weights) for weights in ((14, 16, 17), (27, 16, 17))]
        args.output.write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps([{key: realizer[key] for key in ('weights_in_coordinate_order', 'M', 'W', 'C', 'L_B', 'K', 'J', 'strict_border')} for realizer in result['realizer']]))
        return
    started = monotonic()
    counters = {'bad_shapes': 0, 'excluded_complete_core': 0, 'tested_coefficient_tuples': 0}
    levels = []
    counterexample = None
    stopped = False
    stop_reason = 'completed_requested_range'
    for dimension in (2, 3):
        record = {'dimension': dimension, 'bad_shapes': 0, 'excluded_complete_core': 0, 'tested_coefficient_tuples': 0, 'complete': True}
        for points, stats in shapes(dimension):
            counters['bad_shapes'] += 1
            record['bad_shapes'] += 1
            if known_complete_core(points, dimension):
                counters['excluded_complete_core'] += 1
                record['excluded_complete_core'] += 1
                continue
            m = len(points)
            totals = tuple(sum(point[i] for point in points) for i in range(dimension))
            expected = (m * (m - 1) // 2) % m
            possible_last = {}
            for value in range(1, m):
                possible_last.setdefault(totals[-1] * value % m, []).append(value)
            for prefix in permutations(range(1, m), dimension - 1):
                target = (expected - sum(a * b for a, b in zip(prefix, totals))) % m
                for last in possible_last.get(target, ()):
                    if last in prefix:
                        continue
                    residues = prefix + (last,)
                    counters['tested_coefficient_tuples'] += 1
                    record['tested_coefficient_tuples'] += 1
                    labels = set()
                    for point in points:
                        value = sum(a * b for a, b in zip(point, residues)) % m
                        if value in labels:
                            break
                        labels.add(value)
                    if len(labels) == m:
                        counterexample = {'dimension': dimension, 'm': m, 'residues': residues, 'B': points, **stats}
                        stopped = True
                        stop_reason = 'counterexample'
                        record['complete'] = False
                        break
                if stopped:
                    break
                if monotonic() - started > args.seconds:
                    stopped = True
                    stop_reason = 'time_limit'
                    record['complete'] = False
                    break
            if stopped:
                break
        levels.append(record)
        if stopped:
            break
    result = {
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'requested_scope': 'All full-axis lower sets in dimensions 2 and 3 with maximum degree 3 and C<2*cubic_count, up to coordinate permutations; all cyclic coefficients after a necessary label-sum congruence filter.',
        'actual_scope': 'Only levels marked complete are exhausted; search stops immediately on the first counterexample or the time limit.',
        'known_core_exclusion': 'Complete quadratic layer plus complete cubic coordinate core is skipped using the already proved exclusion in sorting-geometry.md; full cubic simplex is also excluded by the simplex difference injection.',
        'limitation': 'Finite dimension range; no general cubic theorem is asserted by this search.',
        **counters, 'levels': levels, 'counterexample': counterexample,
        'stopped': stopped, 'stop_reason': stop_reason, 'elapsed_seconds': monotonic() - started,
    }
    if counterexample:
        points = tuple(tuple(point) for point in counterexample['B'])
        result['realizer'] = [verify_realizer(points, weights) for weights in ((14, 16, 17), (27, 16, 17))]
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('bad_shapes', 'tested_coefficient_tuples', 'counterexample', 'stopped', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
