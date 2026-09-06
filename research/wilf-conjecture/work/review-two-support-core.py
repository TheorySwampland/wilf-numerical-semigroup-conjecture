"""Independently audit the finite core of the two-support argument.

Generate all partitions inside the degree-three triangle, not an author's
representative list. Heights use their defining maximum over upper points.
Coordinate orbits use adjacent-swap closure and exact occupancy integers.
Cyclic labels use integer bitsets and stop each triple at its first collision.
The author's JSON is loaded only after independent enumeration is complete.
"""

import time

PROCESS_STARTED = time.process_time()
WALL_STARTED = time.perf_counter()

import collections
from fractions import Fraction
from hashlib import sha256
import itertools
import json
from pathlib import Path
import resource
import sys


CPU_HARD_LIMIT = 15
AUDIT_EXECUTION_INDEX = 1
EXPECTED_AUTHOR_SOURCE = "82b4bb349479bcabf7a5ba05d207d00aceb2a5238ac0ef5a05fc20b7ae66c871"
EXPECTED_AUTHOR_JSON = "c505625fa3dc806b6d27e7ff97a180af72754b3edcd91cc03cda61e6d950a831"
HERE = Path(__file__).resolve().parent
PAIRS = ((0, 1), (0, 2), (1, 2))
RADIX = 7  # The paper bounds every retained coordinate by six.


def check_cpu():
    if time.process_time() > CPU_HARD_LIMIT - 1:
        raise RuntimeError("CPU reserve reached before completion; no PASS emitted")


def partitions_in_triangle(prefix=(), previous=4, row=0):
    """Every finite nonincreasing positive row sequence, including empty."""
    yield prefix
    if row < 4:
        for width in range(1, min(previous, 4 - row) + 1):
            yield from partitions_in_triangle(prefix + (width,), width, row + 1)


def downward(points):
    for point in points:
        for axis, value in enumerate(point):
            if value:
                predecessor = list(point)
                predecessor[axis] -= 1
                if tuple(predecessor) not in points:
                    return False
    return True


def upper_maximum_heights(points):
    """Use max_{upper >= point} (|upper|-|point|), without a path recurrence."""
    data = tuple(points)
    degrees = {point: sum(point) for point in data}
    result = {}
    for point in data:
        result[point] = max(
            degrees[upper] - degrees[point]
            for upper in data
            if all(a >= b for a, b in zip(upper, point))
        )
    return result


def plane_information(rows):
    points = frozenset((x, y) for y, width in enumerate(rows) for x in range(width))
    assert downward(points)
    heights = upper_maximum_heights(points)
    boundary_weighted_height = 0
    for (x, y), height in heights.items():
        weight = 1
        if (x + 1, y) not in points:
            weight += x + 2
        if (x, y + 1) not in points:
            weight += y + 2
        boundary_weighted_height += weight * height
    return {
        "rows": rows,
        "points": points,
        "size": len(points),
        "maximum_degree": max(map(sum, points), default=-1),
        "height_sum": sum(heights.values()),
        "F3": boundary_weighted_height - len(points),
    }


def occupancy(points):
    value = 0
    for x, y, z in points:
        assert 0 <= x < RADIX and 0 <= y < RADIX and 0 <= z < RADIX
        value |= 1 << (x + RADIX * y + RADIX * RADIX * z)
    return value


def swap_closure(points):
    """Generate S3 from its two adjacent swaps; do not use a sorted-point key."""
    points = frozenset(points)
    pending = [points]
    orbit = {occupancy(points): points}
    while pending:
        current = pending.pop()
        for transformed in (
            frozenset((y, x, z) for x, y, z in current),
            frozenset((x, z, y) for x, y, z in current),
        ):
            code = occupancy(transformed)
            if code not in orbit:
                orbit[code] = transformed
                pending.append(transformed)
    assert len(orbit) in (1, 2, 3, 6)
    return orbit


