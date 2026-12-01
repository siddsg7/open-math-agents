#!/usr/bin/env python3
"""Check local counts and the gcd inequality used for five polygonal orders."""
from collections import Counter
from math import gcd, prod


def count_residues(m, modulus):
    total = {0: 1}
    for a in range(m - 1, m + 4):
        one_form = Counter((a*x*x + (2-a)*x) % modulus for x in range(modulus))
        new_total = Counter()
        for residue, multiplicity in total.items():
            for shift, coefficient in one_form.items():
                new_total[(residue + shift) % modulus] += multiplicity * coefficient
        total = new_total
    assert sum(total.values()) == modulus**5
    return total


if __name__ == "__main__":
    tests = 0
    for m in range(5, 46):
        for prime, depth in ((2, 5), (3, 3), (5, 2), (7, 2), (11, 2)):
            modulus = prime**depth
            counts = count_residues(m, modulus)
            if prime == 2:
                assert all(counts[t] == (2 * modulus**4 if t % 2 == 0 else 0)
                           for t in range(modulus))
            elif any(a % prime == 0 for a in range(m - 1, m + 4)):
                assert all(counts[t] == modulus**4 for t in range(modulus))
            else:
                # Finite local mass lies within the universal Gauss-sum bound.
                # The rational (p-1)^-1 is a looser bound for the same error.
                assert all((prime-1)*abs(counts[t] - modulus**4) <= modulus**4
                           for t in range(modulus))
            tests += 1

    constant = 2**12 * 3**4
    for m in range(5, 305):
        coefficients = [2*a for a in range(m - 1, m + 4)]
        common_modulus = prod(coefficients)
        for q in range(1, 2049):
            assert prod(gcd(q, a) for a in coefficients) <= constant * gcd(q, common_modulus)

    print(f"Verified {tests} prime-power counts and 614400 gcd inequalities.")
