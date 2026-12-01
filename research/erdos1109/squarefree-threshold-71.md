# The first 71-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums. Then
\[
f(N)=70\quad(3359\le N\le3542),\qquad f(3543)=71.
\]
Equivalently, \(\operatorname{A392165}(71)=3543\). The starting value was [\(f(3359)=70\)](squarefree-threshold-70.md). [OEIS A392165](https://oeis.org/A392165)

The [exhaustive decision log](decisions-3361-3543.txt) covers all 92 odd candidates. The diagonal test excludes 17, and the [exact clique checker](exact-new-maximum.cpp) decides the remaining 75, visiting 4,106,529,440 clique nodes and 2,427,082 residue search states. The only positive decision is at 3543. Every even candidate is excluded by its diagonal. The checker uses opposite residue classes modulo 9 and 25 to split the graph, and greedy independent classes to bound clique size.

The [explicit size-71 witness](exact-71-witness.json) passes squarefree tests for all 2,556 unordered sums, including the diagonal. The [witness checker](verify-witnesses.py) applies two methods, a prime-square sieve and direct integer divisibility. A first size-71 witness must contain its maximum, so the decisions and the starting value at 3359 certify the exact threshold. A size-72 set with maximum 3543 would leave a size-71 set with smaller maximum after deleting 3543. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py exact-71-witness.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3361 2 3543); do
  ./exact-new-maximum "$n" 71
done
```
