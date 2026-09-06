"""Independently verify the complete short single-axis triple-support core.

The domain is generated from the paper's Ferrers and pure-axis bounds.
Plane heights are direct maxima over upper corners. Pure-axis heights are
direct maxima over mixed upper points; retained full shapes are measured
again by the defining maximum over every upper point. Coordinate orbits use
adjacent-swap closure and occupancy integers. Moment elimination solves for
the first label, including noninvertible coefficients and modulus one.
Author data is parsed only after independent enumeration is complete.
"""

import time
import resource

resource.setrlimit(resource.RLIMIT_CPU, (25, 26))
START_CPU = time.process_time()
START_WALL = time.perf_counter()

from fractions import Fraction
from hashlib import sha256
from itertools import product
import collections
import json
from math import gcd
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
EXPECTED_AUTHOR_SOURCE = "c876de57892fec32480666ccd720d52eacb497f0190fdbf07028e1fff592197e"
EXPECTED_AUTHOR_RESULT = "072b2aa161339044d6fa274f454a4ba6c5562a6943c9a6f366e99fa803cacb6a"
THEORY_READ_SHA256 = "1d7fd2fb30e2028040f0632937628cb2beda630aeba337ee2aca3ade35ffde70"
PAIRS = ((0, 1), (0, 2), (1, 2))
RADIX = 14  # Every coordinate is at most thirteen by the paper.
BOUNDS = {
    1: {"incident_degree": 7, "perpendicular_degree": 7,
        "incident_g": 9, "perpendicular_g": 9, "tail": 4, "m": 146},
    2: {"incident_degree": 8, "perpendicular_degree": 7,
        "incident_g": 8, "perpendicular_g": 9, "tail": 4, "m": 168},
    3: {"incident_degree": 8, "perpendicular_degree": 6,
        "incident_g": 3, "perpendicular_g": 5, "tail": 3, "m": 158},
}


def cpu_check():
    if time.process_time() >= 24:
        raise RuntimeError("CPU reserve reached; no complete certificate emitted")


def ferrers_in_triangle(prefix=(), previous=9, row=0):
    """Generate every ideal in Delta_8, including the empty ideal."""
    yield prefix
    if row < 9:
        for width in range(min(previous, 9 - row), 0, -1):
            yield from ferrers_in_triangle(prefix + (width,), width, row + 1)


def plane_measure(rows):
    points = frozenset((x, y) for y, width in enumerate(rows) for x in range(width))
    corners = [(width - 1, y) for y, width in enumerate(rows)
               if y + 1 == len(rows) or rows[y + 1] < width]
    heights = {
        (x, y): max(u + v - x - y for u, v in corners if u >= x and v >= y)
        for x, y in points
    }
    weights = {
        (x, y): 1 + (x + 2) * ((x + 1, y) not in points)
        + (y + 2) * ((x, y + 1) not in points)
        for x, y in points
    }
    return {
        "rows": rows, "points": points, "heights": heights, "weights": weights,
        "degree": max(map(sum, points)),
        "F": sum(weights[p] * heights[p] for p in points) - len(points),
    }


def incident_g(plane, q):
    result = plane["F"]
    for a in range(q):
        height = plane["heights"][a, 0]
        result -= height
        result += (plane["weights"][a, 0] - 1) * max(q - a - height, 0)
    return result


def perpendicular_g(plane, q):
    degree = plane["degree"]
    missing = ((1, 0) not in plane["points"]) + ((0, 1) not in plane["points"])
    return plane["F"] - degree + 2 * missing * max(q - degree, 0)


def plane_domains(all_planes, q):
    bound = BOUNDS[q]
    incident = []
    perpendicular = []
    for plane in all_planes:
        if plane["degree"] <= bound["incident_degree"] and plane["rows"][0] >= q:
            value = incident_g(plane, q)
            if value <= bound["incident_g"]:
                incident.append((value, plane))
        if plane["degree"] <= bound["perpendicular_degree"]:
            value = perpendicular_g(plane, q)
            if value <= bound["perpendicular_g"]:
                perpendicular.append((value, plane))
    incident.sort(key=lambda entry: (entry[0], entry[1]["rows"]))
    perpendicular.sort(key=lambda entry: (entry[0], entry[1]["rows"]))
    return incident, perpendicular


def occupancy(points):
    code = 0
    for x, y, z in points:
        assert 0 <= x < RADIX and 0 <= y < RADIX and 0 <= z < RADIX
        code |= 1 << (x + RADIX * y + RADIX * RADIX * z)
    return code


def global_orbit(points):
    points = frozenset(points)
    initial = occupancy(points)
    orbit = {initial: points}
    pending = [points]
    while pending:
        current = pending.pop()
        for swapped in (frozenset((y, x, z) for x, y, z in current),
                        frozenset((x, z, y) for x, y, z in current)):
            code = occupancy(swapped)
            if code not in orbit:
                orbit[code] = swapped
                pending.append(swapped)
    return orbit


