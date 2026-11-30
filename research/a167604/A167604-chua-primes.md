# Chua’s Euclidean prime sequence

Starting with \(N_0=1\), Chua’s sequence chooses the least prime factor of any \(d+N_n/d\) with \(d\mid N_n\), and multiplies it into \(N_n\) to obtain \(N_{n+1}\). Whether this greedy sequence contains every prime is open. [OEIS A167604](https://oeis.org/A167604) · [Booker, *A variant of the Euclid–Mullin sequence containing every prime*](https://arxiv.org/pdf/1605.08929) · [Left to Solve problem](https://lefttosolve.com/p/OeisA167604.conjecture)

## A density dichotomy

The set of primes selected by Chua’s rule either contains every prime or has upper relative density at most \(1/2\) among the primes. In the second case, all but finitely many selected primes are quadratic residues modulo the least omitted prime.

To prove this, first note that the selected primes are distinct. If the prefix product \(N_n\) is a product of distinct primes, each prime divisor of it divides exactly one of \(d\) and \(N_n/d\). It cannot divide their sum. This proves the distinctness inductively. The first seven terms are \(2,3,5,11,37,13,7\), so the least omitted prime \(p\), if one exists, satisfies \(p>7\).

Take a stage after all primes below \(p\) have already appeared. If \(-N_n\) were a nonzero square modulo \(p\), let \(z\) be a root. Booker and Pomerance’s squarefree smooth number theorem represents \(z\) by a squarefree integer whose prime factors are at most \(p\). As \(z\ne0\pmod p\), those prime factors are all strictly smaller than \(p\). Thus the representing integer is a divisor \(d\) of \(N_n\). The congruence \(d^2\equiv-N_n\pmod p\) gives \(p\mid d+N_n/d\), since \(d\) is a unit modulo \(p\). The greedy rule would choose \(p\) at the next turn. [Booker–Pomerance, Theorem 1 and the greedy divisibility argument in Corollary 8](https://arxiv.org/pdf/1607.01557)

Consequently, if \(p\) is the least omitted prime, the Legendre symbol \(\left(\frac{-N_n}{p}\right)\) is \(-1\) for all sufficiently large \(n\). Dividing successive symbols shows \(\left(\frac{a(n+1)}{p}\right)=1\) for all sufficiently large \(n\). By the prime number theorem in arithmetic progressions, half the nonzero classes modulo \(p\) account for asymptotically half the primes. Hence the upper relative density is at most \(1/2\). Equivalently, it would be enough to prove that the sequence selects infinitely many quadratic nonresidues modulo every odd prime. [Prime number theorem in arithmetic progressions](https://kskedlaya.org/ant/chapter-11.html)

## Exact computation

For each unused prime \(p\), the test \(-N_n\) being a square modulo \(p\) is necessary. A divisor \(d\mid N_n\) with \(d^2\equiv-N_n\pmod p\) makes it sufficient and directly certifies the choice. The C++ program tests candidates in increasing order. It searches the squares of subset products from two disjoint halves of the first 24 terms, using modular inverses to match the two halves. If the fast search fails, a dynamic program computes all reachable squared divisor residues using the full prefix. Thus the search for a divisor is exact.

Every output record gives its one-based term index, the selected prime, and the zero-based indices of the earlier terms whose product is its divisor witness. The Python verifier accumulates the full integer \(N_n\) independently. It checks that each selected prime is the least unused prime satisfying the quadratic test and that its supplied indices give a genuine divisor witnessing the choice. Whenever these checks pass, every smaller unused prime is ruled out and every selected prime is proved eligible. This jointly checks Chua’s exact sequence and Alekseyev’s proposed simpler quadratic-residue selection rule over the finite prefix. [Alekseyev’s conjecture as discussed by Booker](https://arxiv.org/pdf/1605.08929)

Both checks passed for every one of the first 200,000 terms. The C++ run needed no full-prefix divisor search, so every chosen divisor can be built from at most the first 24 terms available at its step. The independent replay also matched all 2,500 published OEIS terms. The 200,000th term is 2,750,131 and the largest term in the prefix is 2,750,177. The only primes at most that largest term absent from the prefix are 2,750,159, 2,750,161 and 2,750,171. The computation establishes that every prime below 2,750,159 appears. [Published OEIS prefix](https://oeis.org/A167604/b167604.txt)

The compressed certificate table `a167604-chua-certificates.txt.gz` contains all 200,000 rows. To check the table or reproduce it from scratch, run the following commands.

```sh
curl -fsS https://oeis.org/A167604/b167604.txt -o b167604.txt
python3 a167604-check-certificates.py a167604-chua-certificates.txt.gz --oeis-prefix b167604.txt
c++ -O3 -std=c++20 a167604-chua.cpp -o chua
./chua 200000 4000000 > chua-certificates.txt
python3 a167604-check-certificates.py chua-certificates.txt --oeis-prefix b167604.txt
```
