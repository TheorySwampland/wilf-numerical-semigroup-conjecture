#!/usr/bin/env python3
"""Fixed algebra for the cyclic cubic character note; no label search."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import time


def valuation_two(value: int) -> int:
    assert value
    return (abs(value) & -abs(value)).bit_length() - 1


def add_poly(left: list[int], right: list[int]) -> list[int]:
    result = [0] * max(len(left), len(right))
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    return result


def scale_poly(poly: list[int], scalar: int) -> list[int]:
    return [scalar * value for value in poly]


def mul_poly(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for first, a_value in enumerate(left):
        for second, b_value in enumerate(right):
            result[first + second] += a_value * b_value
    return result


def pow_poly(poly: list[int], exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = mul_poly(result, poly)
    return result


def eval_poly(poly: list[int], value: int) -> int:
    result = 0
    for coefficient in reversed(poly):
        result = result * value + coefficient
    return result


def cyclic_product(left: list[int], right: list[int]) -> list[int]:
    assert len(left) == len(right)
    modulus = len(left)
    result = [0] * modulus
    for first, a_value in enumerate(left):
        for second, b_value in enumerate(right):
            result[(first + second) % modulus] += a_value * b_value
    return result


def multiple_distribution(count: list[int], multiplier: int) -> list[int]:
    result = [0] * len(count)
    for residue, frequency in enumerate(count):
        result[multiplier * residue % len(count)] += frequency
    return result


def exact_valuation_argument(
    poly: list[int], exponent: int, odd_modulus: int = 9, odd_residue: int = 1
) -> int:
    """Lift one odd-derivative root, then choose the opposite next bit."""
    assert exponent >= 1
    argument = 0
    for bit in range(exponent):
        modulus = 1 << (bit + 1)
        if eval_poly(poly, argument) % modulus:
            argument += 1 << bit
        assert eval_poly(poly, argument) % modulus == 0
    if eval_poly(poly, argument) % (1 << (exponent + 1)) == 0:
        argument += 1 << exponent
    period = 1 << (exponent + 1)
    argument += period * ((odd_residue - argument) * pow(period, -1, odd_modulus) % odd_modulus)
    assert argument % odd_modulus == odd_residue
    assert valuation_two(eval_poly(poly, argument)) == exponent
    return argument


def zero_branch_fixture(target_s: int) -> dict:
    argument = exact_valuation_argument([3, 13, 16], target_s - 8, 3, 0)
    assert argument > 0 and argument % 2 == 1
    assert (256 * argument * (argument + 1)) % 3 == 0
    dimension = 23 + 256 * argument * (argument + 1) // 3
    z_value = 8 * (1 + 2 * argument)
    n_value = dimension + 1
    q_value = dimension**2 - dimension + 6
    assert z_value**2 == 3 * dimension - 5
    assert valuation_two(q_value) == target_s
    assert (n_value + z_value) % 16 == (n_value - z_value) % 16 == 0
    augmented = [(n_value + (-1)**residue * z_value) // 16 for residue in range(16)]
    axis_count = augmented.copy()
    axis_count[0] -= 1
    assert min(axis_count) >= 0 and sum(axis_count) == dimension
    p_two = multiple_distribution(axis_count, 2)
    p_three = multiple_distribution(axis_count, 3)
    square = cyclic_product(axis_count, axis_count)
    cube = cyclic_product(square, axis_count)
    mixed = cyclic_product(axis_count, p_two)
    quadratic_numerator = [square[index] - p_two[index] for index in range(16)]
    cubic_numerator = [cube[index] - 3 * mixed[index] + 2 * p_three[index] for index in range(16)]
    assert all(value % 2 == 0 for value in quadratic_numerator)
    assert all(value % 6 == 0 for value in cubic_numerator)
    ball_count = [
        int(index == 0) + axis_count[index] + quadratic_numerator[index] // 2 + cubic_numerator[index] // 6
        for index in range(16)
    ]
    size = sum(math.comb(dimension, degree) for degree in range(4))
    assert size == n_value * q_value // 6 and size % 16 == 0
    assert ball_count == [size // 16] * 16
    return {
        "branch": "A(i)=0",
        "target_s": target_s,
        "r": argument,
        "d": dimension,
        "z": z_value,
        "q": q_value,
        "m": size,
        "axis_mod_sixteen_count": axis_count,
        "ball_mod_sixteen_count": ball_count,
        "uniform": True,
        "complete_cyclic_labeling_claimed": False,
    }


def quotient_fixture(f_poly: list[int], target_s: int) -> dict:
    argument = exact_valuation_argument(f_poly, target_s - 13)
    v_value = 1 + 4 * argument
    u_value = 2 * v_value
    assert v_value % 9 == 5 and u_value % 9 == 1
    assert (2 * u_value**2 + 1) % 3 == 0
    w_value = (2 * u_value**2 + 1) // 3
    assert (64 * w_value**2 + 5) % 3 == 0
    dimension = (64 * w_value**2 + 5) // 3
    q_value = dimension**2 - dimension + 6
    assert valuation_two(q_value) == target_s
    assert (dimension + 1) % 8 == 0
    k_value = (dimension + 1) // 8
    z_value, x_value = 8 * w_value, 4 * u_value
    assert z_value**2 == 3 * dimension - 5
    assert x_value**2 == 3 * z_value - 8
    augmented_four = [
        2 * (k_value + w_value + u_value),
        2 * (k_value - w_value),
        2 * (k_value + w_value - u_value),
        2 * (k_value - w_value),
    ]
    assert sum(augmented_four) == dimension + 1
    assert all(value > 0 and value % 4 == 0 for value in augmented_four)
    augmented_sixteen = [augmented_four[residue % 4] // 4 for residue in range(16)]
    axis_count = augmented_sixteen.copy()
    axis_count[0] -= 1
    assert min(axis_count) >= 0 and sum(axis_count) == dimension
    # Newton's identities count unordered distinct axes, including repeated residues.
    p_two = multiple_distribution(axis_count, 2)
    p_three = multiple_distribution(axis_count, 3)
    square = cyclic_product(axis_count, axis_count)
    cube = cyclic_product(square, axis_count)
    mixed = cyclic_product(axis_count, p_two)
    quadratic_numerator = [square[index] - p_two[index] for index in range(16)]
    cubic_numerator = [cube[index] - 3 * mixed[index] + 2 * p_three[index] for index in range(16)]
    assert all(value % 2 == 0 for value in quadratic_numerator)
    assert all(value % 6 == 0 for value in cubic_numerator)
    quadratic = [value // 2 for value in quadratic_numerator]
    cubic = [value // 6 for value in cubic_numerator]
    ball_count = [
        int(index == 0) + axis_count[index] + quadratic[index] + cubic[index]
        for index in range(16)
    ]
    size = sum(math.comb(dimension, degree) for degree in range(4))
    assert size == (dimension + 1) * q_value // 6 and size % 16 == 0
    assert ball_count == [size // 16] * 16
    return {
        "target_s": target_s,
        "t": argument,
        "v": v_value,
        "u": u_value,
        "w": w_value,
        "d": dimension,
        "q": q_value,
        "m": size,
        "z": z_value,
        "X": x_value,
        "augmented_mod_four_count": augmented_four,
        "axis_mod_sixteen_count": axis_count,
        "ball_mod_sixteen_count": ball_count,
        "uniform": True,
        "complete_cyclic_labeling_claimed": False,
    }


def main() -> None:
    if not __debug__:
        raise SystemExit("Assertions are required; run this verifier without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.process_time()

    # The simpler zero-character branch has only a quadratic lifting polynomial.
    zero_f, zero_g = [3, 13, 16], [6, 19, 16]
    three_d = [69, 256, 256]
    nine_q = add_poly(add_poly(pow_poly(three_d, 2), scale_poly(three_d, -3)), [54])
    assert nine_q == scale_poly(mul_poly(zero_f, zero_g), 256)
    assert add_poly(three_d, [-5]) == pow_poly([8, 16], 2)
    zero_fixtures = [zero_branch_fixture(target_s) for target_s in (9, 72)]
    assert zero_fixtures[0]["r"] == 3 and zero_fixtures[0]["d"] == 1047

    nonzero_eight_axis = [3, 2, 5, 2, 4, 2, 3, 2]
    assert sum(nonzero_eight_axis) == 23
    eight_p_two = multiple_distribution(nonzero_eight_axis, 2)
    eight_p_three = multiple_distribution(nonzero_eight_axis, 3)
    eight_square = cyclic_product(nonzero_eight_axis, nonzero_eight_axis)
    eight_cube = cyclic_product(eight_square, nonzero_eight_axis)
    eight_mixed = cyclic_product(nonzero_eight_axis, eight_p_two)
    six_eight_ball = [
        6 * int(index == 0) + 6 * nonzero_eight_axis[index]
        + 3 * (eight_square[index] - eight_p_two[index])
        + eight_cube[index] - 3 * eight_mixed[index] + 2 * eight_p_three[index]
        for index in range(8)
    ]
    assert six_eight_ball == [6 * 256] * 8

    # Clear denominators in q after w=(2u^2+1)/3 and d=(64w^2+5)/3.
    numerator = [1, 0, 2]
    cleared = add_poly(
        add_poly(scale_poly(pow_poly(numerator, 4), 64), scale_poly(pow_poly(numerator, 2), 63)),
        [81],
    )
    p_poly = [52, 0, 191, 0, 447, 0, 512, 0, 256]
    assert cleared == scale_poly(p_poly, 4)
    q_poly = [13, 0, 191, 0, 1788, 0, 8192, 0, 16384]
    assert [value * 2**index for index, value in enumerate(p_poly)] == scale_poly(q_poly, 4)
    composed = [0]
    for exponent, coefficient in enumerate(q_poly):
        composed = add_poly(composed, scale_poly(pow_poly([1, 4], exponent), coefficient))
    assert all(coefficient % 8 == 0 for coefficient in composed)
    f_poly = [coefficient // 8 for coefficient in composed]
    assert f_poly[0] == 3321 and f_poly[1] == 93879
    assert all(coefficient % 2 == 0 for coefficient in f_poly[2:])
    assert valuation_two(eval_poly(q_poly, 1)) == 3
    derivative_at_one = sum(index * coefficient for index, coefficient in enumerate(q_poly))
    assert derivative_at_one == 187758 and valuation_two(derivative_at_one) == 1

    fixtures = [quotient_fixture(f_poly, target_s) for target_s in (14, 72)]
    assert fixtures[0]["v"] == 5 and fixtures[0]["d"] == 95767
    assert time.process_time() - started < 10

    central_coefficient = math.comb(96, 48)
    cubic_coefficient = math.factorial(144) // (6 * math.factorial(48)**3)
    assert valuation_two(central_coefficient) == 2
    assert valuation_two(cubic_coefficient) == 3
    # If v2(n)=3, then v2(n/2-2^47)=2, so the first full coefficient has v2=4.
    repeated = {
        "P48_squared_in_S96": {"central_binomial": central_coefficient, "central_binomial_v2": 2, "full_coefficient_v2_when_v2_n_is_3": 4},
        "P48_cubed_in_S144": {"coefficient": cubic_coefficient, "v2": 3},
    }
    diagonal = []
    for exponent in (1, 2, 3, 4, 5, 6):
        degree = 1 << exponent
        coefficient_valuation = degree - 1 - valuation_two(math.factorial(degree))
        assert coefficient_valuation == 0
        diagonal.append({"j": degree, "leading_Newton_coefficient_v2": coefficient_valuation})
    elapsed = time.process_time() - started
    assert elapsed < 10
    source_path = Path(__file__).resolve()
    result = {
        "description": "Fixed polynomial algebra, four prescribed C16 quotient-count fixtures, and one C8 nonzero-character fixture; no label enumeration or new moment-order search.",
        "source_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "cpu_seconds": elapsed,
        "cpu_limit_seconds": 10,
        "complete": True,
        "stop_reason": "completed_fixed_algebra",
        "polynomial_coefficients_ascending": {"f(r)": zero_f, "g(r)": zero_g, "P(u)": p_poly, "Q(v)": q_poly, "F(t)=Q(1+4t)/8": f_poly},
        "Q_at_one": eval_poly(q_poly, 1),
        "Q_derivative_at_one": derivative_at_one,
        "quotient_fixtures": fixtures,
        "zero_branch_quotient_fixtures": zero_fixtures,
        "nonzero_C8_character_fixture": {
            "d": 23,
            "axis_mod_eight_count": nonzero_eight_axis,
            "ball_mod_eight_count": [value // 6 for value in six_eight_ball],
            "A_at_primitive_eighth_root": {"real": 0, "imaginary": 2},
            "uniform": True,
            "complete_cyclic_labeling_claimed": False,
        },
        "repeated_moment_coefficient": repeated,
        "fixed_Newton_diagonal_check": diagonal,
        "proof_only": [
            "C2/C4 plus the first two moments force z^2=3d-5 for every s>=9; either A(i)=0 or z>0 and A(i)=X in 4Z with X^2=3z-8.",
            "Odd-derivative quadratic bit lifting and CRT give infinitely many dimensions with uniform C16 quotient counts for each s>=9; a separate nonzero-C4 branch works for every s>=14.",
            "The infinite Newton rows and ordinary-power columns cannot be interchanged; the note gives the convergence proof.",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(args.output), "cpu_seconds": elapsed, "zero_branch_fixture_s": [9, 72], "nonzero_branch_fixture_s": [14, 72], "complete": True, "source_sha256": result["source_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
