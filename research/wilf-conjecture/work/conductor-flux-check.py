"""Fixed sparse checks for the conductor-flux counterexample family."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import struct
import time


def active_core(d: int):
    result = []
    for degree in range(4):
        for indices in itertools.combinations_with_replacement(range(d), degree):
            point = [0] * d
            for i in indices:
                point[i] += 1
            result.append(tuple(point))
    return result


def digest_integers(values):
    digest = hashlib.sha256()
    for value in values:
        digest.update(struct.pack("<Q", value))
    return digest.hexdigest()


def check(d: int, started: float):
    scale = (3 ** (d - 1) - 1) // 2
    m = 9 * scale + 10
    c = 4 * m
    active = tuple(14 * scale + 16 + (3**i - 1) // 2 for i in range(d))
    core = active_core(d)
    weight = {x: sum(a * b for a, b in zip(x, active)) for x in core}
    by_residue = {w % m: x for x, w in weight.items()}
    assert len(by_residue) == len(core)
    assert 0 in by_residue and m - 1 not in by_residue
    assert all(w < 5 * m for w in weight.values())
    assert 4 * min(active) > 5 * m - 1
    assert min(active) > m and max(active) < 2 * m

    # Reconstruct S independently from its small left part and a full tail.
    left = {0, m, 2 * m, 3 * m}
    left.update(a + j * m for a in active for j in range(3))
    left.update(a + b for a, b in itertools.combinations_with_replacement(active, 2))
    assert len(left) == 4 + 3 * d + d * (d + 1) // 2
    assert max(left) < c and c - 1 not in left

    def member(value):
        return value >= c or value in left

    assert all(a + b >= c or a + b in left for a in left for b in left)
    positive_left = left - {0}
    decomposable = {a + b for a in positive_left for b in positive_left}
    primitive = {a for a in positive_left if a not in decomposable}
    primitive.update(a for a in range(c, c + m) if a not in decomposable)
    expected_primitive = {m, *active}
    expected_primitive.update(c + r for r in range(m) if r not in by_residue)
    assert primitive == expected_primitive
    e = len(primitive)
    assert max(primitive) == c + m - 1

    # Every residue is checked by membership, without a generator-times-m scan.
    apery = []
    for r in range(m):
        w = next(r + j * m for j in range(5) if member(r + j * m))
        apery.append(w)
        expected = weight[by_residue[r]] if r in by_residue else c + r
        assert w == expected
        assert not member(w - m)
    maximum = max(apery)
    assert maximum == c + m - 1
    assert sum(apery) % m == m * (m - 1) // 2 % m
    genus_numerator = 2 * sum(apery) - m * (m - 1)
    assert genus_numerator % (2 * m) == 0
    genus = genus_numerator // (2 * m)
    n = len(left)
    assert genus == c - n

    isolated = m - len(core)
    axes = e - 1
    zero = (0,) * d
    k = {x: max(0, (maximum - w) // m) for x, w in weight.items()}
    boundary = {}
    horizontal = 4 * isolated
    for x in core:
        children = 0
        for i in range(d):
            child = list(x)
            child[i] += 1
            child = tuple(child)
            if child in weight:
                children += x[i] + 1
                # Count crossing m-translates directly from the two heights.
                horizontal += (x[i] + 1) * (k[x] - k[child])
        if x == zero:
            children += isolated
        boundary[x] = axes + sum(x) - children
    K = sum(boundary[x] * k[x] for x in core)
    flux = n + horizontal
    W = e * n - c
    H_from_layers = K - W
    residue = {x: (maximum - w) % m for x, w in weight.items()}
    residue_sum = m * (m - 1) // 2
    R = sum(boundary[x] * residue[x] for x in core)
    R += (axes + 1) * (residue_sum - sum(residue.values()))
    Q = (axes - 1) * residue_sum
    assert (Q - R) % m == 0
    H = (Q - R) // m
    expected_H = (d + 1) * d * (d - 1) // 6
    assert H == H_from_layers == c - flux == expected_H
    assert K == isolated * (3 * d + d * (d + 1) // 2)
    assert flux - genus == n - H

    # Directly reconstruct both new Apéry sets from membership, then charge
    # sparse coordinates in B_m x N. Neither bridge identity computes U.
    def check_modulus(modulus, primitive_modulus):
        target = c - 1
        U = 0
        count = 0
        predecessor_checks = 0
        digest = hashlib.sha256()
        for r in range(modulus):
            if r % 4096 == 0 and time.process_time() - started > 9.0:
                raise RuntimeError("The single-process 10 CPU second budget is exhausted")
            w = r if member(r) else modulus + r
            assert member(w) and not member(w - modulus)
            base = apery[w % m]
            vertical, remainder = divmod(w - base, m)
            assert vertical >= 0 and remainder == 0
            f = (target - w) % modulus
            U += vertical * (f >= modulus - m)
            if vertical:
                assert not member(w - m - modulus)
                predecessor_checks += 1
            point = by_residue.get(w % m)
            if point is None:
                if primitive_modulus:
                    assert base != modulus
                U += f >= modulus - base
                assert not member(w - base - modulus)
                predecessor_checks += 1
            else:
                for i, multiplicity in enumerate(point):
                    if multiplicity:
                        U += multiplicity * (f >= modulus - active[i])
                        assert not member(w - active[i] - modulus)
                        predecessor_checks += 1
            digest.update(struct.pack("<Q", w))
            count += 1
        assert count == modulus
        if primitive_modulus:
            assert U <= flux - 4
        else:
            assert U == flux
        return {
            "modulus": modulus,
            "primitive_modulus": primitive_modulus,
            "target": target,
            "U": U,
            "U_minus_g": U - genus,
            "residue_count": count,
            "predecessor_check_count": predecessor_checks,
            "apery_sha256_uint64le_by_residue": digest.hexdigest(),
        }

    extra_modulus = [check_modulus(max(primitive), True), check_modulus(c + max(primitive), False)]
    assert time.process_time() - started < 10.0
    return {
        "d": d,
        "scale": scale,
        "m": m,
        "active_generator": list(active),
        "core_size": len(core),
        "isolated_generator_count": isolated,
        "e": e,
        "c": c,
        "g": genus,
        "n": n,
        "M": maximum,
        "K": K,
        "W": W,
        "Q": Q,
        "R": R,
        "H": H,
        "V": flux,
        "V_minus_g": flux - genus,
        "left": sorted(left),
        "active_core": [list(x) for x in core],
        "primitive_sha256_uint64le": digest_integers(sorted(primitive)),
        "apery_sha256_uint64le_by_residue": digest_integers(apery),
        "extra_modulus": extra_modulus,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not __debug__:
        parser.error("assertions must remain enabled; do not run with -O")
    started = time.process_time()
    cases = [check(d, started) for d in (6, 7)]
    elapsed = time.process_time() - started
    result = {
        "status": "all fixed checks passed",
        "method": "full-tail closure, independent primitive reconstruction, all-residue membership, sparse direct maximum-primitive and redundant-modulus charge",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "cpu_seconds": elapsed,
        "cpu_budget_seconds": 10,
        "case": cases,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cpu_seconds": elapsed, "case": [{k: row[k] for k in ("d", "m", "e", "n", "H", "V_minus_g", "extra_modulus")} for row in cases]}, indent=2))


if __name__ == "__main__":
    main()
