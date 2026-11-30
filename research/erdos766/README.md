# Strict comparisons for minimum Turán numbers

Write \(f(n;k,\ell)=\min_H\operatorname{ex}(n,H)\), where \(H\) runs over individual \(k\)-vertex graphs with \(\ell\) edges. For every \(k\ge6\), the comparison from \(\lfloor k^2/4\rfloor-1\) to \(\lfloor k^2/4\rfloor\) is strict for all sufficiently large \(n\). There are also 18 strict comparisons below that top step, listed here by their lower edge count. The full strict monotonicity statement remains open. [Erdős Problem 766](https://www.erdosproblems.com/766) [Exact minimum variant](https://lefttosolve.com/p/Erdos766.erdos_766.variants.minExtremalNumber_strictMonoOn)

| Values of \(k\) | Lower edge count \(\ell\) |
| --- | --- |
| 7 | 10 |
| 8 | 9 and 13 |
| 9 | 10 |
| 10 | 12 |
| 11–13 | \(k+1\) |
| 14 | 16 |
| 17–21 | \(k+1\) |
| 17 | 20 |
| 22–23 | \(k+2\) |
| 27 | 30 |

## The top comparison

Let \(a=\lfloor k/2\rfloor\), \(b=\lceil k/2\rceil\) and \(M=ab\). Every bipartite \(k\)-vertex graph with \(M\) edges is a copy of \(K_{a,b}\), since both the bound on the product of the part sizes and the bound on the number of available edges must be attained. Nonbipartite forbidden graphs have extremal number at least \(\lfloor n^2/4\rfloor\). The Kővári–Sós–Turán bound for \(K_{a,b}\) is at most \(\tfrac12(b-1)^{1/a} n^{2-1/a}+\tfrac12(a-1)n\), which is strictly below \(\lfloor n^2/4\rfloor\) once \(n\ge\max(6^a(b-1),6(a-1),k,4)\). Thus the minimum at \(M\) is \(\operatorname{ex}(n,K_{a,b})\) in that range. [Kővári–Sós–Turán bound in the Füredi–Simonovits survey](https://www.renyi.hu/~miki/FurediSimW.pdf)

Delete one edge from \(K_{a,b}\), and call the result \(F\). Take an extremal \(F\)-free graph on \(n\ge k\) vertices and add one missing edge. Any new copy of \(K_{a,b}\) would contain the added edge, and deleting that edge would leave a copy of \(F\) in the original graph. This follows because the edges of \(K_{a,b}\) are equivalent under its automorphisms. Hence \(\operatorname{ex}(n,F)+1\le\operatorname{ex}(n,K_{a,b})\), while \(f(n;k,M-1)\le\operatorname{ex}(n,F)\).

## Two thresholds for complete bipartite subgraphs

For \(s\ge2\) and \(k\ge2s\), every bipartite \(k\)-vertex graph with at least \(\lfloor k^2/4\rfloor-k+2s\) edges contains \(K_{s,s}\). Set \(r=k-2s\) and \(M=\lfloor k^2/4\rfloor\). If a bipartition had a side of size at most \(s-1\), the edge count would be at most \((s-1)(k-s+1)\), below \(M-r\) by \(\lfloor r^2/4\rfloor+1\). Both sides therefore have size at least \(s\). For a bipartition of sizes \(u,v\) the number of missing edges is at most \(r=(u-s)+(v-s)\). Cover up to \(u-s\) missing edges by choosing their left endpoints and the remaining missing edges by choosing their right endpoints. The surviving sets contain an \(s\)-by-\(s\) complete rectangle. If \(k\le4s-2\), the bound is exact. The balanced graph with a matching of \(r+1\) edges removed has one fewer edge, and omitting \(r\) vertices cannot cover that matching.

With \(s=3\), the thresholds for \(k=7,8\) are 11 and 14 respectively. Hence \(f\) there is \(\Omega(n^{5/3})\) by Brown's construction for \(K_{3,3}\), with the nonbipartite candidates again having a quadratic lower bound. At \((k,\ell)=(7,10)\), the graph \(K_{2,5}\) gives an \(O(n^{3/2})\) upper bound. At \((8,13)\), the graph \(K_{4,4}\) minus three independent edges is the cube with an extra edge between opposite vertices. The Erdős–Simonovits bound is \(O(n^{8/5})\) for that graph. These are the first and the second biclique-threshold comparisons in the table. [Brown's construction](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AD9AC7F2312DF43A381A1C58FD15366D/S0008439500052851a.pdf/on-graphs-that-do-not-contain-a-thomsen-graph.pdf) [Erdős and Simonovits](https://www.renyi.hu/~p_erdos/1984-04.pdf) [The cube-plus-edge bound, Theorem 7.1](https://www.renyi.hu/~miki/FurediSimW.pdf#page=65)

For \(k=10\), every bipartite graph with 13 edges contains \(C_4\). In a bipartition of sizes \(a\le b\), a graph avoiding \(C_4\) must satisfy \(\sum_{v\text{ on the }b\text{-side}}\binom{\deg v}{2}\le\binom a2\), since each pair of vertices on the other side can have at most one common neighbor. For \(a=1,2,3,4,5\), the minimum left-hand sides for degree sum 13, using the most balanced integer degrees, are 4, 5, 6, 8 and 11. Each is too large. Four internally disjoint paths of length three with common endpoints give a 10-vertex, 12-edge graph with extremal number \(O(n^{4/3})\) by Faudree and Simonovits. A projective-plane incidence graph gives the \(\Omega(n^{3/2})\) lower bound for the comparison at 13. [Faudree–Simonovits theta bound, Theorem 7.8](https://www.renyi.hu/~miki/FurediSimW.pdf#page=68)

## Girth versus cycle rank

If a graph has girth at least \(g\) and cycle rank at least \(t\), then it has at least \(\beta_tg\) edges for \(t\le5\), with the following constants.

| \(t\) | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| \(\beta_t\) | 1 | \(3/2\) | 2 | \(9/4\) | \(8/3\) |

Choose a spanning forest and exactly \(t\) non-tree edges. It suffices to bound the weight of this subgraph, starting with unit edge weights. The following argument also allows nonnegative weights, loops and parallel edges, with the weight of every cycle at least \(g\). A component of rank one already has weight at least \(g\). Delete pendant edges and suppress paths through degree-two vertices, giving each resulting edge the weight of its path. A component of rank at least two now has minimum degree at least three. Split a vertex of degree at least four into two vertices joined by a weight-zero edge, distributing at least two old incidences to each side. Iteration gives a cubic multigraph without changing the total weight or cycle rank. Each cycle in the expanded graph uses some original edge and projects to a closed trail using distinct original edges. Thus it contains an original cycle and still has weight at least \(g\).

If the cycle rank is distributed across multiple components, the bounds for smaller ranks sum to at least the listed constant. A bridge in a connected cubic multigraph gives the same conclusion after splitting the graph. Both sides of the bridge have minimum degree at least two, hence positive cycle rank. Consequently in the remaining cases we can assume the cubic multigraph is connected and bridgeless, so it has no loops. At rank two it has two vertices and three parallel edges. The three two-edge cycles cover each edge twice, giving weight at least \(3g/2\).

At higher rank, suppose \(u,v\) have a parallel pair. Each has exactly one other incident edge, and the two outer neighbors are distinct. A common outer neighbor would have a bridge to the rest of the graph. Replace the two outer edges and the shorter parallel edge by a single edge whose weight is their sum, and remove the longer parallel edge. This lowers the rank by one and preserves the cycle-weight bound. The removed weight is at least \(g/2\), since the parallel pair is a cycle. This gives \(\beta_{t-1}g+g/2\), which suffices for \(t=3,4,5\).

The remaining cases are connected simple cubic graphs on \(2(t-1)\) vertices. At rank three, \(K_4\)'s four triangles cover each edge twice, giving weight at least \(2g\). At rank four the graph is \(K_{3,3}\) or the triangular prism, since its complement is a simple 2-regular graph on six vertices. The nine four-cycles of \(K_{3,3}\) cover each edge four times. The two triangles and three rectangular faces of the prism cover each edge twice. These give weight bounds \(9g/4\) and \(5g/2\).

At rank five the included certificate gives a fractional cycle packing for each connected simple cubic graph on eight vertices. Its cycle coefficients are nonnegative and sum to at least \(8/3\), with total coefficient at most one on each edge. Hence the sum of edge weights is at least \(8g/3\). The dependency-free checker exhaustively generates all 19,320 labeled connected cubic graphs on eight vertices, matches them to the five representatives, and verifies each packing with rational arithmetic.

## Sixteen comparisons from theta graphs

Let \(\Theta_{d,t}\) have \(t\) internally disjoint paths of length \(d\) between two vertices. Add leaves to reach \(k\ge(d-1)t+2\) vertices. The resulting graph has \(k+t-2\) edges and extremal number \(O(n^{1+1/d})\) by the theta-graph bound. The leaf attachments preserve that estimate. Repeatedly remove vertices of degree below \(k\), spending at most \(kn\) edges. A remaining graph of minimum degree at least \(k\) that contains the base theta can extend it to the leaves greedily. Thus an extended-theta-free graph has at most \(kn+\operatorname{ex}(n,\Theta_{d,t})\) edges. [Faudree–Simonovits theta bound, Theorem 7.8](https://www.renyi.hu/~miki/FurediSimW.pdf#page=68)

At the next edge count \(k+t-1\), every graph has cycle rank at least \(t\). If \(k+t-1<2d\beta_t\), every bipartite candidate contains a cycle of length below \(2d\). Projective planes, generalized quadrangles and generalized hexagons give graphs of girth \(2d\) and \(\Omega(n^{1+1/(d-1)})\) edges for \(d=3,4,6\), respectively. One may use a geometric progression of field orders and add isolated vertices to obtain the bound for all sufficiently large \(n\). These graphs avoid each candidate with a shorter cycle. An independent quadratic lower bound applies to the nonbipartite candidates. Consequently the next extremal minimum has a strictly larger exponent bound. [Benson's girth-eight and girth-twelve constructions](https://geodesic.mathdoc.fr/articles/10.4153/CJM-1966-109-8/)

The conditions \((d-1)t+2\le k\) and \(k+t-1<2d\beta_t\), with \(d\in\{3,4,6\}\) and \(t\in\{3,4,5\}\), give the following list. It includes the comparison for \(k=10\) also checked directly by the \(C_4\) count above.

| Path length \(d\) | Number of paths \(t\) | Admissible \(k\) | Lower edge count |
| ---: | ---: | --- | --- |
| 3 | 3 | 8–9 | \(k+1\) |
| 3 | 4 | 10 | \(k+2\) |
| 4 | 3 | 11–13 | \(k+1\) |
| 4 | 4 | 14 | \(k+2\) |
| 4 | 5 | 17 | \(k+3\) |
| 6 | 3 | 17–21 | \(k+1\) |
| 6 | 4 | 22–23 | \(k+2\) |
| 6 | 5 | 27 | \(k+3\) |

```sh
python3 erdos766-verify.py
```
