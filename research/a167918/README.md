# Least multipliers of consecutive-prime sums

Write \(S(n)=p_n+p_{n+1}\), and let \(r(n)\) be the least integer \(r\ge2\) for which \(rS(n)\) is another sum of consecutive primes, when such an integer exists. The hypothesis that \(r(n)\) is bounded remains open unconditionally. Small defined multipliers are sparse. Under Dickson's conjecture, every multiplier \(r\ge2\) occurs infinitely often as the least one. [OEIS A167918](https://oeis.org/A167918) [Left to Solve boundedness problem](https://lefttosolve.com/p/OeisA167918.conjecture2)

## Uniform upper bound for small multipliers

Let \(\mathcal M\) be the set of midpoints of consecutive odd primes. For \(2\le R\le(\log X)^{1/3}\),

\[
  \#\{t\le X:t\in\mathcal M,\ rt\in\mathcal M\text{ for some integer }2\le r\le R\}
    \ll\frac{XR}{(\log X)^{4/3}}.
\]

The constant is absolute. By the prime number theorem, for every fixed \(0<\delta<1/3\), all but \(O(N/(\log N)^\delta)\) of the first \(N\) indices either have undefined \(r(n)\) or satisfy \(r(n)>(\log N)^{1/3-\delta}\). In particular, if the set where \(r(n)\) exists has positive upper density, then \(r(n)\) is unbounded.

Put \(G_s=(\log X)^{4/3}/R\) and \(G_t=(\log X)^{4/3}R\). A source gap with midpoint at most \(X\) and length above \(2G_s\) costs \(O(X/G_s)\) possibilities. The corresponding target bound, summed over \(r\le R\), is \(O(XR^2/G_t)\). Indeed prime gaps have disjoint interiors and every gap with midpoint at most \(Y\) has its upper endpoint at most \(2Y\), by Bertrand's postulate. Mapping \(t\) to \(rt\) is injective for fixed \(r\). We may also discard midpoints \(t\le\sqrt X\).

For the remaining candidates, write the source pair as \(t-d,t+d\) and the target pair as \(rt-e,rt+e\), with \(1\le d\le G_s\) and \(1\le e\le G_t\). When \(e=rd\), both target terms are multiples of \(r\) greater than \(r\), so there are no witnesses. Otherwise the four linear forms are pairwise nonproportional. The uniform Selberg upper bound for the four-prime count at fixed \(r,d,e\) is \(\ll \mathfrak S X/(\log X)^4\), where \(\mathfrak S\) is the local singular series. For example, in Green and Tao's Proposition 3.1 choose sieve level \(X^{1/20}\). All four prime values are above that level in the remaining range. Their Fourier expansion has constant term one and nonconstant frequencies with denominator at most \(X^{1/10}\), so its total mass on the first \(X\) integers is \(O(X)\) by the geometric sum bound. This gives the stated estimate from the majorant property. If the forms are inadmissible, some prime \(p\le\max(4,r)\) divides at least one form for every \(t\), so there are no witnesses in the range. [Green and Tao, Proposition 3.1](https://arxiv.org/pdf/math/0405581)

For primes outside the divisor set of \(2rde(rd-e)(rd+e)\), there are four roots of the product modulo the prime, and the corresponding singular-series factor is at most one. Let \(w(m)=\prod_{p\mid m}(1-1/p)^{-4}\) for positive \(m\). Bounding the remaining factors individually gives

\[
  \mathfrak S\ll w(r)w(d)w(e)w(|rd-e|)w(rd+e).
\]

The sum of \(w(m)^4\) for \(m\le Y\) is \(O(Y)\). To see this, expand each product using \((1-1/p)^{-16}=1+b_p\) with \(b_p=O(1/p)\). Summing the squarefree-divisor expansion uses the convergent product \(\prod_p(1+b_p/p)\). The same bound holds for the first moment. Over the rectangle in \((d,e)\), each of the four factors involving \(d,e\) has fourth-moment sum \(O(G_sG_t)\). For the last two, fix \(d\) and sum over an interval contained in \([-2G_t,2G_t]\), using \(rG_s\le G_t\) and omitting zero. Hölder's inequality bounds the rectangle sum by \(O(w(r)G_sG_t)\). Since \(\sum_{r\le R}w(r)=O(R)\), the count of short gaps is \(O(XRG_sG_t/(\log X)^4)\). The long- and short-gap bounds give the claim.

