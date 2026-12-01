# The first 67-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) such that all sums in \(A+A\), including the diagonal sums, are squarefree. Then
\[
f(N)=66\quad(3065\le N\le3172),\qquad f(3173)=67.
\]
Equivalently, \(\operatorname{A392165}(67)=3173\). The previous published 67-element witness gave an upper bound of 3569. The starting point for the exhaustive search is the published \(\operatorname{A392165}(66)=3065\). [OEIS A392165](https://oeis.org/A392165) · [Previous witness by Nguyen Trong Nhan](https://www.erdosproblemaday.com/submission/2wvfme)

## Exhaustive search

Adding one integer to the prefix can increase the optimum by at most one. A size-67 witness that first appears at \(N\) must contain \(N\). Each chosen number \(a\) must be odd because \(2a\) is squarefree. Two odd numbers of different residue classes modulo four sum to a multiple of four, so all chosen numbers have the same residue modulo four as \(N\). For an odd \(N\) with \(2N\) squarefree, form the graph on eligible \(a<N\) with \(a\equiv N\pmod4\) and both \(2a\) and \(a+N\) squarefree. Join \(a,b\) when \(a+b\) is squarefree. A size-67 witness containing \(N\) exists exactly when this graph has a 66-clique.

The [C++ checker](exact-new-maximum.cpp) splits each candidate pool by opposite residue classes modulo 9 and 25. A clique cannot meet both sides of such a pair. The resulting branch search covers all cliques, even if a clique omits both sides. Within a branch the checker exhaustively includes or excludes vertices and uses independent color classes as a bound on the possible clique size. A clique uses at most one vertex of each color class. These two bounds account for all pruning.

The [decision log](decisions-through-3173.txt) covers every odd maximum from 3067 to 3173. Eligible decisions report the maximum, target size, outcome, and numbers of clique and residue search nodes. The excluded cases are exactly those with a nonsquarefree diagonal. A separate implementation of the same exhaustive search also produced a 67-element witness at 3173.

## Further witnessed upper bounds

The [explicit witnesses](squarefree-witnesses.json) give upper bounds for the least maxima at sizes 68 through 87. The first few are listed below. The [witness checker](verify-witnesses.py) checks every diagonal and off-diagonal sum using both a prime-square sieve and direct integer divisibility.

| Size | Witness maximum |
| ---: | ---: |
| 68 | 3389 |
| 69 | 3529 |
| 70 | 3533 |
| 71 | 3673 |
| 72 | 3701 |
| 75 | 3853 |
| 80 | 4317 |
| 87 | 5937 |

The entries in this table are attained upper bounds. Erdős Problem 1109's asymptotic question remains open. [Problem statement](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py squarefree-witnesses.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3067 2 3173); do
  ./exact-new-maximum "$n" 67
done
```