def measure(points):
    points = frozenset(points)
    assert downward(points)
    assert all(tuple(int(j == i) for j in range(3)) in points for i in range(3))
    assert all(sum(value > 0 for value in point) <= 2 for point in points)
    heights = upper_maximum_heights(points)
    capacity = 0
    for point in points:
        boundary = 0
        for axis in range(3):
            child = list(point)
            child[axis] += 1
            if tuple(child) not in points:
                boundary += point[axis] + 1
        capacity += boundary * heights[point]
    return {
        "m": len(points),
        "capacity": capacity,
        "support_bound": sum(sum(v > 0 for v in point) == 2 for point in points),
        "degree_bound": sum(max(sum(point) - 2, 0) for point in points),
        "maximum_degree": max(map(sum, points)),
        "axis_length": tuple(
            max(point[i] for point in points if sum(point) == point[i])
            for i in range(3)
        ),
        "weight_coefficient": tuple(sum(point[i] for point in points) for i in range(3)),
    }


def weight_box(information):
    m = information["m"]
    ratio = sum(
        (Fraction(s, n) for s, n in zip(
            information["weight_coefficient"], information["axis_length"]
        )),
        Fraction(0),
    )
    slope = Fraction(3) - Fraction(4, m) * ratio
    lower = slope * information["maximum_degree"] * (m + 1) - (m - 1)
    return slope, lower


def integer_gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def exhaustive_labels(points, m):
    """No unit normalization: every distinct nonzero ordered triple is tested."""
    ordered_points = sorted(points, key=lambda point: (sum(point), point))
    nonunit = {u: integer_gcd(u, m) != 1 for u in range(1, m)}
    tested = 0
    with_nonunit = 0
    collisions = 0
    feasible = []
    for u0 in range(1, m):
        for u1 in range(1, m):
            if u1 == u0:
                continue
            for u2 in range(1, m):
                if u2 == u0 or u2 == u1:
                    continue
                tested += 1
                with_nonunit += nonunit[u0] or nonunit[u1] or nonunit[u2]
                used = 0
                for x, y, z in ordered_points:
                    residue_bit = 1 << ((x * u0 + y * u1 + z * u2) % m)
                    if used & residue_bit:
                        collisions += 1
                        break
                    used |= residue_bit
                else:
                    assert used == (1 << m) - 1
                    feasible.append((u0, u1, u2))
        check_cpu()
    assert tested == (m - 1) * (m - 2) * (m - 3)
    assert collisions + len(feasible) == tested
    return {
        "ordered_triples_checked": tested,
        "triples_with_at_least_one_nonunit": with_nonunit,
        "triples_rejected_at_first_collision": collisions,
        "feasible_count": len(feasible),
        "feasible": feasible,
    }


def rows_of_points(points):
    rows = []
    for i, j in PAIRS:
        mixed = [point for point in points if point[i] > 0 and point[j] > 0]
        last_row = max((point[j] for point in mixed), default=0)
        rows.append(tuple(sum(point[j] == row for point in mixed)
                          for row in range(1, last_row + 1)))
    return tuple(rows)


