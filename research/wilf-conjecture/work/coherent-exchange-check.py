"""Fixed independent checks for legal exchanges and a shortening obstruction."""

from hashlib import sha256
from pathlib import Path
from time import process_time
import argparse
import json


def value(point, weights):
    return sum(x * weight for x, weight in zip(point, weights))


def below(left, right):
    return all(x <= y for x, y in zip(left, right))


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def predecessor(point, axis):
    return point[:axis] + (point[axis] - 1,) + point[axis + 1:]


def lower(points):
    return all(not point[i] or predecessor(point, i) in points
               for point in points for i in range(len(point)))


def boundary(points, point):
    return sum(point[i] + 1 for i in range(len(point))
               if point[:i] + (point[i] + 1,) + point[i + 1:] not in points)


def exact_closure(generators):
    multiplicity = min(generators)
    reached = [True]
    run = 0
    while run < multiplicity:
        n = len(reached)
        reached.append(any(n >= p and reached[n - p] for p in generators))
        run = run + 1 if reached[-1] else 0
    conductor = len(reached) - multiplicity
    return reached, conductor


def coin_section(values, weights, order):
    """Integer-weight lex dynamic programming; no enumeration of sections."""
    dp = [None] * (max(values) + 1)
    dp[0] = tuple(0 for _ in weights)
    for n in range(1, len(dp)):
        choices = []
        for i, weight in enumerate(weights):
            if n >= weight and dp[n - weight] is not None:
                point = list(dp[n - weight])
                point[i] += 1
                choices.append(tuple(point))
        if choices:
            dp[n] = min(choices, key=lambda point: tuple(point[i] for i in order))
    assert all(dp[n] is not None for n in values)
    points = {dp[n] for n in values}
    assert len(points) == len(values) and lower(points)
    return {n: dp[n] for n in values}


def count_U(section, weights, a, target):
    return sum(x * int((target - w) % a >= a - weight)
               for w, point in section.items() for x, weight in zip(point, weights))


def block_exchange(points, old, new, weights):
    assert old in points and new not in points
    assert value(old, weights) == value(new, weights)
    context = {subtract(point, old) for point in points if below(old, point)}
    removed = {add(old, z) for z in context}
    retained = points - removed
    inserted = {add(new, z) for z in context}
    assert lower(context) and lower(retained) and not (inserted & points)
    candidate = retained | inserted
    assert sorted(value(point, weights) for point in candidate) == sorted(
        value(point, weights) for point in points)
    missing_face_predecessors = []
    for i, coordinate in enumerate(new):
        if coordinate:
            for z in sorted(context):
                if z[i] == 0:
                    required = add(predecessor(new, i), z)
                    if required not in retained:
                        missing_face_predecessors.append({"axis": i, "context": z,
                                                          "missing": required})
    assert lower(candidate) == (not missing_face_predecessors)
    return {"context": sorted(context), "candidate": sorted(candidate),
            "is_lower": lower(candidate),
            "missing_face_predecessors": missing_face_predecessors}


