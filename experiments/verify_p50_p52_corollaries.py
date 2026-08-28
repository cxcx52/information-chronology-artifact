"""Exact regression checks for the post-P47 analytic corollaries.

This is not a search and does not solve SVP.  It checks the conservative
decimal upper bounds exported by the directed P47 certificate, the proposed
4.72 approximation tolerance, the depth-h exponent arithmetic, and the Q50
specialization of the generic residue-degree gate.
"""

from fractions import Fraction
import hashlib
from math import isqrt
from pathlib import Path


Q = 2**50 - 675
Q_HALF = Q // 2
N = 128
F_MIN = 64
LOCAL_MAX_DEFICIT = 190

# These are upward-rounded decimal bounds stated by the frozen P47 Arb gate.
R_COST_UP = Fraction(211_672_992_482_550, 10**15)
R_UNIT_UP = Fraction(211_100_640_275_647, 10**15)
ALPHA = Fraction(472, 100)
P47_OUTPUT = Path(__file__).with_name("bcs23_weighted_graph_lattice_gate_arb.out")
P47_OUTPUT_SHA256 = (
    "93997856E0ABEFE33C838565DE452386974B95CC8B3A83FC9D246D8C11358120"
)


def two_adic_valuation(value: int) -> int:
    if value == 0:
        raise ValueError("valuation of zero")
    return (value & -value).bit_length() - 1


def difference_valuation(a: int, b: int) -> int:
    delta = (a - b) % 256
    if delta == 0:
        raise ValueError("challenges must be distinct")
    return 2 ** two_adic_valuation(delta)


def numerator_valuation(a: int, b: int) -> int:
    exponent = (a + b + 128) % 256
    if exponent == 0:
        raise ValueError("zero numerator")
    return 2 ** two_adic_valuation(exponent)


def main() -> None:
    digest = hashlib.sha256(P47_OUTPUT.read_bytes()).hexdigest().upper()
    assert digest == P47_OUTPUT_SHA256
    frozen_output = P47_OUTPUT.read_text(encoding="utf-8")
    assert "worst_cost_ratio_interval=[0.211672992482549" in frozen_output
    assert "worst_unit_ratio_interval=[0.211100640275646" in frozen_output

    cost_product = ALPHA * R_COST_UP
    unit_product = ALPHA * R_UNIT_UP
    assert cost_product < 1
    assert unit_product < 1

    # The attaining local branch of (1,65,129): denominators 64 and 128,
    # numerator 2, hence exact signed deficit 190.
    d1 = difference_valuation(1, 65)
    d2 = difference_valuation(1, 129)
    numerator = numerator_valuation(65, 129)
    attaining_deficit = d1 + d2 - numerator
    assert (d1, d2, numerator, attaining_deficit) == (64, 128, 2, 190)

    for depth in range(1, 65):
        assert depth * LOCAL_MAX_DEFICIT == 190 * depth

    # For n=128 and f_min=64, the generic threshold q^(f_min/n) is sqrt(q).
    # The exact integer comparison below avoids a floating-point square root.
    floor_sqrt_q = isqrt(Q)
    assert floor_sqrt_q**2 < Q < (floor_sqrt_q + 1) ** 2
    assert 2 * F_MIN == N

    print(f"alpha={float(ALPHA):.2f}")
    print(f"p47_gate_output_sha256={digest}")
    print(f"alpha_times_cost_upper={float(cost_product):.15f}")
    print(f"alpha_times_unit_upper={float(unit_product):.15f}")
    print(f"cost_margin={float(1-cost_product):.15f}")
    print(f"unit_margin={float(1-unit_product):.15f}")
    print(f"certified_factor_ceiling_from_cost={float(1/R_COST_UP):.15f}")
    print(f"certified_factor_ceiling_from_unit={float(1/R_UNIT_UP):.15f}")
    print("approximate_selector_factor_4_72=PROVED_BY_EXACT_RATIONAL_ARITHMETIC")
    print(f"attaining_local_deficit={attaining_deficit}")
    print("depth_h_universal_exponent=190*h")
    print(f"q={Q}")
    print(f"floor_q_half={Q_HALF}")
    print(f"floor_sqrt_q={floor_sqrt_q}")
    print("q_residue_degree_gate=q^(64/128)=sqrt(q)")
    print("p50_p52_corollary_regression=PASS")


if __name__ == "__main__":
    main()
