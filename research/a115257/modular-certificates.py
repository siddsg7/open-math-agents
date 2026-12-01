#!/usr/bin/env python3
"""Certify truncation irreducibility by intersecting possible factor degrees."""
import argparse
import json
from math import comb
from pathlib import Path

from flint import fmpz_mod_poly_ctx, nmod_poly
from sympy import isprime, nextprime


def reciprocal_coefficients(n, p, weighted):
    # p > 2*n+1, so the coefficient recurrence has invertible denominators.
    coeff = [1]
    central = 1
    for k in range(1, n + 1):
        central = central * ((4*k - 2) * pow(k, -1, p) % p) % p
        a = central * central
        if weighted:
            a *= pow(k + 1, -1, p)
        coeff.append(a % p)
    return coeff[::-1]


def degree_pattern(n, p, weighted):
    f = nmod_poly(reciprocal_coefficients(n, p, weighted), p)
    unit, factors = f.factor()
    degrees = sorted([part.degree() for part, mult in factors for _ in range(mult)])
    assert unit == 1 and sum(degrees) == n
    product = nmod_poly([1], p)
    for part, mult in factors:
        product *= part ** mult
    assert product == f
    return degrees


def intersect(possible, degree_pattern):
    obtainable = 1
    for degree in degree_pattern:
        obtainable |= obtainable << degree
    return possible & obtainable


def search(n, weighted, max_primes):
    target = (1 << n) + 1
    candidates = (1 << (n + 1)) - 1
    p = 2*n + 1
    steps = []
    for tries in range(1, max_primes + 1):
        p = int(nextprime(p))
        factors = degree_pattern(n, p, weighted)
        restricted = intersect(candidates, factors)
        if restricted != candidates:
            steps.append([p, factors])
            candidates = restricted
        if candidates == target:
            break
    return {"n": n, "family": "Q" if weighted else "P", "proved": candidates == target,
            "primes_tried": tries, "steps": steps,
            "remaining": [d for d in range(1, n//2 + 1) if candidates & (1 << d)]}


def verify_file(path):
    records = [json.loads(line) for line in path.read_text().splitlines()]
    largest_degree = max(record["n"] for record in records)
    squared = [comb(2*k, k) ** 2 for k in range(largest_degree + 1)]
    weighted = [value // (k + 1) for k, value in enumerate(squared)]
    seen = set()
    for record in records:
        n, family = record["n"], record["family"]
        assert n >= 1 and family in ("P", "Q") and (n, family) not in seen
        seen.add((n, family))
        exact_coefficients = squared if family == "P" else weighted
        candidates = (1 << (n + 1)) - 1
        for p, pattern in record["steps"]:
            assert p > 2*n + 1 and isprime(p)
            ring = fmpz_mod_poly_ctx(p)
            polynomial = ring([exact_coefficients[k] % p for k in range(n, -1, -1)])
            unit, factors = polynomial.factor()
            checked_pattern = sorted(f.degree() for f, mult in factors for _ in range(mult))
            assert int(unit) == 1 and checked_pattern == pattern
            product = ring([1])
            for factor, mult in factors:
                assert factor.is_irreducible()
                product *= factor ** mult
            assert product == polynomial
            candidates = intersect(candidates, pattern)
        assert record["proved"] == (candidates == (1 << n) + 1)
        assert record["remaining"] == [d for d in range(1, n//2 + 1) if candidates & (1 << d)]
    print(len(seen), "certificates checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=241)
    parser.add_argument("--stop", type=int, default=600)
    parser.add_argument("--max-primes", type=int, default=32)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        verify_file(args.verify)
    else:
        assert 1 <= args.start <= args.stop and args.max_primes >= 1
        for n in range(args.start, args.stop + 1):
            for weighted in (False, True):
                print(json.dumps(search(n, weighted, args.max_primes)), flush=True)