def independent_enumeration():
    all_planes = [plane_information(rows) for rows in partitions_in_triangle()]
    assert len({entry["rows"] for entry in all_planes}) == len(all_planes)
    assert all(entry["maximum_degree"] <= 3 for entry in all_planes)
    retained = [entry for entry in all_planes if entry["F3"] <= 3]
    counts = {
        "plane_shapes_including_empty": len(retained),
        "plane_triples": 0,
        "axis_length_choices": 0,
        "shapes_modulo_coordinate_permutation": 0,
        "support_budget_paid": 0,
        "degree_budget_paid": 0,
        "weight_box_paid": 0,
        "cyclic_label_excluded": 0,
        "ordered_label_triples_checked": 0,
    }
    raw_shapes = set()
    visited_orientations = set()
    representatives = []
    orbit_sizes = collections.Counter()
    residual = {}
    all_triples_visited = 0
    for planes in itertools.product(retained, repeat=3):
        all_triples_visited += 1
        if sum(plane["F3"] for plane in planes) >= 0:
            continue
        if not any(plane["maximum_degree"] >= 2 for plane in planes):
            continue
        counts["plane_triples"] += 1
        mixed = set()
        for pair, plane in zip(PAIRS, planes):
            i, j = pair
            for x, y in plane["points"]:
                point = [0, 0, 0]
                point[i] = x + 1
                point[j] = y + 1
                mixed.add(tuple(point))
        incident = tuple(max((point[i] for point in mixed), default=0) for i in range(3))
        assert max(incident) <= 4
        ranges = [range(max(1, p), p + 3) for p in incident]
        for lengths in itertools.product(*ranges):
            counts["axis_length_choices"] += 1
            points = set(mixed)
            points.add((0, 0, 0))
            for i, length in enumerate(lengths):
                for value in range(1, length + 1):
                    point = [0, 0, 0]
                    point[i] = value
                    points.add(tuple(point))
            code = occupancy(points)
            assert code not in raw_shapes
            raw_shapes.add(code)
            if code in visited_orientations:
                continue
            orbit = swap_closure(points)
            visited_orientations.update(orbit)
            canonical = min(orbit)
            points = orbit[canonical]
            representatives.append(canonical)
            orbit_sizes[len(orbit)] += 1
            counts["shapes_modulo_coordinate_permutation"] += 1
            info = measure(points)
            if info["capacity"] >= info["support_bound"]:
                counts["support_budget_paid"] += 1
                continue
            if info["capacity"] >= info["degree_bound"]:
                counts["degree_budget_paid"] += 1
                continue
            slope, lower = weight_box(info)
            record = dict(info)
            record.update({
                "orbit_occupancy_hex": hex(canonical),
                "plane_rows": rows_of_points(points),
                "weight_box_slope": str(slope),
                "weight_box_lower_bound": str(lower),
                "independent_representative_points": sorted(points),
            })
            if slope >= 0 and lower > -1:
                counts["weight_box_paid"] += 1
                record["certificate"] = "weight_box_and_integrality"
            else:
                label_result = exhaustive_labels(points, info["m"])
                record["label_check"] = label_result
                record["certificate"] = (
                    "cyclic_label_exclusion" if not label_result["feasible"]
                    else "unresolved_cyclic_labels"
                )
                counts["ordered_label_triples_checked"] += label_result["ordered_triples_checked"]
                if not label_result["feasible"]:
                    counts["cyclic_label_excluded"] += 1
            residual[canonical] = record
            check_cpu()
        check_cpu()
    assert all_triples_visited == len(retained) ** 3
    assert raw_shapes == visited_orientations
    assert len(raw_shapes) == counts["axis_length_choices"]
    assert sum(orbit_sizes.values()) == len(representatives)
    assert sum(size * number for size, number in orbit_sizes.items()) == len(raw_shapes)
    assert len(residual) + counts["support_budget_paid"] + counts["degree_budget_paid"] == len(representatives)
    plane_records = [
        {key: value for key, value in entry.items() if key != "points"}
        | {"retained": entry["F3"] <= 3}
        for entry in all_planes
    ]
    return {
        "counts": counts,
        "all_plane_partitions_visited": len(all_planes),
        "all_ordered_plane_triples_visited": all_triples_visited,
        "all_plane_partitions": plane_records,
        "orbit_size_histogram": dict(sorted(orbit_sizes.items())),
        "independent_domain_sha256": sha256(
            "\n".join(hex(code) for code in sorted(representatives)).encode()
        ).hexdigest(),
    }, residual


