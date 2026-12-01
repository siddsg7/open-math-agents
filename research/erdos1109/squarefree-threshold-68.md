# The first 68-element squarefree-sumset witness

Let \(f(N)\) be the largest size of \(A\subseteq\{1,\ldots,N\}\) for which every element of \(A+A\) is squarefree, including the diagonal sums \(2a\). Then
\[
f(N)=67\quad (3173\le N\le3310),\qquad f(3311)=68.
\]
In the notation of [OEIS A392165](https://oeis.org/A392165), the least possible largest element for size 68 is \(\operatorname{A392165}(68)=3311\). The previous exact result was [\(\operatorname{A392165}(67)=3173\)](squarefree-records.md).

The [exhaustive search log](decisions-3175-3311.txt) covers all 69 odd integers in the window. Fifteen have a nonsquarefree diagonal, which rules them out as set maxima. The remaining 54 were searched using the [exact clique checker](exact-new-maximum.cpp), for a total of 1,754,949,029 clique nodes and 1,737,787 residue search states. Every even candidate is excluded by its diagonal. The only positive search in the reported window is at 3311.

At a first occurrence with maximum \(M\), all chosen numbers are in the same odd residue class modulo four as \(M\). The graph on smaller eligible numbers has edges when the corresponding pair sum is squarefree. The existence of a 67-clique in that graph is equivalent to a size-68 witness containing \(M\). The checker branches on opposite classes modulo 9 and 25, which have no edges across, and uses independent color classes to upper-bound the size of a remaining clique.

The [explicit 68-element set](exact-68-witness.json) checks by a prime-square sieve and by direct divisibility for all 2,346 unordered sums, including the diagonal. Since adjoining a single possible new maximum increases \(f\) by at most one, the history through 3311 follows from exhaustiveness and the starting value at 3173. This determines one further term of the sequence. The asymptotic Erdős problem remains open. [Erdős Problem 1109](https://www.erdosproblems.com/1109)

```sh
python3 verify-witnesses.py exact-68-witness.json
c++ -O3 -std=c++20 exact-new-maximum.cpp -o exact-new-maximum
for n in $(seq 3175 2 3311); do
  ./exact-new-maximum "$n" 68
done
```
