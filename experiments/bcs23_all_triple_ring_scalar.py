"""Exact all-triple denominator-ideal and uniform ring-scalar audit.

The fixed ring is Z[X]/(X^128+1), and challenges are the 256 signed
monomials X^a.  For every unordered triple, this script computes the
(1-X)-adic exponent of its fractional LF interpolation denominator ideal.
It also evaluates the fixed, challenge-independent clearing scalar

    alpha = 2(1-X^64)

whose valuation is 192, and exhaustively records the resulting exact local
coefficient-infinity operator norm.  All polynomial arithmetic is integral.
"""

from __future__ import annotations

import argparse
import collections
import itertools
import math
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import bcs23_depth_three_path_operator as path_audit
import bcs23_fixed_depth_operator_exact as local


MODULUS_EXPONENT = 256
UNIFORM_SCALAR_VALUATION = 192
EXTRA_SHIFT_CANDIDATES = (0, 2, 4, 8, 16, 32)


def exact_ideal_generator() -> np.ndarray:
    """A sparse representative of valuation exactly 190.

    It is 2*(1-X^32)*(1-X^16)*(1-X^8)*(1-X^4)*(1-X^2).
    """

    out = np.zeros(local.N0, dtype=np.int64)
    out[0] = 2
    for shift in (32, 16, 8, 4, 2):
        out = out - local.signed_shift(out, shift)
    return out


