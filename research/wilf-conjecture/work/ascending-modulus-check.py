"""Two fixed sparse checks of the prescribed ascending coordinate lex order."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path
import time


def points(d, maximum_degree):
    for degree in range(maximum_degree + 1):
        for indices in itertools.combinations_with_replacement(range(d), degree):
            x = [0] * d
            for i in indices:
                x[i] += 1
            yield tuple(x)


def check(kind, started):
    d = 6
    if kind == "ternary":
        scale = (3 ** (d - 1) - 1) // 2
        m = 9 * scale + 10
        active = tuple(14 * scale + 16 + (3**i - 1) // 2 for i in range(d))
    else:
        scale = 4 ** (d - 1)
        m = 20 * scale
        active = tuple(32 * scale + 4**i for i in range(d))
    c = 4 * m
    a = 5 * m - 1
    maximum = c + a - 1
    target = c - 1
    zero = (0,) * d
    core = tuple(points(d, 3))
    weights = {x: sum(n * g for n, g in zip(x, active)) for x in points(d, 5)}
    residue_core = {weights[x] % m: x for x in core}
    assert len(residue_core) == len(core)
    fillers = tuple(r for r in range(1, m - 1) if r not in residue_core)
    filler_set = set(fillers)
    left = {j * m for j in range(4)}
    left.update(g + j * m for g in active for j in range(3))
    left.update(g + h for g, h in itertools.combinations_with_replacement(active, 2))

    def member(w):
        return w >= c or w in left

    assert all(x + y >= c or x + y in left for x in left for y in left)
    assert 6 * min(active) > maximum
    assert 2 * (c + 1) + min(active) > maximum
    assert c + 1 + 4 * min(active) > maximum

    # A non-m factorization is (active coordinates, sorted filler residues).
    # These are the three exhaustive types below the actual Apéry maximum.
    non_m = [None] * (maximum + 1)
    for x, w in weights.items():
        if w <= maximum and (non_m[w] is None or x < non_m[w][0]):
            non_m[w] = (x, ())
    single_candidates = 0
    for x in sorted(core):
        base = c + weights[x]
        if base >= maximum:
            continue
        for r in fillers:
            w = base + r
            if w > maximum:
                break
            single_candidates += 1
            if non_m[w] is None or x < non_m[w][0]:
                non_m[w] = (x, (r,))
        if time.process_time() - started > 9:
            raise RuntimeError("The 10 CPU second budget is exhausted")
    pair_count = 0
    for residual_sum in range(2, m - 1):
        first = residual_sum // 2
        while first > 0 and (first not in filler_set or residual_sum - first not in filler_set):
            first -= 1
        assert first > 0
        second = residual_sum - first
        w = 2 * c + residual_sum
        assert w <= maximum
        # Among two fillers the ascending coordinate lex minimizes every
        # early coordinate by maximizing the smaller positive residue.
        non_m[w] = (zero, (first, second))
        pair_count += 1

    # The first coordinate is m. Select its smallest feasible exponent.
    normal = [None] * (maximum + 1)
    for w in range(maximum + 1):
        if not member(w):
            continue
        if w == a:
            continue  # a itself is unavailable as a coordinate.
        for exponent in range(w // m + 1):
            base = non_m[w - exponent * m]
            if base is not None:
                normal[w] = (exponent, base[0], base[1])
                break
        # Some non-Apéry values may require the omitted primitive a.

    layer = Counter()
    cost_histogram = {}
    exception = []
    U = 0
    predecessor_checks = 0
    apery_count = 0
    digest = hashlib.sha256()
    for residue in range(a):
        w = residue if member(residue) else residue + a
        assert member(w) and not member(w - a)
        representation = normal[w]
        assert representation is not None
        exponent, x, selected_fillers = representation
        assert exponent * m + weights[x] + sum(c + r for r in selected_fillers) == w
        f = (target - w) % a
        cost = exponent * (f >= a - m)
        cost += sum(value * (f >= a - generator) for value, generator in zip(x, active))
        cost += sum(f >= a - c - r for r in selected_fillers)
        if exponent:
            assert normal[w - m] == (exponent - 1, x, selected_fillers)
            assert not member(w - m - a)
            predecessor_checks += 1
        for i, value in enumerate(x):
            if value:
                previous = list(x)
                previous[i] -= 1
                assert normal[w - active[i]] == (exponent, tuple(previous), selected_fillers)
                assert not member(w - active[i] - a)
                predecessor_checks += 1
        for r in set(selected_fillers):
            previous = list(selected_fillers)
            previous.remove(r)
            assert normal[w - c - r] == (exponent, x, tuple(previous))
            assert not member(w - c - r - a)
            predecessor_checks += 1
        if w < c:
            label = "left"
        elif w < a:
            label = "first_strip"
        else:
            label = f"gap_layer_{(w - a) // m}"
        layer[label] += cost
        cost_histogram.setdefault(label, Counter())[cost] += 1
        if label.startswith("gap_layer_"):
            number = (w - a) // m
            if (number < 3 and cost != 1) or (number == 3 and cost != 0):
                exception.append({"w": w, "h": w - a, "layer": number, "cost": cost,
                                  "m_exponent": exponent, "active": list(x), "filler_residue": list(selected_fillers)})
        digest.update(json.dumps([w, exponent, x, selected_fillers], separators=(",", ":")).encode())
        digest.update(b"\n")
        U += cost
        apery_count += 1
        if residue % 4096 == 0 and time.process_time() - started > 9:
            raise RuntimeError("The 10 CPU second budget is exhausted")
    assert apery_count == a
    T2 = d * (d + 1) // 2
    T3 = d * (d + 1) * (d + 2) // 6
    assert layer["left"] == 0
    assert layer["first_strip"] == m + 2 + 3 * d + 2 * T2 + 2 * T3
    assert layer["gap_layer_0"] == m + T2 - 3
    return {
        "family": kind, "d": d, "scale": scale, "m": m, "a": a, "c": c,
        "g": c - len(left), "n": len(left), "active_generator": list(active),
        "U_ascending": U, "U_minus_g": U - c + len(left),
        "layer_charge": dict(layer), "layer_cost_histogram": {k: dict(v) for k, v in cost_histogram.items()},
        "non_m_single_filler_candidates": single_candidates, "non_m_double_filler_values": pair_count,
        "apery_residue_count": apery_count, "canonical_predecessor_checks": predecessor_checks,
        "canonical_sparse_sequence_sha256": digest.hexdigest(), "exception": exception,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not __debug__:
        parser.error("assertions must remain enabled; do not run with -O")
    started = time.process_time()
    cases = [check(kind, started) for kind in ("ternary", "quaternary")]
    elapsed = time.process_time() - started
    assert elapsed < 10
    data = {"source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "cpu_seconds": elapsed, "cpu_budget_seconds": 10, "case": cases}
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": elapsed, "case": [{k: row[k] for k in
          ("family", "m", "a", "g", "U_ascending", "U_minus_g", "layer_charge", "layer_cost_histogram", "canonical_predecessor_checks")} for row in cases]}, indent=2))


if __name__ == "__main__":
    main()
