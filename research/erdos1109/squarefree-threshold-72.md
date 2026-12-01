# The first 72-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums. Then
\[
f(N)=71\quad(3543\le N\le3622),\qquad f(3623)=72.
\]
Equivalently, \(\operatorname{A392165}(72)=3623\). The starting value was [\(f(3543)=71\)](squarefree-threshold-71.md). [OEIS A392165](https://oeis.org/A392165)

The [exhaustive decision log](decisions-3545-3623.txt) covers all 40 odd candidates. The diagonal test excludes seven, and the [exact clique checker](exact-new-maximum.cpp) decides the remaining 33, visiting 3,602,615,686 clique nodes and 1,067,549 residue search states. The only positive decision is at 3623. Every even candidate is excluded by its diagonal. A first size-72 witness must contain its maximum. The decisions and the starting value at 3543 thus certify the threshold. A size-73 witness with maximum 3623 would leave a size-72 witness with a smaller maximum after deleting 3623.

The [explicit size-72 witness](exact-72-witness.json) passes two independent arithmetic checks for all 2,628 unordered sums by the [witness checker](verify-witnesses.py).

## Witnesses for sizes 73 through 76

The [additional witnesses](upper-73-76.json) give the following upper bounds for the first maximum at each size. The checker verified all 11,252 unordered sums across these four sets by prime-square sieving and by trial divisibility. Their optimality is open in this computation. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

| Size | Witness maximum |
| --- | ---: |
| 73 | 3651 |
| 74 | 3723 |
| 75 | 3763 |
| 76 | 3803 |

```sh
python3 verify-witnesses.py exact-72-witness.json
python3 verify-witnesses.py upper-73-76.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3545 2 3623); do
  ./exact-new-maximum "$n" 72
done
```
