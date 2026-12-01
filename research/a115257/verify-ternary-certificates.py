#!/usr/bin/env python3
"""Verify the integer certificates for irreducibility of P_(3**t)."""

from math import gcd, isqrt


EVEN_EXPONENTS = (2, 4, 6, 16, 30, 54, 60, 132, 320, 696, 782, 822, 1252, 1454)
ODD_FACTOR_CERTIFICATES = {
    1: {2: 2},
    3: {2: 2, 13: 1},
    7: {2: 2, 1093: 1},
    23: {2: 2, 47: 1, 1001523179: 1},
    27: {2: 2, 13: 1, 109: 1, 433: 1, 757: 1, 8209: 1},
    35: {2: 2, 11: 2, 71: 1, 1093: 1, 2664097031: 1},
}


def is_prime_by_trial_division(value):
    if value < 2:
        return False
    return all(value % divisor for divisor in range(2, isqrt(value) + 1))


def verify_even(exponent):
    degree = 3**exponent
    modulus = 2 * degree + 1
    assert pow(3, modulus - 1, modulus) == 1
    assert gcd(pow(3, (modulus - 1) // 3, modulus) - 1, modulus) == 1
    assert (degree + 1)**2 > modulus


def verify_odd(exponent, factorization):
    modulus = 2 * 3**exponent - 1
    product = 1
    assert pow(3, modulus - 1, modulus) == 1
    for prime, multiplicity in factorization.items():
        assert is_prime_by_trial_division(prime)
        product *= prime**multiplicity
        assert gcd(pow(3, (modulus - 1) // prime, modulus) - 1, modulus) == 1
    assert product == modulus - 1


def verify_padding(exponent, block_size, suffix, two_power):
    base_degree = 3**exponent
    assert exponent in EVEN_EXPONENTS
    assert (block_size - 1) // 2 <= suffix < block_size
    assert block_size + suffix == 2**two_power
    assert base_degree % (2**two_power) == 1
    return block_size * base_degree + suffix


def main():
    for exponent in EVEN_EXPONENTS:
        verify_even(exponent)
    for exponent, factorization in ODD_FACTOR_CERTIFICATES.items():
        verify_odd(exponent, factorization)
    print(f"Verified {len(EVEN_EXPONENTS)} even and {len(ODD_FACTOR_CERTIFICATES)} odd exponents.")
    print(f"Largest certified ternary degree is 3^{max(EVEN_EXPONENTS)}.")
    unweighted = [verify_padding(t, 3, 1, 2) for t in EVEN_EXPONENTS]
    both = [verify_padding(t, 9, 7, 4) for t in (4, 16, 60, 132, 320, 696, 1252)]
    both.append(verify_padding(320, 81, 47, 7))
    assert len(set(unweighted)) == len(unweighted) and len(set(both)) == len(both)
    assert max(both) == 3**1254 + 7
    print(f"Verified padding for {len(unweighted)} unweighted degrees and {len(both)} degrees for both families.")


if __name__ == "__main__":
    main()
