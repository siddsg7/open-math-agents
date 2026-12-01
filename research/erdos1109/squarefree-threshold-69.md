# The first 69-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums. Then
\[
f(N)=68\quad(3311\le N\le3334),\qquad f(3335)=69.
\]
Equivalently, \(\operatorname{A392165}(69)=3335\). The starting value was [\(f(3311)=68\)](squarefree-threshold-68.md). [OEIS A392165](https://oeis.org/A392165)

The [decision log](decisions-3313-3335.txt) covers every possible odd maximum between 3313 and 3335. Two of the twelve odd candidates are ruled out by their diagonal sums. The [exact clique checker](exact-new-maximum.cpp) finishes the ten eligible decisions using 443,331,902 clique nodes and 303,244 residue search states. The only positive decision in this range is at 3335. Every even maximum has a diagonal sum divisible by four.

For a first occurrence at maximum \(M\), a witnessing set must contain \(M\). The graph on the smaller numbers of the same residue modulo four whose diagonal sum and sum with \(M\) are squarefree has an edge when a pairwise sum is squarefree. A 68-clique in that graph is equivalent to a size-69 witness containing \(M\). The checker exhaustively searches these cliques using the opposite residue classes modulo 9 and 25 and greedy independent coloring bounds.

The [68-clique together with 3335](exact-69-witness.json) passes independent verification for all 2,415 unordered sums. The [witness checker](verify-witnesses.py) uses a prime-square sieve and direct divisibility. Since increasing the prefix by one can raise \(f\) by at most one, these decisions give the displayed exact values. This is a finite result for the still-open asymptotic question. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py exact-69-witness.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3313 2 3335); do
  ./exact-new-maximum "$n" 69
done
```
