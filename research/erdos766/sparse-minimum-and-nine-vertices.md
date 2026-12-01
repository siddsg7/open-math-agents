# Minimum Turán numbers for sparse graphs and nine vertices

Write \(f(n;k,\ell)=\min_H \operatorname{ex}(n,H)\), where \(H\) ranges over individual simple \(k\)-vertex graphs with \(\ell\) edges. These are two further results for the function in [Erdős Problem 766](https://www.erdosproblems.com/766).

1. For fixed \(1\le \ell<k\), put \(s=\min\{k-\ell,\lfloor\sqrt{\ell}\rfloor\}\). Then
   \[
   f(n;k,\ell)=\frac{s+\lceil\ell/s\rceil-2}{2}\,n+O(k^2)
   \qquad (n\to\infty).
   \]
   A forest whose components are stars attains the minimum limiting coefficient. In particular, for \(k-\ell\ge\lfloor\sqrt{\ell}\rfloor\) that coefficient equals \((\lceil2\sqrt{\ell}\rceil-2)/2\).
2. For all sufficiently large \(n\),
   \[
   f(n;9,16)<f(n;9,17).
   \]
   In fact, \(f(n;9,16)=o(n^{5/3})\) and \(f(n;9,17)=\Theta(n^{5/3})\). This is an additional comparison in the domain of the strict-monotonicity question.

## The linear coefficient for \(\ell<k\)

Let \(F\) be a forest with \(\ell\) edges and positive component edge counts \(d_1\ge\cdots\ge d_t\ge1\). The nonisolated component vertices account for \(\ell+t\) vertices. For each \(i\), form a host by joining \(i-1\) universal vertices to a union of disjoint \(d_i\)-cliques and one leftover clique on fewer than \(d_i\) vertices. In an embedding of \(F\), each of the first \(i\) components would need a universal vertex because it has at least \(d_i+1\) vertices. The host is therefore \(F\)-free. Its edge count is
\[
\left(i-1+\frac{d_i-1}{2}\right)n-O(k^2),
\]
where the error is bounded uniformly in the partition. The host clique partition loses at most \(d_i^2/8\) edges from \((d_i-1)(n-i+1)/2\), and the remaining constant terms are also \(O(k^2)\).

Replace each component of \(F\) by a star with the same edge count and keep its isolated vertices. For the resulting star forest, Lidický, Liu and Palmer's exact formula gives
\[
\operatorname{ex}(n,F_{\mathrm{star}})
= \max_{1\le i\le t}\left\{
(i-1)(n-i+1)+\binom{i-1}{2}
+\left\lfloor\frac{(d_i-1)(n-i+1)}{2}\right\rfloor\right\}
\]
for sufficiently large \(n\). The hypotheses permit \(d_i=1\). Adding isolated vertices to a forbidden graph does not affect its extremal number for host orders at least \(k\). Thus the best coefficient to optimize over all partitions is half of
\[
a:=\min_{\substack{d_1\ge\cdots\ge d_t\ge1\\
                   \sum_i d_i=\ell,\ t\le k-\ell}}
       \max_i \{2(i-1)+d_i-1\}.
\]
[Star-forest formula, Theorem 3](https://arxiv.org/abs/1204.3102)

To evaluate it, fix an integer \(a\ge0\) and put \(z=a+2\). A partition with \(t\) parts and objective at most \(a\) has \(d_i\le a+3-2i\), which forces \(2t\le z\) and gives total capacity \(t(z-t)\). Conversely, if \(t\le\ell\le t(z-t)\) and \(2t\le z\), start with all \(d_i=1\) and fill the capacities from first to last until the total is \(\ell\). The resulting list is nonincreasing. For fixed \(t\le\min(k-\ell,\ell)\), the smallest possible \(z\) is therefore
\[
z_t=\max\{2t,\ t+\lceil\ell/t\rceil\}.
\]

Write \(r=\lfloor\sqrt{\ell}\rfloor\). For \(t\le r\) the second term dominates, and \(t+\lceil\ell/t\rceil=\lceil t+\ell/t\rceil\) is nonincreasing through \(r\). At \(t=r\) this quantity is \(\lceil2\sqrt{\ell}\rceil\): write \(\ell=r^2+j\) and split \(0\le j\le2r\) into \(j=0\), \(1\le j\le r\) and \(r<j\le2r\). For \(t>r\), the bound \(z_t\ge2t\) is at least that same value. The minimum is attained at \(t=s\), proving the coefficient formula.

Finally, any \(k\)-vertex graph with a cycle has extremal number growing faster than linearly. In the random graph on \(n\) vertices with edge probability \(n^{-1+1/k}\), the expected edge count is of order \(n^{1+1/k}\) and the expected number of cycles of length at most \(k\) is \(O_k(n)\). Delete at most one edge for each such cycle to obtain a graph avoiding every cyclic \(k\)-vertex graph. Consequently the forest bounds determine the minimum for all sufficiently large \(n\). This argument also shows that \(f(n;k,k)/n\to\infty\) for \(k\ge3\).

## The comparison from 16 to 17 edges at \(k=9\)

Every bipartite graph on nine vertices with 17 edges has part sizes four and five or three and six. In the size-\((3,6)\) case, at most one edge is missing and there are at least five full vertices on the six-vertex side. So that case already contains \(K_{3,3}\). In the size-\((4,5)\) case at most three edges are missing. If any edge is missing, omit the four-side endpoint of one missing edge and then omit five-side endpoints of the at most two remaining missing edges. Extend the omissions to one vertex on the four-side and two on the five-side if necessary. The surviving \(3\)-by-\(3\) block is complete. For part sizes with product under 17 there is nothing to check.

Thus every bipartite forbidden graph with 17 edges has \(\operatorname{ex}(n,H)\ge\operatorname{ex}(n,K_{3,3})=\Omega(n^{5/3})\) by Brown's construction. For nonbipartite forbidden graphs the balanced complete bipartite graph supplies a quadratic lower bound. Conversely, \(K_{3,6}\) minus one edge has 17 edges and its extremal number is at most \(\operatorname{ex}(n,K_{3,6})=O(n^{5/3})\). [Brown's construction](https://doi.org/10.1017/S0008439500052851) · [Kővári–Sós–Turán bound](https://www.renyi.hu/~miki/FurediSimW.pdf)

For 16 edges take \(H=K_{4,5}\) with a four-edge matching deleted. Every three vertices of the four-side jointly miss at least three distinct vertices of the five-side, so \(H\) is \(K_{3,3}\)-free. On its five-side, four vertices have degree three and one has degree four, the full degree. Apply Theorem 1 of Axenovich and Zimmermann with \(d=3\), \(r=1\), body size four, and \(t=5\). Their graph \(W(4,3,1)\) is exactly \(H\): one vertex adjacent to each of the four triples, with a different vertex for each triple, and one neighbor of the entire body.

An \(H\)-free graph has a bipartite subgraph containing at least half its edges by taking a maximum cut. The subgraph remains \(H\)-free and therefore avoids \(K_{5,5}\) and induced copies of \(H\). Add isolated vertices to pad each side to \(n\), the original vertex count, and use Theorem 1. As \(H\) has no isolated vertices, padding preserves these exclusions. This bounds the edge count of the bipartite subgraph, and then \(\operatorname{ex}(n,H)\), by \(o(n^{5/3})\). [Axenovich and Zimmermann, *Induced Turán problem in bipartite graphs*](https://arxiv.org/abs/2401.11296)

The [companion checker](verify-followup.py) tests the partition formula against a finite exhaustive enumeration and checks the nine-vertex bipartite claims directly.