def compare_frozen_result(independent, residual, author):
    errors = []
    if not author.get("complete"):
        errors.append("Author certificate is not complete")
    if author.get("source_sha256") != EXPECTED_AUTHOR_SOURCE:
        errors.append("Author JSON does not bind the frozen source")
    for name, expected in author["counts"].items():
        actual = independent["counts"].get(name)
        if actual != expected:
            errors.append({"count": name, "author": expected, "independent": actual})
    authored_keys = set()
    scalar_names = (
        "m", "capacity", "support_bound", "degree_bound", "maximum_degree",
        "certificate",
    )
    for authored in author["nonnegative_geometric_budget_failures"]:
        points = frozenset(tuple(point) for point in authored["canonical_points"])
        assert len(points) == len(authored["canonical_points"])
        orbit = swap_closure(points)
        key = min(orbit)
        if key in authored_keys:
            errors.append("Duplicate author residual orbit")
        authored_keys.add(key)
        if key not in residual:
            errors.append({"unexpected_author_orbit": hex(key)})
            continue
        own = residual[key]
        oriented = measure(points)
        for name in scalar_names:
            if authored[name] != own[name]:
                errors.append({"orbit": hex(key), "field": name})
        for name in ("axis_length", "weight_coefficient"):
            if tuple(authored[name]) != oriented[name]:
                errors.append({"orbit": hex(key), "field": name})
        if tuple(map(tuple, authored["plane_rows"])) != rows_of_points(points):
            errors.append({"orbit": hex(key), "field": "plane_rows"})
        for name in ("weight_box_slope", "weight_box_lower_bound"):
            if Fraction(authored[name]) != Fraction(own[name]):
                errors.append({"orbit": hex(key), "field": name})
        if "label_check" in own:
            for name in ("ordered_triples_checked", "feasible_count", "feasible"):
                if authored.get("label_check", {}).get(name) != own["label_check"][name]:
                    errors.append({"orbit": hex(key), "label_field": name})
            if own["label_check"]["feasible"]:
                errors.append({"unresolved_orbit": hex(key)})
    if authored_keys != set(residual):
        errors.append("Residual orbit sets differ")
    return errors


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (CPU_HARD_LIMIT, CPU_HARD_LIMIT))
    author_source_bytes = (HERE / "two-support-core.py").read_bytes()
    author_json_bytes = (HERE / "two-support-core.json").read_bytes()
    source_binding = sha256(author_source_bytes).hexdigest()
    json_binding = sha256(author_json_bytes).hexdigest()
    assert source_binding == EXPECTED_AUTHOR_SOURCE
    assert json_binding == EXPECTED_AUTHOR_JSON

    independent, residual = independent_enumeration()
    # No author's list or geometry has been used to construct the domain.
    author = json.loads(author_json_bytes)
    errors = compare_frozen_result(independent, residual, author)
    check_cpu()
    assert sha256((HERE / "two-support-core.py").read_bytes()).hexdigest() == source_binding
    assert sha256((HERE / "two-support-core.json").read_bytes()).hexdigest() == json_binding
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = {
        "schema_version": 1,
        "complete": True,
        "verified": not errors,
        "purpose": "Independent finite-core verification after a paper reduction; not a genus scan",
        "audit_execution_index": AUDIT_EXECUTION_INDEX,
        "author_source_sha256": source_binding,
        "author_json_sha256": json_binding,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "cpu_hard_limit_seconds": CPU_HARD_LIMIT,
        "cpu_seconds": time.process_time(),
        "audit_body_cpu_seconds": time.process_time() - PROCESS_STARTED,
        "wall_seconds": time.perf_counter() - WALL_STARTED,
        "peak_rss_mib": peak_rss / (1024 * 1024 if sys.platform == "darwin" else 1024),
        "independent_method": {
            "plane_domain": "All nonincreasing partitions with row[j] <= 4-j; filter by directly evaluated F3",
            "height": "Defining maximum over every componentwise upper point; no dynamic programming",
            "symmetry": "Adjacent-swap closure with radix-seven occupancy integers",
            "labels": "Three explicit ordered loops, nonunit labels retained, bitset first collision",
            "author_data_use": "Hash binding and final comparison only; never an enumeration input",
        },
        **independent,
        "residual_orbits_compared": len(residual),
        "nonnegative_geometric_budget_failures": [
            residual[key] for key in sorted(residual)
        ],
        "errors": errors,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key not in ("all_plane_partitions", "nonnegative_geometric_budget_failures")
    }, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