def mixed_points_and_axis_costs(planes, q):
    mixed = {(a, 1, 1) for a in range(1, q + 1)}
    direction_maximum = [[0] * 3 for _ in range(3)]
    for pair, plane in zip(PAIRS, planes):
        i, j = pair
        for x, y in plane["points"]:
            point = [0, 0, 0]
            point[i], point[j] = x + 1, y + 1
            mixed.add(tuple(point))
            direction_maximum[i][j] = max(direction_maximum[i][j], x + 1)
            direction_maximum[j][i] = max(direction_maximum[j][i], y + 1)
    axis_costs = []
    for axis in range(3):
        incident = max(point[axis] for point in mixed)
        # The defining maximum is taken directly, not propagated along an axis.
        upper_degrees = {
            a: max(sum(point) for point in mixed if point[axis] >= a)
            for a in range(1, incident + 1)
        }
        options = []
        for length in range(incident, incident + BOUNDS[q]["tail"] + 1):
            capacity = 0
            for a in range(1, length + 1):
                height = max(length - a, upper_degrees.get(a, a) - a)
                boundary = (a + 1) * (a == length)
                boundary += sum(a > direction_maximum[axis][other]
                                for other in range(3) if other != axis)
                capacity += boundary * height
            options.append((capacity, length))
        # Capacity need not be monotone in length. Sort the actual pairs.
        axis_costs.append(sorted(options))
    return mixed, axis_costs


def complete_points(mixed, lengths):
    points = set(mixed)
    points.add((0, 0, 0))
    for axis, length in enumerate(lengths):
        for a in range(1, length + 1):
            point = [0, 0, 0]
            point[axis] = a
            points.add(tuple(point))
    return frozenset(points)


def measure_full(points):
    data = tuple(points)
    degrees = {point: sum(point) for point in data}
    capacity = 0
    for point in data:
        height = max(degrees[upper] - degrees[point] for upper in data
                     if upper[0] >= point[0] and upper[1] >= point[1] and upper[2] >= point[2])
        boundary = 0
        for axis in range(3):
            if point[axis]:
                predecessor = list(point)
                predecessor[axis] -= 1
                assert tuple(predecessor) in points
            child = list(point)
            child[axis] += 1
            if tuple(child) not in points:
                boundary += point[axis] + 1
        capacity += boundary * height
    assert (0, 0, 0) in points
    assert all(tuple(int(i == j) for i in range(3)) in points for j in range(3))
    return {
        "m": len(points), "capacity": capacity,
        "support_bound": sum(max(sum(value > 0 for value in p) - 1, 0) for p in points),
        "degree_bound": sum(max(degrees[p] - 2, 0) for p in points),
        "maximum_degree": max(degrees.values()),
        "axis_lengths": tuple(max(p[i] for p in points if sum(p) == p[i]) for i in range(3)),
        "coefficients": tuple(sum(p[i] for p in points) for i in range(3)),
    }


