"""Fixed rational-polynomial checks; no dimension or label search."""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path
from time import process_time


def constant(dimension, value):
    return {} if value == 0 else {(0,) * dimension: Fraction(value)}


def variable(dimension, index):
    return {tuple(int(i == index) for i in range(dimension)): Fraction(1)}


def plus(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, Fraction(0)) + value
    return {key: value for key, value in result.items() if value}


def times(left, right):
    result = {}
    for p, a in left.items():
        for q, b in right.items():
            key = tuple(x + y for x, y in zip(p, q))
            result[key] = result.get(key, Fraction(0)) + a * b
    return {key: value for key, value in result.items() if value}


def scale(term, factor):
    return {key: value * factor for key, value in term.items() if value * factor}


def power(term, exponent):
    dimension = len(next(iter(term)))
    result = constant(dimension, 1)
    for _ in range(exponent):
        result = times(result, term)
    return result


def v2_integer(value):
    assert value
    value = abs(value)
    return (value & -value).bit_length() - 1


def v2_fraction(value):
    return None if value == 0 else v2_integer(value.numerator) - v2_integer(value.denominator)


def encoded(term):
    return [{"exponent": key, "coefficient": str(value)} for key, value in sorted(term.items())]


def coefficient(d, k):
    return (d * d + d + 2) // 2 - (d + 1) * 2 ** (k - 1) + 3 ** (k - 1)


def evaluate_univariate(term, value):
    return sum(coefficient * value ** exponent[0] for exponent, coefficient in term.items())


