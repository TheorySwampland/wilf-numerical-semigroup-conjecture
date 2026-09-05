"""Bounded follow-up near the smallest gluing residual margin and low-W bases."""

import argparse
import hashlib
import itertools
import json
import math
import runpy
import time
from pathlib import Path


WORK = Path(__file__).resolve().parent
HELPER = WORK / "generator-modulus-check.py"
MODULE = runpy.run_path(str(HELPER))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=8)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 8:
        parser.error("seconds must be in (0,8]")
    start = time.monotonic()
    bases = [[13, 14, 16, 17], [13, 16, 17, 27], [7, 11, 12, 20],
             [6, 7, 9, 17], [7, 8, 10, 19], [4, 5, 6, 7], [4, 9, 10, 11],
             [3, 4, 5], [3, 7, 8]]
    base_A = [[value for value, _ in MODULE["APERY"](g[0], g[1:])] for g in bases]
    report = {"scope": "focused gluing neighborhood; fixed low-W bases; no random proposals",
              "seconds_limit": args.seconds, "checked": 0, "attempted": 0,
              "best": None, "counterexample": None, "stopped_on_time": False}
    preferred = [4, 6, 8, 9, 10, 12, 13, 14, 15, 16]
    qs = preferred + [q for q in range(2, 61) if q not in preferred]
    stop = False
    for q in qs:
        for offset in range(1, 5):
            for index, g in enumerate(bases):
                report["attempted"] += 1
                if time.monotonic() - start >= args.seconds - 0.5:
                    report["stopped_on_time"] = stop = True
                    break
                a = q * g[-1] + offset
                if math.gcd(q, a) != 1 or a < base_A[index][a % g[0]]:
                    continue
                orders = [g, list(reversed(g))]
                if q == 4 and offset == 1 and index < 2:
                    orders = list(itertools.permutations(g))
                for order in orders:
                    row = MODULE["measure"](a, order, scale=q)
                    row.update({"base_generators": g, "q": q, "offset": offset,
                                "generators": sorted([a, *[q * value for value in g]])})
                    report["checked"] += 1
                    if report["best"] is None or row["H"] > report["best"]["H"]:
                        report["best"] = row
                    if row["H"] > 0:
                        report["counterexample"] = MODULE["measure"](a, order, scale=q, include_points=True)
                        report["counterexample"].update({key: row[key] for key in
                                                        ["base_generators", "q", "offset", "generators"]})
                        stop = True
                        break
                if stop:
                    break
            if stop:
                break
        if stop:
            break
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    assert report["elapsed_seconds"] <= args.seconds
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["helper_sha256"] = hashlib.sha256(HELPER.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
