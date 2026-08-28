"""Arb verifier for the weighted graph-lattice Q50 gates.

The input moments are upward Q40 bounds emitted by the exact fixed-point DP.
For the fixed integer graph weight x=365, this script verifies uniformly over
all reachable exact depth-three deficits:

  1. the Minkowski graph vector has complete cost below floor(q/2); and
  2. its gamma block has l2 norm below sqrt(q).

The second inequality, together with ord_256(q)=64, forces gamma modulo q to
be a unit.  This is an existence certificate, not an efficient SVP/tag
algorithm.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import sympy as sp
from flint import arb, ctx


ctx.prec = 256
N = 128
Q = 2**50 - 675
Q_HALF = Q // 2
B = 784
B_HON = 98
SCALE = 1 << 40
GRAPH_WEIGHT = 365
STATE_PATH = Path(__file__).with_name("bcs23_rho13_q40_states.tsv")
EXPECTED_STATE_SHA256 = "C018BF5188C9D699DDC2C37C22507DF2504B5CC785031D94E07C877EBFABF636"
TRIG_PATH = Path(__file__).with_name("bcs23_trig_q40_bounds.bin")
EXPECTED_TRIG_SHA256 = "37A694EB4317A9384622FC76704A7E1F3215A36BC1A6F6CD5DF7BC6392EA6F10"
LOCAL_PATH = Path(__file__).with_name("bcs23_local_q40_profiles.tsv")
EXPECTED_LOCAL_SHA256 = "0C9DCCC643E570AA05DFBC8AAEF91894F9B31A83550E794229B63006435C6754"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def multiplicative_order_mod_256() -> int:
    residue = Q % 256
    value = 1
    for order in range(1, 129):
        value = value * residue % 256
        if value == 1:
            return order
    raise AssertionError("order not found")


def states() -> list[tuple[int, int]]:
    output = []
    for line in STATE_PATH.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("exponent"):
            continue
        exponent, fixed = line.split("\t")
        output.append((int(exponent), int(fixed)))
    return output


def main() -> None:
    if digest(STATE_PATH) != EXPECTED_STATE_SHA256:
        raise AssertionError("state-certificate hash mismatch")
    if digest(TRIG_PATH) != EXPECTED_TRIG_SHA256:
        raise AssertionError("trig-certificate hash mismatch")
    if digest(LOCAL_PATH) != EXPECTED_LOCAL_SHA256:
        raise AssertionError("local-profile-certificate hash mismatch")
    if not sp.isprime(Q):
        raise AssertionError("Q50 modulus is not prime")
    order = multiplicative_order_mod_256()
    if order != 64:
        raise AssertionError(order)

    volume = arb.pi() ** 64 / arb(64).fac()
    c128 = arb(2) * (-(volume.log()) / 128).exp()
    x = arb(GRAPH_WEIGHT)
    x_quarter = x.sqrt().sqrt()
    coefficient = arb(N).sqrt() * (
        (arb(B_HON) / x) ** 2 + arb(27 * B * B)
    ).sqrt()

    worst_cost: tuple[arb, int, arb] | None = None
    worst_unit: tuple[arb, int, arb] | None = None
    for exponent, fixed in states():
        moment = arb(fixed) / SCALE
        covolume_root_upper = (
            (arb(2).log() * exponent / 128).exp()
            * (x_quarter + moment) ** 4
        )
        cost_ratio = c128 * coefficient * covolume_root_upper / Q_HALF
        unit_ratio = c128 * covolume_root_upper / (x * arb(Q).sqrt())
        if worst_cost is None or cost_ratio > worst_cost[0]:
            worst_cost = (cost_ratio, exponent, covolume_root_upper)
        if worst_unit is None or unit_ratio > worst_unit[0]:
            worst_unit = (unit_ratio, exponent, covolume_root_upper)

    assert worst_cost is not None and worst_unit is not None
    if not (worst_cost[0] < 1 and worst_unit[0] < 1):
        raise AssertionError((worst_cost, worst_unit))

    print(f"q={Q}")
    print(f"floor_q_half={Q_HALF}")
    print("q_is_prime=PROVED_BY_DETERMINISTIC_INTEGER_TEST")
    print(f"ord_256_q={order}")
    print("cyclotomic_prime_degrees=64,64")
    print(f"graph_weight_x={GRAPH_WEIGHT}")
    print(f"minkowski_c128_interval={c128}")
    print(f"reachable_exact_deficit_states={len(states())}")
    print(f"worst_cost_ratio_interval={worst_cost[0]}")
    print(f"worst_cost_exponent={worst_cost[1]}")
    print(f"worst_cost_upper_interval={worst_cost[0] * Q_HALF}")
    print(f"worst_unit_ratio_interval={worst_unit[0]}")
    print(f"worst_unit_exponent={worst_unit[1]}")
    print(
        "worst_gamma_l2_upper_interval="
        f"{c128 * worst_unit[2] / x}"
    )
    print(f"sqrt_q_interval={arb(Q).sqrt()}")
    print(f"state_certificate_sha256={digest(STATE_PATH)}")
    print(f"trig_certificate_sha256={digest(TRIG_PATH)}")
    print(f"local_profile_certificate_sha256={digest(LOCAL_PATH)}")
    print("complete_cost_below_q_half=PROVED_BY_ARB")
    print("gamma_l2_below_sqrt_q=PROVED_BY_ARB")
    print("gamma_mod_q_unit=PROVED_BY_NORM_DIVISIBILITY")
    print("fully_heterogeneous_short_unit_tag_existence=PROVED")
    print("efficient_tag_algorithm=OPEN")


if __name__ == "__main__":
    main()
