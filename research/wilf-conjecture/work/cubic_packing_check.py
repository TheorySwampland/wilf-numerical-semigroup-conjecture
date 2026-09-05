"""Attach finite-group packing or quotient obstructions to all small cubic shapes."""

from __future__ import annotations

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import runpy
import time


WORK = Path(__file__).resolve().parent
HELPER = WORK / "cubic_bound_check.py"
BASE = runpy.run_path(str(HELPER))


def difference_certificate(B, d):
    S = set(B)
    zero = (0,) * d
    units = [tuple(int(i == j) for j in range(d)) for i in range(d)]
    for mask in range(1, 1 << d):
        D = [zero] + [units[i] for i in range(d) if mask >> i & 1]
        A = [a for a in B if all(tuple(x + y for x, y in zip(a, b)) in S for b in D)]
        diff = {tuple(x - y for x, y in zip(a, b)) for a in A for b in D}
        if len(diff) > len(B):
            return {"method": "difference_injection", "A": A, "D": D,
                    "difference": sorted(diff), "difference_count": len(diff)}
    return None


def exceptional_certificate(B):
    full = {p for p in product(range(4), repeat=3) if sum(p) <= 3}
    patterns = {
        "order_17": {(2, 1, 0), (1, 2, 0), (1, 1, 1)},
        "order_18_parity": {(1, 2, 0), (1, 0, 2)},
        "order_18_mod_3": {(2, 0, 1), (1, 2, 0)},
    }
    canonical = BASE["canonical"]
    key = next((key for key, missing in patterns.items()
                if canonical(full - missing, 3) == canonical(B, 3)), None)
    assert key is not None, B
    standard = full - patterns[key]
    result = {"method": key, "standard_B": sorted(standard),
              "missing_cubic": sorted(patterns[key]),
              "coordinate_sum": [sum(p[i] for p in standard) for i in range(3)]}
    if key == "order_17":
        assert result["coordinate_sum"] == [11, 11, 14]
        pairs = [(9, 16), (10, 15), (11, 14), (12, 13)]
        exhaustive_pairs = [(a, b) for a in range(4, 17) for b in range(a + 1, 17)
                            if (a + b) % 17 == 8]
        assert exhaustive_pairs == pairs
        collisions = [((2, 0, 0), (0, 0, 1)), ((2, 0, 0), (0, 0, 3)),
                      ((3, 0, 0), (0, 1, 2)), ((3, 0, 0), (0, 0, 2))]
        for (a, b), (x, y) in zip(pairs, collisions):
            assert x in standard and y in standard and x != y
            assert sum(t * u for t, u in zip(x, (a, b, 1))) % 17 == sum(t * u for t, u in zip(y, (a, b, 1))) % 17
        result.update({"normalized_pairs": pairs, "collision": collisions})
    elif key == "order_18_parity":
        sums = [sum((-1) ** sum(a * b for a, b in zip(p, u)) for p in standard)
                for u in product(range(2), repeat=3)]
        assert 0 not in sums
        result["parity_character_sums"] = sums
    else:
        assert result["coordinate_sum"] == [12, 13, 14]
        assert sum(1 for x, _, _ in standard if x == 0) == 10
        counts = [[sum((a * x + y + z) % 3 == r for x, y, z in standard)
                   for r in range(3)] for a in range(3)]
        assert counts == [[8, 5, 5], [9, 3, 6], [8, 5, 5]]
        result["normalized_mod_3_counts"] = counts
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    rows = []
    counts = {"difference_injection": 0, "order_17": 0,
              "order_18_parity": 0, "order_18_mod_3": 0}
    for d in (2, 3):
        # This already verified helper enumerates every full-axis cubic lower
        # set with C < 2t. Filtering C < t cannot omit a required shape.
        for B, stats in BASE["shapes"](d):
            if stats["C"] >= stats["cubic_count"]:
                continue
            certificate = difference_certificate(B, d)
            if certificate is None:
                assert d == 3
                certificate = exceptional_certificate(B)
            counts[certificate["method"]] += 1
            rows.append({"dimension": d, "m": len(B), "B": B,
                         **stats, "certificate": certificate})
    assert len(rows) == 18
    assert counts == {"difference_injection": 15, "order_17": 1,
                      "order_18_parity": 1, "order_18_mod_3": 1}
    result = {"source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "helper_sha256": {HELPER.name: hashlib.sha256(HELPER.read_bytes()).hexdigest()},
              "scope": "All C<t shapes for 2<=d<=3 and maximum degree 3, modulo coordinate permutations; arbitrary finite abelian group labels of order m are excluded.",
              "classification_source": "Shared cubic_bound_check.py shapes helper; all 18 saved point sets exactly cross-checked against cubic-single-bound.json. The obstruction checks differ, but the shape enumeration implementation is shared.",
              "complete": True, "counts": counts, "case": rows, "status": "passed",
              "elapsed_seconds": time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": counts,
                      "elapsed_seconds": result["elapsed_seconds"]}))


if __name__ == "__main__":
    main()
