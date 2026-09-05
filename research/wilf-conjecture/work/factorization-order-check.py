"""Three fixed checks for factorization-order quantifiers and target shifts."""

from hashlib import sha256
from pathlib import Path
from time import process_time
import argparse
import json
import resource


def semigroup(generators):
    generators = tuple(sorted(generators))
    m, a = generators[0], generators[-1]
    reached = [False] * 257
    reached[0] = True
    for value in range(1, len(reached)):
        reached[value] = any(value >= p and reached[value - p] for p in generators)
    run = 0
    conductor = None
    for value, present in enumerate(reached):
        run = run + 1 if present else 0
        if run == m:
            conductor = value - m + 1
            break
    assert conductor is not None
    assert not reached[conductor - 1]
    assert all(reached[conductor:conductor + m])
    for p in generators:
        assert not any(reached[x] and reached[p - x] for x in range(1, p))
    apery = tuple(next(w for w in range(r, conductor + a, a) if reached[w])
                  for r in range(a))
    gaps = tuple(x for x in range(conductor) if not reached[x])
    assert max(apery) == conductor + a - 1
    return {"generator": generators, "weights": generators[:-1], "a": a,
            "c": conductor, "g": len(gaps), "n": conductor - len(gaps),
            "W": len(generators) * (conductor - len(gaps)) - conductor,
            "apery_by_residue": apery, "gap": gaps}


def representative_dp(data, key):
    weights = data["weights"]
    maximum = max(data["apery_by_residue"])
    best = [None] * (maximum + 1)
    best[0] = (0,) * len(weights)
    for value in range(1, maximum + 1):
        choices = []
        for i, p in enumerate(weights):
            if value >= p and best[value - p] is not None:
                point = list(best[value - p])
                point[i] += 1
                choices.append(tuple(point))
        if choices:
            best[value] = min(choices, key=key)
    assert all(best[w] is not None for w in data["apery_by_residue"])
    return {w: best[w] for w in data["apery_by_residue"]}


def audit_section(data, representatives):
    weights, a = data["weights"], data["a"]
    d = len(weights)
    B = set(representatives.values())
    assert set(representatives) == set(data["apery_by_residue"])
    assert len(B) == a
    for value, point in representatives.items():
        assert sum(p * y for p, y in zip(weights, point)) == value
        for i, coordinate in enumerate(point):
            if coordinate:
                predecessor = list(point)
                predecessor[i] -= 1
                assert tuple(predecessor) in B
    boundary = {}
    for point in B:
        boundary[point] = 0
        for i in range(d):
            successor = list(point)
            successor[i] += 1
            if tuple(successor) not in B:
                boundary[point] += point[i] + 1
    assert sum(boundary.values()) == d * a
    assert 2 * sum(representatives) == a * (2 * data["g"] + a - 1)
    Q = (d - 1) * a * (a - 1) // 2
    U, R = [], []
    for target in range(a):
        residue = {w: (target - w) % a for w in representatives}
        U.append(sum(point[i] for w, point in representatives.items()
                     for i, p in enumerate(weights) if residue[w] >= a - p))
        R.append(sum(boundary[point] * residue[w]
                     for w, point in representatives.items()))
        assert R[-1] - Q == a * (U[-1] - data["g"])
    for target in range(a):
        next_residue = (target + 1) % a
        next_point = representatives[data["apery_by_residue"][next_residue]]
        assert U[next_residue] - U[target] == d - boundary[next_point]
    assert sum(U) == sum(representatives)
    actual_target = max(representatives) % a
    return {"representative": [{"value": w, "point": representatives[w],
                                 "boundary": boundary[representatives[w]]}
                                for w in sorted(representatives)],
            "Q": Q, "U_by_target": U, "R_by_target": R,
            "actual_target": actual_target, "actual_U": U[actual_target],
            "minimum_U": min(U),
            "minimum_target": [r for r, value in enumerate(U) if value == min(U)],
            "all_target_identity_and_difference_pass": True}


