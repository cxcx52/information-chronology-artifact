#!/usr/bin/env python3
"""Independent analytic/integer regression for the manuscript theorem spine.

This verifier does not read the frozen Bellman tables.  It checks the
quadratic interpolation row, the complete local signed-deficit family, Q50
integer arithmetic, the analytic lower-bound integer, the final nonwrap/unit
gates, and the factor-4.72 selector margin.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

import sympy as sp


Q = 2**50 - 675
HALF_Q = Q // 2


class Checks:
    def __init__(self) -> None:
        self.passes = 0
        self.failures = 0

    def check(self, condition: bool, name: str) -> None:
        if condition:
            self.passes += 1
            print(f"PASS {name}")
        else:
            self.failures += 1
            print(f"FAIL {name}")


def is_prime_small(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def v2_power_mod_256(value: int) -> int:
    residue = value % 256
    if residue == 0:
        raise ValueError("zero residue has no finite branch valuation")
    return residue & -residue


def local_branch_deficit(triple: tuple[int, int, int], j: int) -> int | None:
    k, ell = [index for index in range(3) if index != j]
    aj, ak, al = triple[j], triple[k], triple[ell]
    numerator = (ak + al + 128) % 256
    if numerator == 0:
        return None
    return (
        v2_power_mod_256(aj - ak)
        + v2_power_mod_256(aj - al)
        - v2_power_mod_256(numerator)
    )


def symbolic_interpolation(checks: Checks) -> None:
    cs = sp.symbols("c1 c2 c3")
    lambdas = []
    for j in range(3):
        k, ell = [index for index in range(3) if index != j]
        lambdas.append(
            (1 + cs[k] * cs[ell])
            / ((cs[j] - cs[k]) * (cs[j] - cs[ell]))
        )
    for degree, target in enumerate((1, 0, 1)):
        value = sum(lambdas[j] * cs[j] ** degree for j in range(3))
        checks.check(
            sp.cancel(value - target) == 0,
            f"quadratic interpolation identity degree={degree}",
        )


def local_deficits(checks: Checks) -> None:
    maximum = -10**9
    first = None
    first_branch = None
    all_even = True
    all_maxima_nonnegative = True
    triple_count = 0
    for triple in combinations(range(256), 3):
        triple_count += 1
        deficits = [local_branch_deficit(triple, j) for j in range(3)]
        nonzero = [value for value in deficits if value is not None]
        local_maximum = max(0, *nonzero)
        all_even &= all(value % 2 == 0 for value in nonzero)
        all_maxima_nonnegative &= local_maximum >= 0
        if local_maximum > maximum:
            maximum = local_maximum
            first = triple
            first_branch = deficits.index(local_maximum)

    checks.check(triple_count == comb(256, 3), "complete unordered triple count")
    checks.check(maximum == 190, "maximum local signed deficit is 190")
    checks.check(first == (1, 65, 129), "first attaining triple is (1,65,129)")
    checks.check(first_branch == 0, "first attaining branch is branch 0")
    checks.check(all_even, "every nonzero local deficit is even")
    checks.check(all_maxima_nonnegative, "every local signed maximum is nonnegative")
    checks.check(
        local_branch_deficit((1, 65, 129), 0) == 64 + 128 - 2 == 190,
        "attaining branch decomposes as 64+128-2",
    )
    checks.check(3 * maximum == 570, "depth-three universal exponent is 570")


def q50_arithmetic(checks: Checks) -> None:
    factors = {2: 2, 3: 1, 7: 1, 53: 1, 71: 1, 33757: 1, 105517: 1}
    product = 1
    for prime, exponent in factors.items():
        checks.check(is_prime_small(prime), f"q-1 factor {prime} is prime")
        product *= prime**exponent
    checks.check(product == Q - 1, "complete factorization of q-1")
    checks.check(pow(2, Q - 1, Q) == 1, "Lucas base condition")
    checks.check(
        all(gcd(pow(2, (Q - 1) // p, Q) - 1, Q) == 1 for p in factors),
        "Lucas prime-factor conditions",
    )
    order = 1
    while pow(Q, order, 256) != 1:
        order *= 2
    checks.check(Q % 256 == 93, "q residue modulo 256 is 93")
    checks.check(order == 64, "ord_256(q)=64")
    checks.check(HALF_Q == 562_949_953_420_974, "centered half-modulus threshold")

    all_ones = 2**50 - 1
    weight_49_example = all_ones - 2**10
    checks.check(all_ones > Q, "weight-50 representative lies above q")
    checks.check(weight_49_example < Q, "weight-49 representative lies below q")
    checks.check(weight_49_example.bit_count() == 49, "weight-49 cap is attained")
    checks.check(2 * 49 == 98, "honest-reference cap 49 -> 98")
    checks.check(8 * 98 == 784, "leaf cap 98 -> 784")


def threshold_arithmetic(checks: Checks) -> None:
    rational_lower = Fraction(16 * 802_816**3, 121**3)
    integer_lower = rational_lower.numerator // rational_lower.denominator + 1
    checks.check(
        integer_lower == 4_673_173_762_438,
        "analytic row lower bound rounds to manuscript integer",
    )
    subtraction_lower = 784 * integer_lower
    checks.check(
        subtraction_lower == 3_663_768_229_751_392,
        "analytic subtraction lower bound",
    )
    checks.check(subtraction_lower > Q, "prechallenge lower bound exceeds q")
    checks.check(
        119_161_301_258_530 < HALF_Q,
        "post-realization cost is below floor(q/2)",
    )
    checks.check(7_083_363**2 < Q, "certified tag norm is below sqrt(q)")

    selector = Fraction(472, 100)
    checks.check(
        selector * Fraction("0.211672992482550") < 1,
        "factor-4.72 cost gate",
    )
    checks.check(
        selector * Fraction("0.211100640275647") < 1,
        "factor-4.72 unit gate",
    )


def main() -> int:
    checks = Checks()
    symbolic_interpolation(checks)
    local_deficits(checks)
    q50_arithmetic(checks)
    threshold_arithmetic(checks)
    print(f"SUMMARY passes={checks.passes} failures={checks.failures}")
    return 0 if checks.failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
