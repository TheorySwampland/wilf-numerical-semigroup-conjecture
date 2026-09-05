"""Independently check carry compensation in the truncated two-generator family."""

import argparse
import hashlib
import json
import runpy
from pathlib import Path


def verify_parameter(parameter, analyze):
    m = 3 * parameter + 2
    a = 5 * parameter + 2
    b = a + 1
    cutoff = 4 * m
    limit = 5 * m
    generated = [False] * limit
    generated[0] = True
    for value in range(1, limit):
        generated[value] = any(value >= generator and generated[value - generator]
                               for generator in (m, a, b))
    member = [value >= cutoff or generated[value] for value in range(limit)]
    primitive = [value for value in range(m, limit) if member[value]
                 and not any(member[left] and member[value - left]
                             for left in range(m, value - m + 1))]
    assert primitive[0] == m
    independent_apery = [next(value for value in range(residue, limit, m)
                              if member[value]) for residue in range(m)]
    result = analyze(m, primitive[1:])
    assert result is not None
    result["parameter"] = parameter
    extra_axis = m - 10
    assert len(primitive) == m - 7
    assert result["M"] == max(independent_apery) == 5 * m - 1
    assert result["conductor"] == cutoff
    assert cutoff - result["genus"] == 13
    assert result["H_actual"] == 1
    assert result["C"] == 7 * extra_axis
    assert result["dynamic_bound"] == result["K"] == 9 * extra_axis
    assert result["apery_quotient_dynamic_bound"] == result["K"]
    assert result["terminal_carry_remainder"] == 0
    assert result["wilf_slack"] == 27 * parameter - 73
    result["independent_apery"] = independent_apery
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameter", nargs="+", type=int, default=[4, 5, 6, 10, 100])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if any(parameter < 4 for parameter in args.parameter):
        parser.error("all family parameters must be at least 4")
    helper = Path(__file__).with_name("carry-bound-check.py")
    analyze = runpy.run_path(str(helper))["analyze"]
    result = {"parameter": args.parameter, "case": []}
    for parameter in args.parameter:
        case = verify_parameter(parameter, analyze)
        result["case"].append(case)
        print(f"t={parameter} m={case['m']} C={case['C']} K={case['K']} H={case['H_actual']}",
              flush=True)
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["helper_sha256"] = hashlib.sha256(helper.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