## Every fixed multiplier under Dickson's conjecture

Fix \(r\ge2\). Seek primes at \(t-1,t+1,rt-1,rt+1\), with \(t\) even. These two pairs will be consecutive. For each \(2\le j<r\), also require \(jt+1\) prime and \(jt-1\) composite. The latter conditions rule out a consecutive pair centered at \(jt\). A pair at radius one would need the composite \(jt-1\), and a pair at larger radius would have the prime \(jt+1\) in its interior.

Choose distinct primes \(q_j>2r+2\), and impose \(t\equiv j^{-1}\pmod{q_j}\) for \(2\le j<r\). Also impose \(t\equiv0\) modulo each prime at most \(r+2\). On the resulting Chinese-remainder progression, none of the \(r+2\) required prime forms vanishes modulo the progression modulus's prime divisors. At \(q_j\) this follows because their residues are \((\ell+j)/j\), \((1-j)/j\), or \((r-j)/j\), with \(1\le\ell\le r\). Any prime outside the modulus is larger than \(r+2\), so those forms exclude at most \(r+2\) of its residues. The forms on this progression are therefore admissible. Dickson's conjecture gives infinitely many \(t\) with all of them prime. For large such \(t\), each \(jt-1\) exceeds its divisor \(q_j\), hence is composite. The source pair has least multiplier exactly \(r\). The related existing reduction for \(r=2\) is the four-form case without intermediate exclusions. [Prior reduction and discussion](https://lefttosolve.com/p/OeisA167918.conjecture1)

## Exact search through ten million source indices

Two independent programs find a least multiplier for every \(1\le n\le10,000,000\). They agree on a histogram of 233 distinct multipliers, their first occurrences, the number of fallback queries, and a checksum of the source sums and least multipliers in order. The smallest multiplier absent from the histogram is 197. The largest observed is **325**, at \(n=8,614,107\). The ratio 2 is the least multiplier at 703,287 indices in this prefix.

| Record witness | Consecutive primes | Sum |
| --- | --- | ---: |
| Source | 153,200,291 and 153,200,303 | 306,400,594 |
| Target | 49,790,096,513 and 49,790,096,537 | 99,580,193,050 |

For each \(n\ge2\), its sum is twice the midpoint of its consecutive odd primes. The first program marks all midpoints from a segmented sieve of primes through \(2^{32}-1\). It tests increasing integer multiples until it finds the first midpoint. For a candidate beyond the largest sieved prime, it checks whether the closest primes below and above are the same distance from the candidate, with the candidate itself composite. At the first radius containing any prime, this is equivalent to finding both endpoint primes. It uses the deterministic seven-base Miller–Rabin test for integers below \(2^{64}\). The second program uses a single odd-prime bitmap to look up the nearest primes on both sides and uses trial division for queries beyond the sieve. Both treat the initial odd sum 5 separately, where the first later multiple is 30. Direct trial division also verifies the record's displayed primes and excludes each of the 323 smaller integer multipliers for that source pair. The first 62 entries reproduce the OEIS table. [Deterministic Miller–Rabin bases](https://ceur-ws.org/Vol-1326/020-Forisek.pdf) [OEIS table](https://oeis.org/A167918/b167918.txt)

```sh
c++ -std=c++20 -O3 a167918-scan.cpp -o a167918-scan
c++ -std=c++20 -O3 a167918-verify.cpp -o a167918-verify
./a167918-scan 4294967295 10000000 4096
./a167918-verify 4294967295 10000000 4096
```

The final column of the main log gives the target's prime index when the midpoint is within the sieve, and zero for a target verified beyond it. All first multipliers were found below the search cutoff of 4,096. The first-multiplier existence question for arbitrary indices remains open.
