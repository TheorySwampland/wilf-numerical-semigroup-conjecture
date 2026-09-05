"""Check the terminal-carry/gap-tail bridge on fixed witnesses and its sharp family."""

import argparse
import hashlib
import json
import runpy
import time
from collections import Counter
from pathlib import Path


WORK = Path(__file__).resolve().parent
HELPER = WORK / "carry-bound-check.py"
CARRY = runpy.run_path(str(HELPER))


def verify(m, weights, deadline):
    assert time.monotonic() < deadline
    data = CARRY["analyze"](m, weights, include_points=True)
    assert data is not None
    d = len(weights)
    generators = sorted([m, *weights])
    member = [True]
    consecutive = 0
    while consecutive < m:
        value = len(member)
        member.append(any(value >= a and member[value - a] for a in generators))
        consecutive = consecutive + 1 if member[-1] else 0
        assert time.monotonic() < deadline
    conductor = len(member) - m
    primitive = [value for value in range(1, len(member)) if member[value]
                 and not any(a < value and member[value - a] for a in generators)]
    assert primitive == generators
    left = [value for value in range(conductor) if member[value]]
    gaps = [value for value in range(conductor) if not member[value]]
    pf = [f for f in gaps if all(f + a >= conductor or member[f + a]
                               for a in generators)]
    assert pf == data["pseudo_frobenius"]
    A = [next(value for value in range(r, len(member), m) if member[value])
         for r in range(m)]
    assert A == [value for value, _ in CARRY["apery"](m, weights)]
    M = max(A)
    k = {a: (M - a) // m for a in A}
    r = {a: (M - a) % m for a in A}
    terminal = [f + m for f in pf]
    B = {tuple(point) for point in data["point"]}
    b = {}
    for point in B:
        value = sum(x * weight for x, weight in zip(point, weights))
        b[value] = sum(point[i] + 1 for i in range(d)
                       if point[:i] + (point[i] + 1,) + point[i + 1:] not in B)
    assert sum(b.values()) == d * m
    n = len(left)
    assert sum(k.values()) == n
    covers = {z: {z - m - s for s in left if s <= z - m} for z in terminal}
    tail = sum(n - len(cover) for cover in covers.values())
    overlap = sum(sum(gap in cover for cover in covers.values()) - 1 for gap in gaps)
    reach = {}
    overlap_zero = 0
    delayed_mass = Counter()
    eta_checks = 0
    for a in A:
        eta = {z: (A[(z - a) % m] - (z - a)) // m for z in terminal}
        assert all(A[(z - a) % m] - (z - a) == m * eta[z] >= 0 for z in terminal)
        reach[a] = {z for z in terminal if eta[z] == 0}
        assert reach[a]
        q = a // m
        overlap_zero += q * (len(reach[a]) - 1)
        for z in terminal:
            delayed_mass[eta[z]] += max(0, q - eta[z])
        for j in range(1, q + 1):
            gap = a - j * m
            assert gap in gaps
            for z in terminal:
                assert (gap in covers[z]) == (j > eta[z])
                eta_checks += 1
    assert sum(delayed_mass.values()) - len(gaps) == overlap
    assert delayed_mass[0] - len(gaps) == overlap_zero
    for z in terminal:
        count = sum(max(0, k[a] - k[z] - int(r[a] < r[z])) for a in A)
        assert count == len(covers[z])
    tail_indicator = sum(k[a] > k[z] and r[a] < r[z] for a in A for z in terminal)
    layer = []
    for h in range(1, max(k[z] for z in terminal) + 1):
        N = sum(k[a] >= h for a in A)
        terminal_count = sum(k[z] >= h for z in terminal)
        basin = [a for a in A if all(k[z] >= h for z in reach[a])]
        mass = sum(b[a] for a in basin)
        assert mass <= d * N
        assert not basin or terminal_count >= 1
        layer.append({"h": h, "N": N, "terminal_count": terminal_count,
                      "basin": sorted(basin), "basin_mass": mass})
    remainder = sum(b[a] * min(k[z] for z in reach[a]) for a in A)
    assert remainder == sum(row["basin_mass"] for row in layer)
    assert remainder == data["terminal_carry_remainder"]
    assert tail == tail_indicator + sum(row["N"] * row["terminal_count"] for row in layer)
    assert remainder <= d * tail
    maximum_depth = max(k[z] for z in terminal)
    capped_layer_count = sum(min(k[a], maximum_depth) for a in A)
    maximum_tail = n - len(covers[min(terminal)])
    assert maximum_tail == max(n - len(cover) for cover in covers.values())
    assert capped_layer_count <= maximum_tail <= tail
    assert remainder <= d * capped_layer_count
    wilf = (d + 1) * n - conductor
    assert wilf == data["wilf_slack"] == (d - len(pf)) * n + tail + overlap
    assert wilf == data["apery_quotient_dynamic_bound"] - data["H_actual"] + remainder
    return {
        "generators": generators, "coordinate_weights": weights,
        "m": m, "e": d + 1, "c": conductor, "g": len(gaps), "n": n,
        "type": len(pf), "pf": pf, "apery": A, "H": data["H_actual"],
        "C": data["C"], "K": data["K"], "Lq": data["apery_quotient_dynamic_bound"],
        "terminal_remainder": remainder, "tail": tail,
        "tail_layer_part": tail - tail_indicator, "tail_indicator_part": tail_indicator,
        "overlap": overlap, "overlap_zero": overlap_zero,
        "delayed_overlap": overlap - overlap_zero,
        "delayed_coverage_mass": dict(sorted(delayed_mass.items())),
        "terminal_only_wilf_bound": (d - len(pf)) * n + tail + overlap_zero,
        "wilf": wilf, "bridge_upper_bound": d * tail,
        "maximum_terminal_depth": maximum_depth, "maximum_tail": maximum_tail,
        "capped_layer_count": capped_layer_count,
        "bridge_capped_upper_bound": d * capped_layer_count,
        "bridge_max_tail_upper_bound": d * maximum_tail,
        "layer": layer, "eta_checks": eta_checks,
        "independent_closure_and_all_identity_checks": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=30)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 30:
        parser.error("seconds must be in (0,30]")
    start = time.monotonic()
    deadline = start + args.seconds
    fixed = [(14, [22, 23, 57, 61, 62, 63]), (73, [74, 177, 322, 948]),
             (83, [558, 580, 823, 161, 817, 559]), (89, [169, 170, 179])]
    report = {"scope": "four stored witnesses and six fixed sharp-family members; no search",
              "seconds_limit": args.seconds,
              "sample": [verify(m, weights, deadline) for m, weights in fixed], "family": []}
    for u, d in [(1, 2), (1, 8), (2, 2), (4, 2), (3, 4), (20, 4)]:
        m = u + d
        cutoff = (2 * u + 1) * m
        weights = [2 * m + 1, *[cutoff + r for r in range(u + 1, m)]]
        result = verify(m, weights, deadline)
        expected_A = [i * (2 * m + 1) for i in range(u + 1)] + weights[1:]
        assert result["apery"] == expected_A
        expected = {"e": d + 1, "c": cutoff, "n": (u + 1) ** 2, "type": d,
                    "terminal_remainder": u * d + 1, "tail": u + 1,
                    "overlap": (d - 1) * u * u, "overlap_zero": 0,
                    "H": 0, "wilf": u + 1 + (d - 1) * u * u}
        assert all(result[key] == value for key, value in expected.items())
        result["parameter"] = {"u": u, "d": d}
        result["all_family_formulas_match"] = True
        report["family"].append(result)
    assert time.monotonic() < deadline
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = hashlib.sha256(HELPER.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"elapsed_seconds": report["elapsed_seconds"],
                      "sample": [{key: row[key] for key in ["m", "terminal_remainder", "tail",
                                  "overlap", "overlap_zero", "delayed_overlap", "wilf"]}
                                 for row in report["sample"]],
                      "family_count": len(report["family"])}))


if __name__ == "__main__":
    main()
