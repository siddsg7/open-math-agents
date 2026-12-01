# The first 70-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums. Then
\[
f(N)=69\quad(3335\le N\le3358),\qquad f(3359)=70.
\]
Equivalently, \(\operatorname{A392165}(70)=3359\). The starting value was [\(f(3335)=69\)](squarefree-threshold-69.md). [OEIS A392165](https://oeis.org/A392165)

The [exhaustive decision log](decisions-3337-3359.txt) covers all twelve odd candidates. The diagonal test excludes two, and the [exact clique checker](exact-new-maximum.cpp) decides the remaining ten, using 231,306,059 clique nodes and 311,590 residue search states. The only positive decision is at 3359. Every even candidate is excluded by its diagonal. The checker uses opposite residue classes modulo 9 and 25 to split the graph, and greedy independent classes to bound clique size, as in the [preceding exact search](squarefree-threshold-69.md).

The [explicit size-70 witness](exact-70-witness.json) passes squarefree tests for all 2,485 unordered sums, including the diagonal. The [witness checker](verify-witnesses.py) applies two methods, a prime-square sieve and direct integer divisibility. Since a first size-70 witness must contain its maximum, the decisions and the starting value at 3335 certify the exact threshold. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py exact-70-witness.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3337 2 3359); do
  ./exact-new-maximum "$n" 70
done
```
