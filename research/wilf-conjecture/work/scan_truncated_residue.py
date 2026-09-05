"""Scan truncated three-generator families at the actual Apery maximum."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from time import monotonic

from modular_adversary import direct_objective, evaluate, representative, verify
from verify_semigroup import Semigroup


def truncated(m: int, a: int, q: int) -> Semigroup:
    conductor = q * m
    member = [False] * conductor
    member[0] = True
    for k in range(1, conductor):
        member[k] = any(k >= w and member[k - w] for w in (m, a, a + 1))
    return Semigroup.from_gaps(k for k in range(1, conductor) if not member[k])


def run(max_m: int, seconds: float) -> dict:
    started = monotonic()
    count = 0
    complete = True
    best = None
    failure = None
    for m in range(8, max_m + 1):
        if not complete:
            break
        for q in (4, 5, 6, 8):
            if not complete:
                break
            for a in range((7 * m + 4) // 5, (9 * m) // 5 + 1):
                if monotonic() - started >= seconds:
                    complete = False
                    break
                s = truncated(m, a, q)
                cost = list(s.generators[1:])
                u = [w % m for w in cost]
                B = representative(m, u, cost)
                verify(B, m, u)
                M = max(s.apery)
                assert {sum(x * w for x, w in zip(b, cost)) for b in B} == set(s.apery)
                _, _, _, histogram = evaluate(B, m, u)
                r = M % m
                R = sum(h * ((r - residue) % m) for residue, h in enumerate(histogram))
                target = (len(cost) - 1) * m * (m - 1) // 2
                slack = R - target
                count += 1
                item = {"input": {"m": m, "a": a, "q": q},
                        "generators": list(s.generators), "m": s.m, "e": s.e,
                        "c": s.c, "g": s.g, "L": s.L, "W": s.wilf,
                        "M": M, "r": r, "R": R, "target": target,
                        "slack": slack}
                if best is None or slack < best["slack"]:
                    assert direct_objective(B, m, u, r) == R
                    best = item
                if slack < 0:
                    item["B"] = sorted(B)
                    item["weights_in_coordinate_order"] = cost
                    item["endpoint_histogram"] = histogram
                    failure = item
                    complete = False
                    break
            if failure:
                break
        if failure:
            break
    return {"family": "<m,a,a+1> union [q*m,infinity)", "m_min": 8,
            "m_max_requested": max_m, "q_values": [4, 5, 6, 8],
            "a_range": "ceil(7*m/5) through floor(9*m/5), inclusive",
            "time_limit_seconds": seconds, "elapsed_seconds": monotonic() - started,
            "completed_requested_grid": complete, "cases": count,
            "case_count_note": "Parameter triples, not necessarily distinct semigroups",
            "best": best, "counterexample_to_residue_condition": failure}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-m", type=int, default=100)
    parser.add_argument("--seconds", type=float, default=50)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.max_m < 8 or args.seconds <= 0:
        parser.error("--max-m must be >=8 and --seconds positive")
    result = run(args.max_m, args.seconds)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