def weights_from_scalar(
    triple: tuple[int, int, int], scalar: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return scalar*lambda using the P22 representation 4*lambda."""

    out: list[np.ndarray] = []
    for weight in path_audit.local_weights(triple):
        numerator = local.negacyclic_multiply(scalar, weight)
        if np.any(numerator % 4):
            raise AssertionError((triple, "nonintegral scalar clearing"))
        out.append(numerator // 4)
    return tuple(out)  # type: ignore[return-value]


def two_adic_power(residue: int) -> int:
    """Return 2^v2(residue) for a nonzero residue modulo 256."""

    residue %= MODULUS_EXPONENT
    if residue == 0:
        raise ValueError("zero residue has no finite challenge-difference valuation")
    return residue & -residue


def difference_valuation(left: int, right: int) -> int:
    """The (1-X)-adic valuation of X^left-X^right."""

    return two_adic_power(left - right)


def numerator_valuation(left: int, right: int) -> int | None:
    """The valuation of 1+X^(left+right), or None when it is zero."""

    shifted = (left + right + 128) % MODULUS_EXPONENT
    if shifted == 0:
        return None
    return two_adic_power(shifted)


def denominator_ideal_exponent(
    triple: tuple[int, int, int],
) -> tuple[int, tuple[int | None, int | None, int | None]]:
    """Return e with I_lambda=(1-X)^e R and its three branch constraints."""

    a, b, c = triple
    constraints: list[int | None] = []
    for j, k, ell in ((a, b, c), (b, a, c), (c, a, b)):
        numerator = numerator_valuation(k, ell)
        if numerator is None:
            # The corresponding target Lagrange weight is identically zero.
            constraints.append(None)
            continue
        constraints.append(
            max(
                0,
                difference_valuation(j, k)
                + difference_valuation(j, ell)
                - numerator,
            )
        )
    exponent = max((value for value in constraints if value is not None), default=0)
    return exponent, tuple(constraints)  # type: ignore[return-value]


def uniform_ring_weights(
    triple: tuple[int, int, int],
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Weights alpha*lambda for alpha=2(1-X^64).

    The existing integral P22 weights are 4*lambda.  Consequently the new
    weights are ((1-X^64)/2)*t.  The ideal-exponent theorem predicts exact
    divisibility by two for every admissible triple; the assertion checks it
    coefficientwise.
    """

    out: list[np.ndarray] = []
    for weight in path_audit.local_weights(triple):
        numerator = weight - local.signed_shift(weight, 64)
        if np.any(numerator % 2):
            raise AssertionError((triple, "nonintegral uniform ring weight"))
        out.append(numerator // 2)
    return tuple(out)  # type: ignore[return-value]


def enumerate_for_a(
    a_values: list[int],
) -> tuple[
    int,
    list[tuple[tuple[int, int, int], tuple[int | None, int | None, int | None]]],
    collections.Counter[int],
    int,
    list[tuple[int, int, int]],
    collections.Counter[int],
    int,
    dict[int, tuple[int, list[tuple[int, int, int]]]],
    tuple[int, list[tuple[int, int, int]]],
]:
    max_exponent = -1
    max_exponent_triples = []
    exponent_histogram: collections.Counter[int] = collections.Counter()
    max_score = -1
    max_score_triples = []
    score_histogram: collections.Counter[int] = collections.Counter()
    shifted_maxima = {
        shift: (-1, []) for shift in EXTRA_SHIFT_CANDIDATES
    }
    generator = exact_ideal_generator()
    generator_maximum = (-1, [])
    count = 0
    for a in a_values:
        for b in range(a + 1, MODULUS_EXPONENT - 1):
            for c in range(b + 1, MODULUS_EXPONENT):
                triple = (a, b, c)
                exponent, constraints = denominator_ideal_exponent(triple)
                exponent_histogram[exponent] += 1
                if exponent > max_exponent:
                    max_exponent = exponent
                    max_exponent_triples = [(triple, constraints)]
                elif exponent == max_exponent:
                    max_exponent_triples.append((triple, constraints))

                base_weights = uniform_ring_weights(triple)
                score = sum(int(np.abs(weight).sum()) for weight in base_weights)
                score_histogram[score] += 1
                if score > max_score:
                    max_score = score
                    max_score_triples = [triple]
                elif score == max_score:
                    max_score_triples.append(triple)
                for shift in EXTRA_SHIFT_CANDIDATES:
                    shifted_weights = (
                        base_weights
                        if shift == 0
                        else tuple(
                            weight - local.signed_shift(weight, shift)
                            for weight in base_weights
                        )
                    )
                    shifted_score = sum(
                        int(np.abs(weight).sum()) for weight in shifted_weights
                    )
                    previous_score, previous_triples = shifted_maxima[shift]
                    if shifted_score > previous_score:
                        shifted_maxima[shift] = (shifted_score, [triple])
                    elif shifted_score == previous_score:
                        previous_triples.append(triple)
                generator_weights = weights_from_scalar(triple, generator)
                generator_score = sum(
                    int(np.abs(weight).sum()) for weight in generator_weights
                )
                previous_score, previous_triples = generator_maximum
                if generator_score > previous_score:
                    generator_maximum = (generator_score, [triple])
                elif generator_score == previous_score:
                    previous_triples.append(triple)
                count += 1
    return (
        max_exponent,
        max_exponent_triples,
        exponent_histogram,
        max_score,
        max_score_triples,
        score_histogram,
        count,
        shifted_maxima,
        generator_maximum,
    )


def split(values: list[int], count: int) -> list[list[int]]:
    return [values[index::count] for index in range(count) if values[index::count]]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=min(16, os.cpu_count() or 1))
    args = parser.parse_args()

    local.init_worker()
    a_values = list(range(MODULUS_EXPONENT - 2))
    work = split(a_values, max(1, args.workers))
    if args.workers == 1:
        results = [enumerate_for_a(work[0])]
    else:
        with ProcessPoolExecutor(
            max_workers=args.workers, initializer=local.init_worker
        ) as executor:
            results = list(executor.map(enumerate_for_a, work))

    count = sum(result[6] for result in results)
    expected = math.comb(MODULUS_EXPONENT, 3)
    if count != expected:
        raise AssertionError((count, expected))

    maximum_exponent = max(result[0] for result in results)
    maximum_exponent_triples = sorted(
        item
        for result in results
        if result[0] == maximum_exponent
        for item in result[1]
    )
    exponent_histogram: collections.Counter[int] = collections.Counter()
    for result in results:
        exponent_histogram.update(result[2])

    maximum_score = max(result[3] for result in results)
    maximum_score_triples = sorted(
        triple
        for result in results
        if result[3] == maximum_score
        for triple in result[4]
    )
    score_histogram: collections.Counter[int] = collections.Counter()
    for result in results:
        score_histogram.update(result[5])

    shifted_maxima: dict[int, tuple[int, list[tuple[int, int, int]]]] = {}
    for shift in EXTRA_SHIFT_CANDIDATES:
        maximum = max(result[7][shift][0] for result in results)
        triples = sorted(
            triple
            for result in results
            if result[7][shift][0] == maximum
            for triple in result[7][shift][1]
        )
        shifted_maxima[shift] = (maximum, triples)

    generator_maximum = max(result[8][0] for result in results)
    generator_maximizers = sorted(
        triple
        for result in results
        if result[8][0] == generator_maximum
        for triple in result[8][1]
    )

    if maximum_exponent != 190:
        raise AssertionError(maximum_exponent)
    if UNIFORM_SCALAR_VALUATION < maximum_exponent:
        raise AssertionError((UNIFORM_SCALAR_VALUATION, maximum_exponent))
    if maximum_score != 24_576:
        raise AssertionError(maximum_score)

    print(f"triples_enumerated={count}")
    print(f"maximum_denominator_ideal_exponent={maximum_exponent}")
    print(f"maximum_denominator_ideal_triple_count={len(maximum_exponent_triples)}")
    print(f"first_maximum_denominator_ideal_triples={maximum_exponent_triples[:16]}")
    print(f"last_maximum_denominator_ideal_triples={maximum_exponent_triples[-16:]}")
    print(f"denominator_ideal_exponent_histogram={sorted(exponent_histogram.items())}")
    print("uniform_scalar=2(1-X^64)")
    print(f"uniform_scalar_valuation={UNIFORM_SCALAR_VALUATION}")
    print("uniform_scalar_coefficient_l1=4")
    print(f"uniform_ring_local_operator_maximum={maximum_score}")
    print(f"uniform_ring_local_maximizer_count={len(maximum_score_triples)}")
    print(f"first_uniform_ring_local_maximizers={maximum_score_triples[:16]}")
    print(f"last_uniform_ring_local_maximizers={maximum_score_triples[-16:]}")
    print(f"uniform_ring_score_distinct_values={len(score_histogram)}")
    print(f"uniform_ring_score_top_values={sorted(score_histogram.items(), reverse=True)[:16]}")
    for shift in EXTRA_SHIFT_CANDIDATES:
        score, triples = shifted_maxima[shift]
        factors = "2(1-X^64)" if shift == 0 else f"2(1-X^64)(1-X^{shift})"
        print(f"candidate_scalar_shift_{shift}={factors}")
        print(f"candidate_shift_{shift}_local_operator_maximum={score}")
        print(f"candidate_shift_{shift}_local_maximizer_count={len(triples)}")
        print(f"candidate_shift_{shift}_first_local_maximizers={triples[:16]}")
        witness = triples[0]
        base = uniform_ring_weights(witness)
        candidate_weights = (
            base
            if shift == 0
            else tuple(
                weight - local.signed_shift(weight, shift) for weight in base
            )
        )
        repeated_scores = [
            path_audit.path_score(candidate_weights, depth) for depth in (1, 2, 3)
        ]
        print(f"candidate_shift_{shift}_repeated_maximizer={witness}")
        print(f"candidate_shift_{shift}_repeated_path_scores={repeated_scores}")
        print(
            f"candidate_shift_{shift}_repeated_depth3_beta="
            f"{784 * repeated_scores[2]}"
        )

    generator = exact_ideal_generator()
    generator_l1 = int(np.abs(generator).sum())
    generator_linf = int(np.abs(generator).max())
    if generator_l1 != 64 or generator_linf != 2:
        raise AssertionError((generator_l1, generator_linf))
    print("exact_ideal_generator=2(1-X^32)(1-X^16)(1-X^8)(1-X^4)(1-X^2)")
    print("exact_ideal_generator_valuation=190")
    print(f"exact_ideal_generator_l1={generator_l1}")
    print(f"exact_ideal_generator_linf={generator_linf}")
    print(f"exact_ideal_generator_local_operator_maximum={generator_maximum}")
    print(f"exact_ideal_generator_local_maximizer_count={len(generator_maximizers)}")
    print(f"exact_ideal_generator_first_local_maximizers={generator_maximizers[:16]}")
    generator_witness = generator_maximizers[0]
    generator_witness_weights = weights_from_scalar(generator_witness, generator)
    generator_repeated_scores = [
        path_audit.path_score(generator_witness_weights, depth)
        for depth in (1, 2, 3)
    ]
    print(f"exact_ideal_generator_repeated_maximizer={generator_witness}")
    print(f"exact_ideal_generator_repeated_path_scores={generator_repeated_scores}")
    print(
        "exact_ideal_generator_repeated_depth3_beta="
        f"{784 * generator_repeated_scores[2]}"
    )

    homogeneous_generator_weights = weights_from_scalar((0, 1, 255), generator)
    homogeneous_generator_scores = [
        path_audit.path_score(homogeneous_generator_weights, depth)
        for depth in (1, 2, 3)
    ]
    expected_homogeneous_generator_scores = [512, 161_280, 52_002_816]
    if homogeneous_generator_scores != expected_homogeneous_generator_scores:
        raise AssertionError(homogeneous_generator_scores)
    print(
        "exact_ideal_generator_homogeneous_path_scores="
        f"{homogeneous_generator_scores}"
    )
    print(
        "exact_ideal_generator_homogeneous_depth3_beta="
        f"{784 * homogeneous_generator_scores[2]}"
    )

    witness_triple = (0, 1, 255)
    witness_weights = uniform_ring_weights(witness_triple)
    witness_scores = [
        path_audit.path_score(witness_weights, depth) for depth in (1, 2, 3)
    ]
    expected_witness_scores = [24_576, 447_414_272, 8_439_601_823_744]
    if witness_scores != expected_witness_scores:
        raise AssertionError(witness_scores)
    print(f"homogeneous_witness_triple={witness_triple}")
    print(f"homogeneous_uniform_ring_path_scores={witness_scores}")

    cap_depth_three = 784
    beta_depth_three_witness = cap_depth_three * witness_scores[2]
    if beta_depth_three_witness != 6_616_647_829_815_296:
        raise AssertionError(beta_depth_three_witness)
    print(f"depth3_homogeneous_uniform_ring_beta={beta_depth_three_witness}")
    print(f"depth3_homogeneous_uniform_ring_beta_above_q={beta_depth_three_witness > local.Q}")

    alpha = np.zeros(local.N0, dtype=np.int64)
    alpha[0] = 2
    alpha[64] = -2
    alpha_cubed = local.negacyclic_multiply(local.negacyclic_multiply(alpha, alpha), alpha)
    alpha_cubed_l1 = int(np.abs(alpha_cubed).sum())
    if alpha_cubed_l1 != 32:
        raise AssertionError(alpha_cubed_l1)
    honest_unrelaxed_bound = 98
    scaled_honest_bound = alpha_cubed_l1 * honest_unrelaxed_bound
    subtraction_bound = beta_depth_three_witness + scaled_honest_bound
    if scaled_honest_bound != 3_136:
        raise AssertionError(scaled_honest_bound)
    if subtraction_bound != 6_616_647_829_818_432:
        raise AssertionError(subtraction_bound)
    print(f"uniform_scalar_cubed_l1={alpha_cubed_l1}")
    print(f"uniform_ring_scaled_honest_bound={scaled_honest_bound}")
    print(f"uniform_ring_subtraction_bound={subtraction_bound}")


if __name__ == "__main__":
    main()
