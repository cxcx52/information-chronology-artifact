"""Elementary certificate for the fixed Q50 prime and its 256-order.

This verifier intentionally uses only Python integer arithmetic. It checks a
complete factorization of q-1, proves every listed factor prime by trial
division, and applies Lucas's primality criterion with base 2. It then
computes the multiplicative order of q modulo 256 directly.
"""

from math import gcd, isqrt


Q = 2**50 - 675
FACTORS = {2: 2, 3: 1, 7: 1, 53: 1, 71: 1, 33_757: 1, 105_517: 1}
LUCAS_BASE = 2


def trial_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def main() -> None:
    reconstructed = 1
    for prime, exponent in FACTORS.items():
        if not trial_prime(prime):
            raise AssertionError(f"nonprime factor: {prime}")
        reconstructed *= prime**exponent
    if reconstructed != Q - 1:
        raise AssertionError("factorization of q-1 does not reconstruct")

    if pow(LUCAS_BASE, Q - 1, Q) != 1:
        raise AssertionError("Lucas Fermat congruence failed")
    gcds = {}
    for prime in FACTORS:
        value = gcd(pow(LUCAS_BASE, (Q - 1) // prime, Q) - 1, Q)
        gcds[prime] = value
        if value != 1:
            raise AssertionError((prime, value))

    residue = Q % 256
    value = 1
    order = None
    for candidate in range(1, 129):
        value = value * residue % 256
        if value == 1:
            order = candidate
            break
    if order != 64:
        raise AssertionError(order)

    print(f"q={Q}")
    print(f"q_minus_one_factorization={FACTORS}")
    print(f"lucas_base={LUCAS_BASE}")
    print(f"lucas_gcds={gcds}")
    print("q_is_prime=PROVED_BY_LUCAS_CERTIFICATE")
    print(f"q_mod_256={residue}")
    print(f"ord_256_q={order}")


if __name__ == "__main__":
    main()
