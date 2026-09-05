"""Exact construction and cyclic-moment checks for cubic-shadow.md."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import comb, factorial, gcd
from pathlib import Path
from time import process_time


def polynomial_remainder(value, divisor):
    while value.bit_length() >= divisor.bit_length():
        value ^= divisor << (value.bit_length() - divisor.bit_length())
    return value


def moment_coefficient(k):
    return 277 - 12 * 2**k + 3 ** (k - 1)


def moment_from_axis_power(axis_power, k):
    result = Fraction(moment_coefficient(k) * axis_power[k])
    for j in range(1, k):
        result += comb(k, j) * (12 - 2 ** (k - j - 1)) * axis_power[j] * axis_power[k - j]
    for i in range(1, k):
        for j in range(1, k - i):
            ell = k - i - j
            multinomial = factorial(k) // (factorial(i) * factorial(j) * factorial(ell))
            result += Fraction(multinomial, 6) * axis_power[i] * axis_power[j] * axis_power[ell]
    assert result.denominator == 1
    return result.numerator


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = process_time()
    d, m = 23, 2048
    powers = (0, 1, 5, 6, 7, 9, 11)
    divisor = sum(1 << i for i in powers)
    labels = [polynomial_remainder(1 << i, divisor) for i in range(d)]
    assert labels == [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024,
                      739, 1478, 367, 734, 1468, 411, 822, 1644, 1595, 1685, 1993, 1393]

    rows = []
    seen = set()
    for degree in range(4):
        for support in combinations(range(d), degree):
            syndrome = 0
            for i in support:
                syndrome ^= labels[i]
            mask = sum(1 << i for i in support)
            assert syndrome == polynomial_remainder(mask, divisor)
            assert syndrome not in seen
            seen.add(syndrome)
            rows.append({"support_mask": mask, "syndrome": syndrome})
    assert seen == set(range(m))

    # Separate multiplication calculation: all multiples of degree at most 22.
    distribution = Counter()
    for quotient in range(1, 1 << 12):
        coefficient = [0] * 23
        for i in range(12):
            if (quotient >> i) & 1:
                for j in powers:
                    coefficient[i + j] ^= 1
        distribution[sum(coefficient)] += 1
    assert dict(sorted(distribution.items())) == {7: 253, 8: 506, 11: 1288, 12: 1288,
                                                 15: 506, 16: 253, 23: 1}

    number = [comb(d, k) for k in range(4)]
    boundary = [0, 2, 4, d + 3]
    height = [3, 2, 1, 0]
    masses = sorted([boundary[k] for k in range(4) for _ in range(number[k])], reverse=True)
    C = sum(number[k] * boundary[k] * height[k] for k in range(4))
    Rsort = sum(i * value for i, value in enumerate(masses))
    V = sum(number[i] * number[j] * abs(boundary[i] - boundary[j])
            for i in range(4) for j in range(i + 1, 4))
    assert V == sum((m - 1 - 2 * i) * value for i, value in enumerate(masses))
    Q = (d - 1) * m * (m - 1) // 2
    assert sum(masses) == d * m
    assert (sum(number), C, number[3], V, Rsort, Q) == (
        2048, 1104, 1771, 10893720, 42764084, 46114816)
    assert divmod(Q - Rsort, m) == (1636, 204)
    assert C < number[3] and C < (Q - Rsort) // m

    # Every nontrivial two-element quotient of the constructed group is balanced.
    quotient_weight = Counter(
        sum((test & label).bit_count() % 2 for label in labels)
        for test in range(1, m)
    )
    assert dict(sorted(quotient_weight.items())) == {8: 506, 12: 1288, 16: 253}

    # Independent direct power sums check the rational generating identity.
    sample_axis = list(range(1, 24))
    sample_sum = [
        sum(sample_axis[i] for i in range(d) if (row["support_mask"] >> i) & 1)
        for row in rows
    ]
    axis_power = [0] + [sum(value**k for value in sample_axis) for k in range(1, 9)]
    moment_check = []
    for k in range(1, 9):
        direct = sum(value**k for value in sample_sum)
        recovered = moment_from_axis_power(axis_power, k)
        assert direct == recovered
        moment_check.append({"degree": k, "direct": direct, "from_axis_power": recovered})

    cyclic = []
    for k in range(1, 9):
        target = sum(pow(value, k, m) for value in range(m)) % m
        assert target == (1024 if k == 1 or k % 2 == 0 else 0)
        coefficient = moment_coefficient(k)
        factor = gcd(coefficient, m)
        period = m // factor
        residue = (target // factor) * pow(coefficient // factor, -1, period) % period
        lower = (residue & -residue).bit_length() - 1 if residue else period.bit_length() - 1
        assert period % (64 if k <= 7 else 32) == 0
        assert residue % (64 if k <= 7 else 32) == 0
        cyclic.append({"degree": k, "complete_group_moment_mod_2048": target,
                       "linear_coefficient": coefficient, "P_modulus": period,
                       "P_residue": residue, "v2_P_lower_bound": lower})
    assert [row["linear_coefficient"] for row in cyclic] == [
        254, 232, 190, 112, -26, -248, -530, -608]
    assert [row["v2_P_lower_bound"] for row in cyclic] == [9, 7, 10, 6, 10, 7, 10, 5]
    assert all(pow(value, 8, 32) == value % 2 for value in range(32))

    result = {
        "scope": "One explicit noncyclic transversal; exhaustive polynomial and subset certificate; eight cyclic-moment identities.",
        "group": {"type": "additive polynomial quotient over F_2", "dimension": 11,
                  "polynomial_exponent": powers, "polynomial_bitmask": divisor, "axis_label": labels},
        "B": {"definition": "all support subsets of {0,...,22} of size at most 3", "point": rows},
        "multiplication_certificate": {"nonzero_multiples": 4095, "max_degree": 22,
                                       "weight_distribution": dict(sorted(distribution.items())),
                                       "minimum_nonzero_weight": 7},
        "shape": {"d": d, "m": m, "layer_size": number, "boundary": boundary, "height": height,
                  "C": C, "t": number[3], "V": V, "Rsort": Rsort, "Q": Q,
                  "rounded_rhs": (Q - Rsort) // m, "rounded_remainder": (Q - Rsort) % m,
                  "rounded_margin": C - (Q - Rsort) // m,
                  "V_failure_threshold": m * (m + 1 + 2 * C)},
        "two_element_quotient_axis_weight": dict(sorted(quotient_weight.items())),
        "moment_identity_check": {"sample_axis": sample_axis, "degree": moment_check},
        "cyclic_obstruction": {"group_order": m, "moment": cyclic,
                               "final_congruence": "P_8 is divisible by 32; P_8 equals the number of odd axes modulo 32.",
                               "conclusion": "All 23 axis labels would be even, contradicting a complete cyclic transversal."},
        "all_checks_passed": True,
        "cpu_seconds": process_time() - start,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("all_checks_passed", "cpu_seconds", "source_sha256")}))


if __name__ == "__main__":
    main()