def verify_family(p):
    a = 4 * p + 1
    weights = (2 * p, 3 * p)
    generators = (*weights, a)
    reached, conductor = exact_closure(generators)
    genus = sum(not yes for yes in reached[:conductor])

    def member(n):
        return n >= conductor or (n >= 0 and reached[n])

    assert all(not any(g > h and member(g - h) for h in generators)
               for g in generators)
    apery = sorted(next(w for w in range(r, conductor + a, a) if member(w))
                   for r in range(a))
    expected_base = [0, *range(2, a), a + 1]
    assert apery == [p * n for n in expected_base]
    assert conductor == 4 * p * p - 2 * p
    assert genus == 2 * p * p - p
    maximum = max(apery)
    assert maximum == p * (a + 1)
    target = maximum % a
    assert target == p

    long = coin_section(apery, weights, (1, 0))
    short = coin_section(apery, weights, (0, 1))
    changes = []
    for w in apery:
        x, y = long[w]
        assert y < 2 and short[w][0] < 3
        K = x // 3
        assert short[w] == (x - 3 * K, y + 2 * K)
        assert sum(short[w]) == sum(long[w]) - K
        s = (w - conductor) % a
        old_cost = sum(coordinate for coordinate, weight in zip(long[w], weights)
                       if weight > s)
        new_cost = sum(coordinate for coordinate, weight in zip(short[w], weights)
                       if weight > s)
        assert new_cost - old_cost == (-K if s < 2 * p else 2 * K if s < 3 * p else 0)
        if K:
            changes.append({"weight": w, "old": long[w], "new": short[w],
                            "reduction_count": K, "s": s,
                            "old_cost": old_cost, "new_cost": new_cost})
    U_long = count_U(long, weights, a, target)
    U_short = count_U(short, weights, a, target)
    assert U_long == 2 * p * p
    assert U_short == 2 * p * p + p - int(p % 3 != 0)
    base_change = next(row for row in changes if row["weight"] == 6 * p)
    assert base_change["new_cost"] - base_change["old_cost"] == -1
    block_difference = []
    for h in range(1, p + 1):
        block = 0
        for k in range(3):
            w = p * (4 * h + k - 2)
            s = (k + 1) * p - h
            assert (w - conductor) % a == s
            block += sum(coordinate for coordinate, weight in zip(short[w], weights)
                         if weight > s)
            block -= sum(coordinate for coordinate, weight in zip(long[w], weights)
                         if weight > s)
        expected = 2 * ((2 * h) // 3) - (2 * h - 1) // 3 - (2 * h - 2) // 3
        assert block == expected == (h - 1) % 3
        block_difference.append(block)
    assert sum(block_difference) == U_short - U_long

    result = {"p": p, "generators": generators, "a": a,
              "c": conductor, "g": genus, "M": maximum, "actual_target": target,
              "apery": apery, "long_section": [long[w] for w in apery],
              "short_section": [short[w] for w in apery],
              "U_long": U_long, "U_short": U_short,
              "increase": U_short - U_long, "block_difference": block_difference,
              "changed_value_count": len(changes), "changes": changes}
    if p in (2, 3):
        exchange = block_exchange(set(long.values()), (3, 0), (0, 2), weights)
        assert exchange["is_lower"] == (p == 2)
        if p == 2:
            assert set(map(tuple, exchange["candidate"])) == set(short.values())
        result["one_pass_block_exchange"] = exchange
        all_long = [count_U(long, weights, a, r) for r in range(a)]
        all_short = [count_U(short, weights, a, r) for r in range(a)]
        difference = [new - old for old, new in zip(all_long, all_short)]
        old_b = {w % a: boundary(set(long.values()), point) for w, point in long.items()}
        new_b = {w % a: boundary(set(short.values()), point) for w, point in short.items()}
        assert sum(difference) == 0 and min(difference) < 0 < max(difference)
        for r in range(a):
            next_r = (r + 1) % a
            assert difference[next_r] - difference[r] == old_b[next_r] - new_b[next_r]
        result.update({"all_target_long_U": all_long, "all_target_short_U": all_short,
                       "all_target_difference": difference,
                       "long_boundary_by_residue": old_b,
                       "short_boundary_by_residue": new_b})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=float, default=10)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Python optimization would disable certificate assertions")
    if not 0 < args.seconds <= 10:
        parser.error("seconds must be in (0,10]")
    started = process_time()
    cases = []
    for p in (2, 3, 4, 5, 6, 10, 30, 101):
        cases.append(verify_family(p))
        assert process_time() - started <= args.seconds
    report = {"scope": "Eight predetermined family members; closure and two fixed lex recursions, no enumeration of semigroups or sections.",
              "case": cases, "all_checks_passed": True,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "cpu_seconds": process_time() - started}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": report["cpu_seconds"],
                      "case": [{key: row[key] for key in ("p", "U_long", "U_short", "increase")}
                               for row in cases]}))


if __name__ == "__main__":
    main()
