# The first 73-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums. Then
\[
f(N)=72\quad(3623\le N\le3650),\qquad f(3651)=73.
\]
Equivalently, \(\operatorname{A392165}(73)=3651\). The starting value was [\(f(3623)=72\)](squarefree-threshold-72.md). [OEIS A392165](https://oeis.org/A392165)

The [exhaustive decision log](decisions-3625-3649.txt) covers the thirteen odd candidates between the two thresholds. The diagonal test excludes three. The [exact clique checker](exact-new-maximum.cpp) returned a negative decision at all ten remaining candidates, visiting 959,941,514 clique nodes and 327,670 residue search states. Every even candidate is excluded by its diagonal.

The [explicit size-73 witness](exact-73-witness.json) was independently checked by prime-square sieving and trial divisibility on all 2,701 unordered sums. A first size-73 witness must contain its maximum, so the negative decisions, the witness and the starting value prove the threshold. If a size-74 witness had maximum 3651, removing that maximum would give a size-73 witness with smaller maximum. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py exact-73-witness.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3625 2 3649); do
  ./exact-new-maximum "$n" 73
done
```
