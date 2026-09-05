#!/usr/bin/env python3
"""Fixed quotient-tower and coefficient certificates; no label or moment search."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import time


def v_two(value: int) -> int:
    assert value
    return (abs(value) & -abs(value)).bit_length() - 1


def fixed_polynomial(value: int) -> int:
    return value * value - 3 * value + 8


def lift_simple_root(prime: int, precision: int, initial: int) -> int:
    assert precision >= 1
    root = initial
    modulus = prime
    assert fixed_polynomial(root) % modulus == 0
    for _ in range(1, precision):
        digit = (
            -(fixed_polynomial(root) // modulus)
            * pow(2 * root - 3, -1, prime)
        ) % prime
        root += digit * modulus
        modulus *= prime
        assert fixed_polynomial(root) % modulus == 0
    return root


def cyclic_product(left: list[int], right: list[int]) -> list[int]:
    assert len(left) == len(right)
    order = len(left)
    result = [0] * order
    for first, a_value in enumerate(left):
        for second, b_value in enumerate(right):
            result[(first + second) % order] += a_value * b_value
    return result


def multiply_residue(count: list[int], multiplier: int) -> list[int]:
    result = [0] * len(count)
    for residue, frequency in enumerate(count):
        result[multiplier * residue % len(count)] += frequency
    return result


def reconstruct_ball(count: list[int]) -> list[int]:
    square = cyclic_product(count, count)
    cube = cyclic_product(square, count)
    p_two = multiply_residue(count, 2)
    p_three = multiply_residue(count, 3)
    mixed = cyclic_product(count, p_two)
    result = []
    for residue in range(len(count)):
        quadratic = square[residue] - p_two[residue]
        cubic = cube[residue] - 3 * mixed[residue] + 2 * p_three[residue]
        assert quadratic % 2 == 0 and cubic % 6 == 0
        result.append(
            int(residue == 0) + count[residue] + quadratic // 2 + cubic // 6
        )
    return result


def ramanujan_two(level: int, residue: int) -> int:
    if residue % (1 << level) == 0:
        return 1 << (level - 1)
    if residue % (1 << (level - 1)) == 0:
        return -(1 << (level - 1))
    return 0


def tower_fixture(b_value: int, s_value: int) -> dict:
    length = b_value - 3
    precision = s_value - 4 * length
    assert length >= 1 and precision >= 5
    alpha_precision = precision + 4 * length + 1
    alpha = lift_simple_root(2, alpha_precision, 0)
    gamma = lift_simple_root(3, length + 1, 1)
    two_modulus = 1 << (precision + 1)
    three_modulus = 3 ** (length + 1)
    initial_two = (alpha + (1 << precision)) % two_modulus
    top = initial_two + two_modulus * (
        (gamma - initial_two) * pow(two_modulus, -1, three_modulus)
        % three_modulus
    )
    assert top > 0
    assert v_two(top - alpha) == precision
    assert (top - gamma) % three_modulus == 0
    reverse_iterate = [top]
    for _ in range(length):
        numerator = reverse_iterate[-1] ** 2 + 8
        assert numerator % 3 == 0
        reverse_iterate.append(numerator // 3)
    x_value = list(reversed(reverse_iterate))
    assert all(
        x_value[index] > x_value[index + 1] > 0
        for index in range(length)
    )
    distance_valuation = [
        v_two(value - alpha) for value in x_value
    ]
    assert distance_valuation == [
        precision + 4 * (length - index) for index in range(length + 1)
    ]
    for index in range(1, length + 1):
        assert x_value[index] ** 2 == 3 * x_value[index - 1] - 8
    n_value, z_value = x_value[0], x_value[1]
    dimension = n_value - 1
    q_value = dimension**2 - dimension + 6
    assert q_value == n_value**2 - z_value**2
    assert v_two(q_value) == s_value
    assert v_two(n_value - z_value) == s_value - 4
    assert v_two(n_value + z_value) == 4
    assert dimension % 512 == 23
    order = 1 << b_value
    augmented = []
    numerator_valuation = []
    for residue in range(order):
        numerator = n_value + sum(
            x_value[level] * ramanujan_two(level, residue)
            for level in range(1, length + 1)
        )
        assert numerator > 0 and numerator % order == 0
        if residue % (1 << length) == 0:
            expected_valuation = b_value
        else:
            ell = v_two(residue)
            expected_valuation = precision + 4 * length - 3 * ell - 4
        assert v_two(numerator) == expected_valuation
        augmented.append(numerator // order)
        numerator_valuation.append(expected_valuation)
    assert sum(augmented) == n_value
    odd_support = [index for index, value in enumerate(augmented) if value % 2]
    assert odd_support == list(range(0, order, 1 << length))
    assert len(odd_support) == 8 and min(augmented) >= 1
    axis_count = augmented.copy()
    axis_count[0] -= 1
    assert min(axis_count) >= 0 and sum(axis_count) == dimension
    assert sum(value % 2 for value in axis_count) == 7
    ball = reconstruct_ball(axis_count)
    size = n_value * q_value // 6
    assert n_value * q_value % 6 == 0 and size % order == 0
    assert ball == [size // order] * order
    return {
        "b": b_value,
        "s": s_value,
        "L": length,
        "t": precision,
        "alpha_modulus": 1 << alpha_precision,
        "alpha_residue": alpha,
        "gamma_modulus": three_modulus,
        "gamma_residue": gamma,
        "Y": top,
        "X_by_character_level": x_value,
        "X_distance_to_alpha_v2": distance_valuation,
        "d": dimension,
        "q": q_value,
        "m": size,
        "augmented_count": augmented,
        "axis_count": axis_count,
        "ball_count": ball,
        "fourier_numerator_v2": numerator_valuation,
        "augmented_odd_support": odd_support,
        "uniform": True,
        "this_profile_can_lift_to_next_order": False,
        "complete_cyclic_labeling_claimed": False,
    }


def poly_zero(size: int) -> list[int]:
    return [0] * size


def poly_add(left: list[int], right: list[int]) -> list[int]:
    assert len(left) == len(right)
    return [a_value + b_value for a_value, b_value in zip(left, right)]


def poly_scale(poly: list[int], scalar: int) -> list[int]:
    return [scalar * value for value in poly]


def poly_monomial(size: int, exponent: int, coefficient: int = 1) -> list[int]:
    result = poly_zero(size)
    quotient, residue = divmod(exponent, size)
    result[residue] = coefficient * (-1) ** quotient
    return result


def poly_sum_monomial(size: int, exponents: list[int], coefficient: int = 1) -> list[int]:
    result = poly_zero(size)
    for exponent in exponents:
        result = poly_add(result, poly_monomial(size, exponent, coefficient))
    return result


def negacyclic_product(left: list[int], right: list[int]) -> list[int]:
    assert len(left) == len(right)
    size = len(left)
    result = poly_zero(size)
    for first, a_value in enumerate(left):
        for second, b_value in enumerate(right):
            quotient, residue = divmod(first + second, size)
            result[residue] += a_value * b_value * (-1) ** quotient
    return result


def sigma_three(poly: list[int]) -> list[int]:
    result = poly_zero(len(poly))
    for exponent, coefficient in enumerate(poly):
        result = poly_add(
            result, poly_monomial(len(poly), 3 * exponent, coefficient)
        )
    return result


def obstruction_certificate(
    name: str,
    size: int,
    b_poly: list[int],
    t_poly: list[int],
    witness: list[int],
) -> dict:
    square = negacyclic_product(t_poly, t_poly)
    six_minus_three_b = poly_add(
        poly_monomial(size, 0, 6), poly_scale(b_poly, -3)
    )
    f_at_t = poly_add(
        poly_add(
            negacyclic_product(square, t_poly),
            negacyclic_product(six_minus_three_b, t_poly),
        ),
        poly_scale(sigma_three(t_poly), 2),
    )
    twice_c = poly_add(poly_scale(square, 3), six_minus_three_b)
    assert all(value % 4 == 0 for value in f_at_t)
    assert all(value % 2 == 0 for value in twice_c)
    r_poly = [value // 4 for value in f_at_t]
    c_poly = [value // 2 for value in twice_c]
    columns = []
    for exponent in range(size):
        basis = poly_monomial(size, exponent)
        image = poly_add(
            poly_add(
                negacyclic_product(t_poly, negacyclic_product(basis, basis)),
                negacyclic_product(c_poly, basis),
            ),
            sigma_three(basis),
        )
        column = [value % 2 for value in image]
        assert sum(column[index] for index in witness) % 2 == 0
        columns.append(column)
    assert sum(r_poly[index] for index in witness) % 2 == 1
    return {
        "name": name,
        "negacyclic_basis_size": size,
        "B": b_poly,
        "T0": t_poly,
        "R": r_poly,
        "C": c_poly,
        "linear_map_columns_mod_two": columns,
        "witness_coefficient_indices": witness,
        "witness_annihilates_all_columns": True,
        "witness_rhs_mod_two": 1,
    }


def six_certificates() -> list[dict]:
    result = [
        obstruction_certificate(
            "C8_2i_to_C16",
            8,
            poly_monomial(8, 4, 2),
            poly_sum_monomial(8, [2, 6]),
            [2, 6],
        ),
        obstruction_certificate(
            "C8_2sqrt_minus_2_to_C16",
            8,
            poly_sum_monomial(8, [2, 6], 2),
            poly_sum_monomial(8, [1, 3, 5, 7]),
            [1, 3],
        ),
    ]
    for parity in (0, 1):
        parity_poly = poly_sum_monomial(16, list(range(parity, 16, 2)))
        result.append(
            obstruction_certificate(
                f"C16_2i_to_C32_base_parity_{parity}",
                16,
                poly_monomial(16, 8, 2),
                poly_add(parity_poly, poly_sum_monomial(16, [4, 12])),
                [4, 12],
            )
        )
        result.append(
            obstruction_certificate(
                f"C16_2sqrt_minus_2_to_C32_base_parity_{parity}",
                16,
                poly_sum_monomial(16, [4, 12], 2),
                poly_add(parity_poly, poly_sum_monomial(16, [2, 6, 10, 14])),
                [0, 8] if parity == 0 else [2, 6],
            )
        )
    return result


def main() -> None:
    if not __debug__:
        raise SystemExit("Assertions are required; run this verifier without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.process_time()
    certificates = six_certificates()
    fixtures = [
        tower_fixture(b_value, s_value)
        for b_value, s_value in ((4, 9), (5, 13), (6, 17), (6, 72))
    ]
    assert sum(value * value for value in range(32)) == 10416
    assert v_two(10416) == 4
    elapsed = time.process_time() - started
    assert elapsed < 10
    source = Path(__file__).resolve()
    result = {
        "description": "Six fixed negacyclic coefficient certificates and four prescribed uniform-quotient tower fixtures; no label enumeration or increasing moment-order scan.",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "cpu_seconds": elapsed,
        "main_program_cpu_limit_seconds": 10,
        "complete": True,
        "stop_reason": "completed_fixed_algebra",
        "fixed_polynomial_coefficients_ascending": [8, -3, 1],
        "C32_square_sum": 10416,
        "C32_square_sum_v2": 4,
        "coefficient_obstruction_certificate": certificates,
        "tower_fixture": fixtures,
        "proof_only": [
            "For each fixed b>=4 and s>=4b-7, the CRT construction gives infinitely many positive integer dimensions with a uniform C_(2^b) quotient.",
            "Each constructed augmented profile has eight odd frequencies and cannot lift to the next quotient, even with a new nonzero character.",
            "The complete zero-parent character classification gives an empty or specified four-point odd-support condition for an integral lift.",
            "Uniform C32 counts imply the integer square and nonzero C4 branches; consequently s=11,12 are impossible, while s>=13 has the displayed constructions.",
            "The s=9,10 existence question for arbitrary uniform C32 profiles remains unclassified here.",
        ],
        "collaborator_computation_note": "A collaborating branch reported six successful short fixed-algebra runs without sampled CPU time, plus one cache-initialization failure before Python started. They were not rerun; their CPU sum is not claimed.",
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "output": str(args.output),
        "cpu_seconds": elapsed,
        "source_sha256": result["source_sha256"],
        "certificate_count": len(certificates),
        "fixture_parameters": [[item["b"], item["s"]] for item in fixtures],
        "complete": True,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