def main():
    if not __debug__:
        raise SystemExit("Assertions are required; run this verifier without -O or -OO.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = process_time()

    # Formal Newton expansion in four indeterminates d, Z(t), Z(2t), Z(3t).
    d, z, z2, z3 = [variable(4, i) for i in range(4)]
    one = constant(4, 1)
    n = plus(d, one)
    F, F2, F3 = plus(d, z), plus(d, z2), plus(d, z3)
    newton = plus(one, F, scale(plus(power(F, 2), scale(F2, -1)), Fraction(1, 2)),
                  scale(plus(power(F, 3), scale(times(F, F2), -3), scale(F3, 2)), Fraction(1, 6)))
    m = scale(plus(power(d, 3), scale(d, 5), constant(4, 6)), Fraction(1, 6))
    A = scale(plus(power(d, 2), d, constant(4, 2)), Fraction(1, 2))
    claimed = plus(m, times(A, z), scale(times(n, z2), Fraction(-1, 2)),
                   scale(z3, Fraction(1, 3)), scale(times(n, power(z, 2)), Fraction(1, 2)),
                   scale(times(z, z2), Fraction(-1, 2)), scale(power(z, 3), Fraction(1, 6)))
    assert newton == claimed

    # Formal parity character and its equivalent capacity equation.
    dim, odd = variable(2, 0), variable(2, 1)
    sig = plus(dim, scale(odd, -2))
    Z = plus(sig, constant(2, 1))
    six_character = plus(constant(2, 6), scale(sig, 6),
                         scale(plus(power(sig, 2), scale(dim, -1)), 3),
                         power(sig, 3),
                         scale(times(plus(scale(dim, 3), constant(2, -2)), sig), -1))
    parity_factor = times(Z, plus(power(Z, 2), scale(dim, -3), constant(2, 5)))
    assert six_character == parity_factor
    q = plus(power(dim, 2), scale(dim, -1), constant(2, 6))
    capacity = plus(q, scale(times(odd, plus(dim, constant(2, 1), scale(odd, -1))), -4))
    assert capacity == plus(power(Z, 2), scale(dim, -3), constant(2, 5))

    # The entire progression is checked as polynomial identities, not sampled.
    t = variable(1, 0)
    progression = plus(constant(1, 23), scale(t, 1024))
    progression_n = plus(progression, constant(1, 1))
    progression_q = plus(power(progression, 2), scale(progression, -1), constant(1, 6))
    assert progression_n == scale(plus(constant(1, 3), scale(t, 128)), 8)
    assert progression_q == scale(plus(constant(1, 1), scale(t, 90), scale(power(t, 2), 2048)), 512)

    base_coefficient = [coefficient(23, k) for k in range(1, 17)]
    coefficient_valuation = [v2_integer(value) for value in base_coefficient]
    assert coefficient_valuation == [1, 3, 1, 4, 1, 3, 1, 5, 1, 3, 1, 4, 1, 3, 1, 7]
    odd_root_progression = plus(constant(1, 23), scale(t, 512))
    coefficient_difference = []
    for k in range(1, 17):
        actual = plus(scale(plus(power(odd_root_progression, 2), odd_root_progression,
                                constant(1, 2)), Fraction(1, 2)),
                      scale(plus(odd_root_progression, constant(1, 1)), -2 ** (k - 1)),
                      constant(1, 3 ** (k - 1) - base_coefficient[k - 1]))
        expected = scale(times(t, plus(constant(1, 47 - 2**k), scale(t, 512))), 256)
        assert actual == expected
        coefficient_difference.append({"degree": k, "difference_polynomial": encoded(actual)})

    odd_root = 1
    for precision in range(1, 19):
        if (odd_root * odd_root - odd_root + 6) & (1 << precision):
            odd_root += 1 << precision
    assert odd_root == 308759
    assert v2_integer(odd_root * odd_root - odd_root + 6) == 19
    higher_coefficient = [coefficient(odd_root, k) for k in range(1, 65)]
    higher_valuation = [v2_integer(value) for value in higher_coefficient]
    assert max(higher_valuation) == higher_valuation[47] == 11
    assert max(value for k, value in enumerate(higher_valuation, 1) if k != 48) == 7

    indicator = []
    indicator_64 = None
    for N in (8, 16, 64):
        x = variable(1, 0)
        falling, E = constant(1, 1), {}
        for j in range(1, N + 1):
            falling = times(falling, plus(x, constant(1, 1 - j)))
            E = plus(E, scale(falling, Fraction((-1) ** (j + 1) * 2 ** (j - 1), factorial(j))))
        valuation = {str(key[0]): v2_fraction(value) for key, value in E.items()}
        assert all(value is not None and value >= 0 for value in valuation.values())
        assert v2_fraction(E[(N,)]) == 0
        checked_value = [0, 1, 2, N - 1, N, N + 1, 2**N + 3]
        for value in checked_value:
            binomial = sum((-1) ** (j + 1) * 2 ** (j - 1) * comb(value, j)
                           for j in range(1, min(value, N) + 1))
            assert evaluate_univariate(E, value) == binomial
            assert binomial % 2**N == value % 2
        indicator.append({"degree": N, "power_coefficient": encoded(E), "coefficient_v2": valuation,
                          "fixed_evaluation": checked_value, "modulus": 2**N})
        if N == 64:
            indicator_64 = E

    # Linear inequalities in s: endpoint checks prove the complete indicated intervals.
    criterion = []
    for N, lo, hi, rho_offset, eta_offset in [(8, 9, 11, -3, -4), (16, 11, 21, -4, -6)]:
        previous_max = max(coefficient_valuation[:N - 1])
        tau = coefficient_valuation[N - 1]
        endpoint = []
        for s in (lo, hi):
            a, rho, eta, nu, omega = s + 2, s + rho_offset, s + eta_offset, 3, s
            assert 2 * rho - 1 >= a
            assert previous_max <= a - 1 - rho
            assert eta == a - 1 - tau
            assert 0 <= eta < rho and eta < N and eta > nu
            assert omega != eta + nu + 2
            endpoint.append({"s": s, "a": a, "rho": rho, "eta": eta,
                             "capacity_difference": omega - eta - nu - 2})
        criterion.append({"N": N, "s_interval": [lo, hi], "rho_equals_s_plus": rho_offset,
                          "eta_equals_s_plus": eta_offset, "previous_coefficient_v2_max": previous_max,
                          "last_coefficient_v2": tau, "endpoint": endpoint})

    weighted_score = []
    indicator_64_mod_8 = {
        exponent[0]: value.numerator * pow(value.denominator, -1, 8) % 8
        for exponent, value in indicator_64.items()
        if value.numerator * pow(value.denominator, -1, 8) % 8
    }
    assert indicator_64_mod_8 == {48: 4, 64: 5}
    for k in range(1, 65):
        weight = v2_fraction(indicator_64.get((k,), Fraction(0)))
        assert weight is not None
        offset = weight + (1 if k == 1 or k % 2 == 0 else 2) - higher_valuation[k - 1]
        weighted_score.append({"degree": k, "coefficient_v2": higher_valuation[k - 1],
                               "indicator_coefficient_v2": weight, "moment_bound_offset": offset,
                               "moment_bound_is_exact": k == 1 or k % 2 == 0})
    assert [(row["degree"], row["moment_bound_offset"]) for row in weighted_score
            if row["moment_bound_offset"] == -8] == [(48, -8)]
    assert min(row["moment_bound_offset"] for row in weighted_score if row["degree"] != 48) == -5
    higher_endpoint = []
    for s in (22, 71):
        a, eta = s + 2, s - 8
        assert 2 * s - 17 >= a and 3 * s - 23 >= a
        assert 3 < eta < 64
        assert s != eta + 3 + 2
        higher_endpoint.append({"s": s, "a": a, "eta": eta,
                                "quadratic_nonlinearity_bound": 2 * s - 17,
                                "cubic_nonlinearity_bound": 3 * s - 23,
                                "capacity_difference": s - eta - 3 - 2})

    boundary = []
    for dimension in (3, 4):
        modulus = sum(comb(dimension, k) for k in range(4))
        axes = [1 << i for i in range(dimension)]
        images = {sum(axes[i] for i in support) % modulus
                  for size in range(4) for support in combinations(range(dimension), size)}
        assert images == set(range(modulus))
        boundary.append({"d": dimension, "m": modulus, "cyclic_axis": axes, "complete": True})

    result = {
        "scope": "Fixed symbolic identities, indicator-polynomial coefficients, valuation intervals, and two specified legal boundaries; no dimension or label search.",
        "newton_polynomial": {"variables": ["d", "Z(t)", "Z(2t)", "Z(3t)"], "coefficient": encoded(claimed)},
        "parity_character_numerator": {"variables": ["d", "number_of_odd_axes"], "coefficient": encoded(parity_factor)},
        "progression": {"d": "23+1024t", "n_factor_8": [3, 128], "q_factor_512": [1, 90, 2048],
                        "v2_n": 3, "v2_q": 9, "v2_m": 11},
        "coefficient_at_d_23": base_coefficient,
        "coefficient_v2": coefficient_valuation,
        "coefficient_on_d_23_mod_512": coefficient_difference,
        "parity_indicator": indicator,
        "moment_criterion_interval": criterion,
        "higher_coefficient": {"odd_root_mod_2_power_19": odd_root,
                               "value": higher_coefficient, "v2": higher_valuation,
                               "unique_exception_degree": 48, "exception_v2": 11,
                               "other_v2_max": 7},
        "indicator_64_dominance": {"weighted_score": weighted_score, "unique_minimum_degree": 48,
                                   "unique_minimum_offset": -8, "other_offset_minimum": -5,
                                   "polynomial_mod_8": indicator_64_mod_8,
                                   "s_interval": [22, 71], "endpoint": higher_endpoint,
                                   "nonlinear_support_fact": "A term of total degree at most 64 contains at most one P_48."},
        "legal_boundary": boundary,
        "theorem": "For odd d with 9 <= v2(d^2-d+6) <= 71, B_d has no complete cyclic linear labeling.",
        "all_checks_passed": True,
        "cpu_seconds": process_time() - start,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("all_checks_passed", "cpu_seconds", "source_sha256")}))


if __name__ == "__main__":
    main()
