# Exact irreducibility certificates for degrees 1,141 through 1,260

Both binomial truncations in Sun's conjectures are irreducible over the rationals for every \(1141\le n\le1260\). The checks extend the [preceding certified interval](modular-certificates.md), which ended at degree 1140. [OEIS A115257](https://oeis.org/A115257)

The [240 modular certificates](certificates-1141-1260.jsonl) list the prime moduli and irreducible factor degrees. In every certificate the intersection of the possible factor-degree sets consists of zero and the full degree. For any one polynomial the search examined at most the first 14 eligible primes above \(2n+1\) and retained at most seven primes. Every certificate passed independent verification using direct integer binomial coefficients, primality checks, and reconstruction from irreducible finite-field factors.

```sh
python3 modular-certificates.py --verify certificates-1141-1260.jsonl
```