def lower_nonmonomial():
    data = semigroup(tuple(range(9, 18)))
    weights = data["weights"]

    def point(*parts):
        return tuple(parts.count(p) for p in weights)

    pairs = [(9, 9), (9, 10), (9, 11), (9, 12),
             (9, 13), (9, 14), (11, 13), (10, 15)]
    representatives = {0: point()}
    representatives.update({p: point(p) for p in weights})
    representatives.update({sum(parts): point(*parts) for parts in pairs})
    section = audit_section(data, representatives)
    comparisons = [((9, 12), (10, 11)), ((10, 15), (12, 13)),
                   ((11, 13), (9, 15))]
    chosen, rejected = [], []
    for selected_parts, rejected_parts in comparisons:
        left, right = point(*selected_parts), point(*rejected_parts)
        assert sum(selected_parts) == sum(rejected_parts)
        assert representatives[sum(selected_parts)] == left
        assert right not in representatives.values()
        chosen.append(left)
        rejected.append(right)
    assert tuple(map(sum, zip(*chosen))) == tuple(map(sum, zip(*rejected)))
    assert section["actual_U"] == data["g"] == 8
    return {**data, "section": section,
            "comparison_cycle": [{"chosen": left, "rejected": right}
                                 for left, right in zip(chosen, rejected)],
            "no_monomial_order_certificate": "Three strict comparisons have equal total exponent vectors."}


def monomial_noncoordinate():
    data = semigroup((8, 14, 18, 19))
    ordering_weight = (4, 6, 9)
    representatives = representative_dp(
        data, lambda point: (sum(c * y for c, y in zip(ordering_weight, point)), point))
    assert representatives[32] == (0, 1, 1)
    assert representatives[36] == (1, 2, 0)
    comparisons = [(32, (0, 1, 1), (4, 0, 0)),
                   (36, (1, 2, 0), (0, 0, 2))]
    for value, chosen, alternative in comparisons:
        assert sum(p * y for p, y in zip(data["weights"], alternative)) == value
        assert sum(c * y for c, y in zip(ordering_weight, chosen)) < sum(
            c * y for c, y in zip(ordering_weight, alternative))
    first_coordinate_witness = {}
    for i in range(3):
        witnesses = [value for value, chosen, alternative in comparisons
                     if chosen[i] > alternative[i]]
        assert witnesses
        first_coordinate_witness[data["weights"][i]] = witnesses[0]
    section = audit_section(data, representatives)
    ascending = audit_section(data, representative_dp(data, lambda point: point))
    assert section["actual_U"] == 31 and ascending["actual_U"] == 32
    return {**data, "ordering_weight": ordering_weight,
            "tie_rule": "ascending lexicographic exponent tuple",
            "section": section, "ascending_section": ascending,
            "coordinate_first_obstruction": first_coordinate_witness}


def nonminimal_actual_target():
    data = semigroup((5, 6, 8, 9))
    representatives = representative_dp(data, lambda point: point)
    section = audit_section(data, representatives)
    assert section["actual_target"] == 7
    assert section["actual_U"] == 8 and data["g"] == 5
    assert section["minimum_U"] == 5 and section["minimum_target"] == [4]
    assert section["U_by_target"] == [13, 11, 9, 7, 5, 8, 10, 8, 10]
    return {**data, "order": "ascending coordinate lex", "section": section}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; run Python without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    started = process_time()
    data = {"scope": "Exactly three specified semigroups; no semigroup or section search.",
            "lower_nonmonomial": lower_nonmonomial(),
            "monomial_noncoordinate": monomial_noncoordinate(),
            "nonminimal_actual_target": nonminimal_actual_target(),
            "all_checks_passed": True,
            "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
    data["cpu_seconds"] = process_time() - started
    assert data["cpu_seconds"] < 5
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"all_checks_passed": True, "cpu_seconds": data["cpu_seconds"],
                      "ordinary_U": data["lower_nonmonomial"]["section"]["actual_U"],
                      "positive_weight_U": data["monomial_noncoordinate"]["section"]["actual_U"],
                      "ascending_U_same_semigroup": data["monomial_noncoordinate"]["ascending_section"]["actual_U"],
                      "third_target_U": data["nonminimal_actual_target"]["section"]["U_by_target"]}))


if __name__ == "__main__":
    main()