def first_label_moment_check(points, information):
    """Solve the complete first moment for u0; never normalize a label."""
    m = information["m"]
    a0, a1, a2 = information["coefficients"]
    target = (m * (m - 1) // 2) % m
    divisor = gcd(a0, m)
    reduced_modulus = m // divisor
    inverse = pow(a0 // divisor, -1, reduced_modulus) if reduced_modulus > 1 else 0
    nontrivial_points = sorted((p for p in points if sum(p) >= 2), key=lambda p: (sum(p), p))
    candidates = 0
    nonunit_candidates = 0
    collisions = 0
    feasible = []
    for u1 in range(1, m):
        for u2 in range(1, m):
            if u1 == u2:
                continue
            right = (target - a1 * u1 - a2 * u2) % m
            if right % divisor:
                continue
            base = ((right // divisor) * inverse) % reduced_modulus if reduced_modulus > 1 else 0
            for k in range(divisor):
                u0 = base + k * reduced_modulus
                if not u0 or u0 == u1 or u0 == u2:
                    continue
                candidates += 1
                nonunit_candidates += gcd(u0, m) != 1 or gcd(u1, m) != 1 or gcd(u2, m) != 1
                used = {0, u0, u1, u2}
                for x, y, z in nontrivial_points:
                    residue = (x * u0 + y * u1 + z * u2) % m
                    if residue in used:
                        collisions += 1
                        break
                    used.add(residue)
                else:
                    assert len(used) == m
                    feasible.append((u0, u1, u2))
        cpu_check()
    assert candidates == collisions + len(feasible)
    return {
        "eliminated_coordinate": 0, "coefficient_gcd": divisor,
        "reduced_modulus": reduced_modulus,
        "all_ordered_distinct_nonzero_triples": (m - 1) * (m - 2) * (m - 3),
        "moment_candidates": candidates,
        "moment_candidates_with_nonunit_label": nonunit_candidates,
        "candidates_rejected_at_first_collision": collisions,
        "feasible_labels": feasible,
    }


def independent_case(all_planes, q):
    incident, perpendicular = plane_domains(all_planes, q)
    counts = {"incident_planes": len(incident), "perpendicular_planes": len(perpendicular),
              "negative_plane_triples": 0, "negative_oriented_shapes": 0,
              "negative_orbits": 0, "degree_paid": 0, "weight_box_paid": 0,
              "cyclic_label_excluded": 0, "moment_candidates": 0}
    raw_negative = set()
    visited_domain = set()
    records = {}
    stabilizer_orbit_sizes = collections.Counter()
    triple_core = frozenset((a, 1, 1) for a in range(1, q + 1))
    for (g0, p0), (g1, p1) in product(incident, repeat=2):
        initial_budget = g0 + g1 + 2 * q * (q - 2)
        for g2, p2 in perpendicular:
            plane_budget = initial_budget + g2
            if plane_budget >= 0:
                break
            counts["negative_plane_triples"] += 1
            mixed, options = mixed_points_and_axis_costs((p0, p1, p2), q)
            for (c0, n0), (c1, n1) in product(options[0], options[1]):
                for c2, n2 in options[2]:
                    net = plane_budget + c0 + c1 + c2
                    if net >= 0:
                        break
                    counts["negative_oriented_shapes"] += 1
                    original = complete_points(mixed, (n0, n1, n2))
                    original_code = occupancy(original)
                    assert original_code not in raw_negative
                    raw_negative.add(original_code)
                    if original_code in visited_domain:
                        continue
                    orbit = global_orbit(original)
                    domain_orbit = {
                        code for code, points in orbit.items()
                        if frozenset(p for p in points if all(p)) == triple_core
                    }
                    assert len(domain_orbit) in ((1, 2, 3, 6) if q == 1 else (1, 2))
                    visited_domain.update(domain_orbit)
                    stabilizer_orbit_sizes[len(domain_orbit)] += 1
                    key = min(orbit)
                    assert key not in records
                    points = orbit[key]
                    info = measure_full(points)
                    assert info["capacity"] - info["support_bound"] == net
                    assert info["m"] <= BOUNDS[q]["m"]
                    counts["negative_orbits"] += 1
                    record = dict(info)
                    record.update({"orbit_occupancy_hex": hex(key), "points": sorted(points)})
                    if info["capacity"] >= info["degree_bound"]:
                        counts["degree_paid"] += 1
                        record["certificate"] = "degree_budget"
                    else:
                        ratio = sum((Fraction(a, n) for a, n in zip(info["coefficients"], info["axis_lengths"])), Fraction(0))
                        slope = Fraction(3) - Fraction(4, info["m"]) * ratio
                        lower = slope * info["maximum_degree"] * (info["m"] + 1) - (info["m"] - 1)
                        record.update({"weight_box_slope": str(slope), "weight_box_lower_bound": str(lower)})
                        if slope >= 0 and lower > -1:
                            counts["weight_box_paid"] += 1
                            record["certificate"] = "weight_box_and_integrality"
                        else:
                            label_check = first_label_moment_check(points, info)
                            counts["moment_candidates"] += label_check["moment_candidates"]
                            record["label_check"] = label_check
                            record["certificate"] = "cyclic_label_exclusion" if not label_check["feasible_labels"] else "unresolved_labels"
                            if not label_check["feasible_labels"]:
                                counts["cyclic_label_excluded"] += 1
                    records[key] = record
            cpu_check()
    assert raw_negative == visited_domain
    assert len(raw_negative) == counts["negative_oriented_shapes"]
    assert sum(stabilizer_orbit_sizes.values()) == len(records)
    assert sum(size * number for size, number in stabilizer_orbit_sizes.items()) == len(raw_negative)
    plane_summary = lambda entries: [
        {"rows": plane["rows"], "g": value, "F": plane["F"], "degree": plane["degree"]}
        for value, plane in entries
    ]
    return {
        "q": q, "bounds": BOUNDS[q], "counts": counts,
        "q1_pure_high_tail_filter_applied": False,
        "incident_planes": plane_summary(incident),
        "perpendicular_planes": plane_summary(perpendicular),
        "domain_orbit_size_histogram": dict(sorted(stabilizer_orbit_sizes.items())),
        "negative_domain_sha256": sha256("\n".join(hex(key) for key in sorted(records)).encode()).hexdigest(),
        "records": [records[key] for key in sorted(records)],
    }, records


def compare_author(cases, record_maps, author):
    errors = []
    author_cases = {case["q"]: case for case in author["cases"]}
    if set(author_cases) != {1, 2, 3} or len(author["cases"]) != 3:
        errors.append("Author case domain differs from q=1,2,3")
    for case in cases:
        q = case["q"]
        authored = author_cases[q]
        for name, value in case["counts"].items():
            if authored["counts"].get(name) != value:
                errors.append({"q": q, "count": name, "independent": value, "author": authored["counts"].get(name)})
        authored_keys = set()
        for record in authored["records"]:
            points = frozenset(tuple(p) for p in record["points"])
            assert len(points) == len(record["points"])
            key = min(global_orbit(points))
            if key in authored_keys:
                errors.append({"q": q, "duplicate_author_orbit": hex(key)})
            authored_keys.add(key)
            if key not in record_maps[q]:
                errors.append({"q": q, "unexpected_author_orbit": hex(key)})
                continue
            own = record_maps[q][key]
            for name in ("m", "capacity", "support_bound", "degree_bound", "maximum_degree", "certificate"):
                if record[name] != own[name]:
                    errors.append({"q": q, "orbit": hex(key), "field": name})
            oriented_lengths = tuple(max(p[i] for p in points if sum(p) == p[i]) for i in range(3))
            oriented_coefficients = tuple(sum(p[i] for p in points) for i in range(3))
            if tuple(record["axis_lengths"]) != oriented_lengths:
                errors.append({"q": q, "orbit": hex(key), "field": "axis_lengths"})
            if tuple(record["coefficients"]) != oriented_coefficients:
                errors.append({"q": q, "orbit": hex(key), "field": "coefficients"})
            for name in ("weight_box_slope", "weight_box_lower_bound"):
                if name in own and Fraction(record[name]) != Fraction(own[name]):
                    errors.append({"q": q, "orbit": hex(key), "field": name})
            if "label_check" in own:
                if record["label_check"]["moment_candidates"] != own["label_check"]["moment_candidates"]:
                    errors.append({"q": q, "orbit": hex(key), "field": "moment_candidates"})
                if record["label_check"]["feasible_labels"] or own["label_check"]["feasible_labels"]:
                    errors.append({"q": q, "orbit": hex(key), "unresolved_labels": True})
        if authored_keys != set(record_maps[q]):
            errors.append({"q": q, "negative_orbit_sets_differ": True})
    return errors


def main():
    source_bytes = (HERE / "single-axis-core.py").read_bytes()
    result_bytes = (HERE / "single-axis-core.json").read_bytes()
    assert sha256(source_bytes).hexdigest() == EXPECTED_AUTHOR_SOURCE
    assert sha256(result_bytes).hexdigest() == EXPECTED_AUTHOR_RESULT
    theory_at_start = sha256((HERE / "single-axis-core.md").read_bytes()).hexdigest()
    rows_seen = set()
    all_planes = []
    for rows in ferrers_in_triangle():
        assert rows not in rows_seen
        rows_seen.add(rows)
        if rows:
            all_planes.append(plane_measure(rows))
        if len(rows_seen) % 128 == 0:
            cpu_check()
    cases = []
    record_maps = {}
    for q in (1, 2, 3):
        case, records = independent_case(all_planes, q)
        cases.append(case)
        record_maps[q] = records
        print(json.dumps({"independent_q_complete": q, "counts": case["counts"],
                          "cpu_seconds_so_far": time.process_time()}), flush=True)
    # The author's JSON is first parsed here, after the independent work above.
    author = json.loads(result_bytes)
    errors = compare_author(cases, record_maps, author)
    cpu_check()
    assert sha256((HERE / "single-axis-core.py").read_bytes()).hexdigest() == EXPECTED_AUTHOR_SOURCE
    assert sha256((HERE / "single-axis-core.json").read_bytes()).hexdigest() == EXPECTED_AUTHOR_RESULT
    result = {
        "schema_version": 1, "complete": True, "verified": not errors,
        "purpose": "Independent full finite-domain certificate following a paper reduction; not a genus scan",
        "audit_execution_index": 1, "author_source_sha256": EXPECTED_AUTHOR_SOURCE,
        "author_result_sha256": EXPECTED_AUTHOR_RESULT,
        "theory_read_sha256": THEORY_READ_SHA256, "theory_at_execution_sha256": theory_at_start,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "all_ferrers_in_delta8_including_empty": len(rows_seen),
        "cpu_soft_limit_seconds": 25, "cpu_hard_limit_seconds": 26,
        "cpu_active_abort_seconds": 24, "cpu_seconds": time.process_time(),
        "audit_body_cpu_seconds": time.process_time() - START_CPU,
        "wall_seconds": time.perf_counter() - START_WALL,
        "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if sys.platform == "darwin" else 1024),
        "cases": cases, "errors": errors,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "cases"}, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
