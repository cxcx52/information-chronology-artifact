"""Exact arithmetic ledger for the common-ideal embedding lower bound.

The proof itself is symbolic.  This script verifies the finite witness-cover
map and every integer/rational comparison used by P28.  It uses no floating
point arithmetic.
"""

from fractions import Fraction


CHALLENGE_ORDER = 256
RING_DEGREE = 128
IDEAL_EXPONENT = 190
GLOBAL_IDEAL_EXPONENT = 3 * IDEAL_EXPONENT
LEAF_CAP = 784
Q = 2**50 - 675


def canonical_symmetric_exponent(exponent: int) -> int:
    """Return d in {1,3,...,127} for the unordered pair {d,-d}."""

    exponent %= CHALLENGE_ORDER
    return min(exponent, CHALLENGE_ORDER - exponent)


def main() -> None:
    odd_embeddings = list(range(1, CHALLENGE_ORDER, 2))
    witnesses: set[int] = set()
    for embedding in odd_embeddings:
        inverse = pow(embedding, -1, CHALLENGE_ORDER)
        witness = canonical_symmetric_exponent(inverse)
        if witness not in range(1, 128, 2):
            raise AssertionError((embedding, inverse, witness))
        if (embedding * witness) % CHALLENGE_ORDER not in (1, 255):
            raise AssertionError((embedding, witness))
        witnesses.add(witness)

    if witnesses != set(range(1, 128, 2)):
        raise AssertionError(sorted(witnesses))

    # zeta=exp(2*pi*i/256).  Since sin(x)<x and pi<22/7,
    # 4/|1-zeta|^2 = 1/sin(pi/256)^2 > (896/11)^2.
    lagrange_sum_lower = Fraction(802_816, 121)

    # |N(alpha)|>=2^190 over 128 embeddings gives
    # max_sigma |sigma(alpha)| >= 2^(190/128) > 2.  The rational lower bound
    # below deliberately uses only the weaker strict inequality >2.
    path_lower = (2 * lagrange_sum_lower) ** 3
    integer_path_lower = path_lower.numerator // path_lower.denominator + 1
    q_half_path_threshold = Fraction(Q, 2 * LEAF_CAP)
    extraction_lower = LEAF_CAP * integer_path_lower

    # A challenge-independent scalar for a flattened universal 27-point
    # identity must clear the tensor cube of a valuation-190 local row, hence
    # belongs to (1-X)^570.  Its largest embedding is >16, giving this
    # independent global-linear lower bound.
    global_path_lower = 16 * lagrange_sum_lower**3
    global_integer_path_lower = (
        global_path_lower.numerator // global_path_lower.denominator + 1
    )
    global_extraction_lower = LEAF_CAP * global_integer_path_lower

    if not path_lower > q_half_path_threshold:
        raise AssertionError((path_lower, q_half_path_threshold))
    if not extraction_lower > Q:
        raise AssertionError((extraction_lower, Q))
    if not global_extraction_lower > Q:
        raise AssertionError((global_extraction_lower, Q))

    print(f"embedding_count={len(odd_embeddings)}")
    print(f"symmetric_witness_triple_count={len(witnesses)}")
    print(f"witness_exponents={sorted(witnesses)}")
    print(f"ideal_norm_divisor=2^{IDEAL_EXPONENT}")
    print(f"embedding_geometric_mean_exponent={IDEAL_EXPONENT}/{RING_DEGREE}")
    print(f"lagrange_abs_sum_strict_lower={lagrange_sum_lower}")
    print(f"depth3_path_strict_lower={path_lower}")
    print(f"depth3_path_integer_lower={integer_path_lower}")
    print(f"q_half_path_threshold={q_half_path_threshold}")
    print(f"leaf_cap={LEAF_CAP}")
    print(f"depth3_extraction_integer_lower={extraction_lower}")
    print(f"q={Q}")
    print(f"floor_q_half={Q // 2}")
    print(f"extraction_lower_exceeds_q={extraction_lower > Q}")
    print(f"global_scalar_ideal_exponent={GLOBAL_IDEAL_EXPONENT}")
    print(f"global_embedding_geometric_mean_exponent={GLOBAL_IDEAL_EXPONENT}/{RING_DEGREE}")
    print(f"global_depth3_path_strict_lower={global_path_lower}")
    print(f"global_depth3_path_integer_lower={global_integer_path_lower}")
    print(f"global_depth3_extraction_integer_lower={global_extraction_lower}")
    print(f"global_extraction_lower_exceeds_q={global_extraction_lower > Q}")


if __name__ == "__main__":
    main()
