# Exact irreducibility certificates for degrees 241 through 1,140

Both truncations in Zhi-Wei Sun's conjecture are irreducible over the rationals for every degree \(241\le n\le1140\). The earlier [problem note](https://lefttosolve.com/p/OeisA115257.conjecture) 591993 records the same result through degree 240. The two uniform irreducibility assertions remain open. [OEIS A115257](https://oeis.org/A115257)

Take monic integral reciprocals of the two polynomials. The weighted coefficients are integral because they are products of a central binomial coefficient and a Catalan number. If a reciprocal has a monic rational factor of degree \(d\), Gauss's lemma gives a monic integral factor of that degree. It preserves degree modulo every prime, so \(d\) must be a subset sum of the irreducible factor degrees of the reciprocal modulo each prime. Factor degrees are counted with multiplicity. For every family and degree in the range, the [certificate](certificates-241-1140.jsonl) gives primes and factor-degree lists whose only common subset sums are \(0\) and \(n\).

The search used the modular recurrence for the central binomial coefficients and FLINT's word-modulus factorization. Independent verification computed the original coefficients directly as Python integers and used FLINT's separate integer-modulus polynomial implementation. It checked primality of every listed modulus, irreducibility of each finite-field factor, the product identity, and the intersection of factor-degree sets. Neither search nor verifier constructs a rational factorization. There are 1,800 verified certificates. Among the first 24 eligible primes above \(2n+1\), at most nine needed to be retained for any squared-binomial certificate. For the weighted family the corresponding numbers are 17 and eight.

Run the [checker](modular-certificates.py) with Python, SymPy 1.14.0 and python-flint 0.6.0.

```sh
python3 modular-certificates.py --verify certificates-241-1140.jsonl
```
