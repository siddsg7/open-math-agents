# A cubic obstruction for small-independence sets in balanced colorings

In a hypothetical balanced coloring for Erdős Problem 617, suppose some color graph has an induced subgraph on \(ar+1\) vertices with independence number at most \(a\), where \(a\ge2\). Then
\[
r<2^{18}a^3.
\]
In particular, each color graph in such a coloring has more than \(1+(r/2^{18})^{1/3}/8\) vertices of degree greater than \(r\) for \(r\ge6\). The earlier hereditary-cap argument gave \(r<4096a^5\). [Erdős Problem 617](https://www.erdosproblems.com/617) · [Earlier obstruction, Appendix A](https://erdosproblems.ai/wiki/research/erdos_617/independent/small_independence_and_packing_obstructions)

## The hereditary cap and a large clique in each part

For \(k,m\ge1\), let \(T_k(m)\) be the number of edges in the union of \(k\) balanced cliques on \(m\) vertices. Assume the graph \(G\) under consideration has order \(ar+1\), independence number at most \(a\), and the hereditary edge bound
\[
e(G[U])\le f_r(|U|),\qquad f_r(m)=\binom m2-(r-1)T_r(m).
\tag{1}
\]
This follows in a balanced coloring because each other color has independence number at most \(r\) on \(U\). We derive a contradiction under \(r\ge2^{18}a^3\).

Let \(D=e(G)-T_a(ar+1)\). Turán's theorem and (1) give
\[
0\le D\le \frac{a^2-a-2}{2}r+a\le\frac{a^2r}{2}.
\]
The quantitative Turán partition argument applied to the complement gives a partition \(P_1,\ldots,P_a\) with at most \(D\) internal nonedges in \(G\). To see the partition bound, in a \(K_{a+1}\)-free graph \(F\) choose a maximum-degree vertex with neighborhood \(A\) and complement \(B\). Use the inductive partition of \(F[A]\), which is \(K_a\)-free, into \(a-1\) parts, and use \(B\) as the last part. With \(t_j(n)=\binom n2-T_j(n)\), the internal-edge total is at most \(t_{a-1}(|A|)-e(F[A])+e(F[B])\), which is at most \(t_a(|F|)-e(F)\) by the maximum-degree bound \(e_F(A,B)+2e(F[B])\le |A||B|\) and the inequality \(t_{a-1}(|A|)+|A||B|\le t_a(|F|)\). The base case \(a=1\) is immediate.

Write \(X\) for the number of edges between the \(P_i\). Comparing the internal edge count with \(T_a(ar+1)\) gives
\[
X\le2D\le a^2r,qquad
\sum_i(|P_i|-r)^2\le 1+4D.
\]
Thus every \(P_i\) has size at least \(3r/4\). Let \(B_0\) contain the vertices with more than \(r/4\) neighbors outside their part, and let \(b=|B_0|\). Counting crossing-edge incidences gives \(b\le8a^2\). Each \(C_i=P_i\setminus B_0\) is a clique. Indeed, two nonadjacent vertices in it leave at least \(r/4\) common nonneighbors in every other \(P_j\). Random independent choices of one vertex from each such list have expected number of crossing edges at most \(X/(r/4)^2<1\). An edgeless choice completes an independent \((a+1)\)-set.

The \(r+1\) cap in (1) rules out a clique of order \(r+1\). Put \(d_i=r-|C_i|\). Then
\[
d_i\ge0,\qquad \sum_i d_i=b-1.
\tag{2}
\]
In particular the \(C_i\) have size at least \(r-b\). On \(C_i\cup C_j\), the cap and the known clique edges bound the number of crossing edges by
\[
X_{ij}\le r+d_i d_j-d_i-d_j\le r+d_i d_j.
\tag{3}
\]
The formula uses \(r\le |C_i|+|C_j|\le2r\) and \(T_r(m)=m-r\) in that range.

## Assigning the exceptional vertices

Put \(L=8\sqrt{ar}\). Every \(z\in B_0\) has at most \(L\) nonneighbors in some \(C_i\). Otherwise independently select a uniform nonneighbor of \(z\) from every \(C_i\). For a crossing-edge event on a pair of indices \(i,j\), its probability is at most
\[
p_{ij}=\frac{r+d_i d_j}{L^2}.
\]
For each index,
\[
\sum_{j\ne i}p_{ij}
\le\frac{ar+64a^4}{L^2}\le\frac1{32}.
\]
The asymmetric Lovász local lemma applies with parameters \(x_{ij}=2p_{ij}\). Events on disjoint index pairs are jointly independent of the given event. The parameters of its neighboring events sum to at most \(1/8\), so their product of \(1-x\) factors is at least \(7/8\). Hence \(p_{ij}\le x_{ij}\prod(1-x)\), as required. The resulting independent transversal, together with \(z\), contradicts the independence bound.

Assign each \(z\in B_0\) to one such clique, and denote the enlarged parts by \(V_i\). In \(V_i\), consider the vertices having more than \(r/4\) neighbors in any other \(C_j\). All of these vertices belong to \(B_0\). The remaining vertices of \(V_i\) form a clique. In fact, a nonadjacent pair among them would leave at least \(|C_j|-r/2\ge r/4\) common nonneighbors in each other \(C_j\). Random choices again give fewer than one expected crossing edge, since the core crossing edges are among the original \(X\) edges. Together with the pair this would give \(a+1\) independent vertices.

## Bounding the missing edges in an enlarged part

For \(i\ne j\), let \(q_{ij}\) count vertices assigned to \(C_i\) that have more than \(r/4\) neighbors in \(C_j\). Add these vertices to \(C_i\cup C_j\). Each adds more than
\[
r-d_i-L+r/4\ge r+r/8
\]
edges to the two cliques, since \(d_i+L\le r/8\). The cap in (1) grows by at most \(r\) per added vertex through this entire range. Indeed,
\[
f_r(m+1)-f_r(m)=m-(r-1)\lfloor m/r\rfloor\le r
\quad\text{for }r\le m\le 2r+b
\]
because \(b\le r-2\). Before the additions the cap exceeds the two clique edge totals by at most \(r+d_id_j\), by the same calculation as (3). Thus
\[
q_{ij}\le 8(1+d_i d_j/r),\qquad
\sum_{j\ne i}q_{ij}\le8(a-1+64a^4/r)\le16a.
\]
Every missing edge of \(V_i\) has an endpoint among those at most \(16a\) vertices. Each such endpoint is missing at most \(L\) neighbors in \(C_i\) and at most \(b\) in the rest of \(V_i\). The number of missing edges is therefore at most
\[
16a(L+b)\le 128a^{3/2}\sqrt r+128a^3<r-1,
\]
using \(r\ge2^{18}a^3\). One of the \(a\) enlarged parts has at least \(r+1\) vertices since they cover \(ar+1\). An \(r+1\)-subset of that part has fewer than \(r-1\) nonedges, contradicting (1).

For the degree consequence, use the [earlier packing inequality](high-degrees-and-clique-packings.md). If \(t\ge3\) bounded-degree \(K_r\)'s are packed in a color, the residual graph including high-degree vertices has \((r-t)r+1\) vertices and independence number at most \(r-t\). The cubic obstruction therefore gives \(r-t>(r/2^{18})^{1/3}\). If \(t\le2\) this inequality already follows from \(r\ge6\). In both cases the packing inequality yields the stated degree bound.
