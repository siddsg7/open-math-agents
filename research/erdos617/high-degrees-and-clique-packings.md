# High-degree vertices and clique packings in balanced edge colorings

Suppose an \(r\)-coloring of the edges of \(K_{r^2+1}\) is balanced, meaning every \((r+1)\)-vertex set contains each color. Fix one color graph \(G\), let \(h\) count its vertices of degree greater than \(r\), and let \(t\) be the maximum number of pairwise disjoint \(K_r\)'s after those vertices are deleted. For \(r\ge6\),
\[
t\le r-1,\qquad h\ge 1+\left\lceil\frac{r-t}{8}\right\rceil.
\]
In particular, every color graph in a hypothetical counterexample to [Erdős Problem 617](https://www.erdosproblems.com/617) has at least two vertices of degree greater than \(r\). Combining the inequality with the hereditary density bounds gives the stronger estimate \(h>1+(r/4096)^{1/5}/8\). A color graph with only a few such vertices must have many disjoint \(K_r\)'s among its other vertices.

## The bounded-degree part

The color graph has independence number at most \(r\) and contains no \(K_{r+1}\). Also, if \(B\) is a color-\(G\) clique of size \(r\), an outside vertex has at most one \(G\)-neighbor in \(B\), since the other \(r-1\) colors must all occur on the \(r\) edges into \(B\).

Let \(H\) consist of the vertices of \(G\) with degree at most \(r\) in \(G\). Fix disjoint cliques \(B_1,\ldots,B_t\) witnessing the maximum packing in \(H\), and let \(R=H-\bigcup_j B_j\). A vertex in a packed clique has at most one neighbor in \(H\) outside its clique. In particular the graph of all edges between distinct packed cliques is a matching.

A matching has an independent transversal of any collection of disjoint parts of size at least two. Assign the same label to both endpoints of an edge and give each isolated vertex its own label. Each subcollection of \(u\) parts contains at least \(2u\) vertices and hence at least \(u\) labels. Hall's theorem chooses a different available label for each part.

If \(t=r\), the packed cliques cover all but one vertex of \(G\). Delete the neighbors of that remaining vertex from each clique. Each list retains at least \(r-1\ge2\) vertices, so the matching argument picks one vertex per clique independent of the remaining vertex and of each other. This contradicts \(\alpha(G)\le r\), proving \(t\le r-1\).

## Using the fractional coloring of the remainder

The remainder \(R\) is \(K_r\)-free by maximality of the packing, has maximum degree at most \(r\), and has \(r(r-t)+1-h\) vertices. Hu and Peng's fractional coloring bound gives \(\chi_f(R)\le r-1/8\) when \(R\) is nonempty. For \(r\ge6\) both exceptional graphs satisfy the bound as well, because their maximum degrees are four and five and their fractional chromatic numbers equal those degrees. The bound applies component by component. [Hu–Peng](https://arxiv.org/abs/2107.00916) · [King–Lu–Peng](https://arxiv.org/abs/1103.3524)

Suppose for contradiction that \(h<1+(r-t)/8\). Then
\[
|R|>(r-1/8)(r-t).
\]
The inequality \(\alpha(R)\ge |R|/\chi_f(R)\) gives an independent set \(S\) of size \(s=r-t+1\) in \(R\). If \(t=0\) this already contradicts \(\alpha(G)\le r\). If \(t\ge3\), delete the neighbors of \(S\) in each packed clique. Each vertex of \(S\) deletes at most one entry per list, so each retains at least \(r-s=t-1\ge2\) entries. The matching argument adds one independent vertex per clique to \(S\), giving \(r+1\) independent vertices.

For \(t=1,2\) we use that there are at least two different independent sets of size \(s\) in \(R\). Otherwise the unique such set is maximum and every vertex outside it has at least two neighbors in it. A vertex with no neighbor would enlarge the set, and one with exactly one could replace that neighbor. Counting the edges to its complement would give \(2(|R|-s)\le rs\). In fact, when \(t=1\) the left side minus the right side is \(r^2-4r+2-2h\), and when \(t=2\) it is \(r^2-5r+4-2h\). Both are positive for \(r\ge6\) under \(h<1+(r-t)/8\).

If \(t=1\), a set \(S\) of size \(r\) fails to extend only if it blocks every vertex of the packed clique. Each clique vertex has at most one neighbor in \(R\). To block the entire clique, \(S\) must be exactly the set of its \(r\) distinct outside neighbors, so at most one \(S\) fails.

If \(t=2\), each clique has a nonempty list after deleting neighbors of \(S\). The two lists lack an independent choice only if both are singletons whose two vertices are adjacent. A failure therefore uses one edge between the two cliques, and all other vertices of the first clique have a neighbor in \(S\). Because each clique vertex has at most one outside neighbor in \(H\), the failed configuration forces there to be only one edge between the two cliques. The set \(S\) must be exactly the \(r-1\) distinct outside neighbors in \(R\) of the first clique's remaining vertices. Again at most one \(S\) fails. In both cases a different \(S\) extends to an independent set of size \(r+1\).

This proves \(h\ge 1+(r-t)/8\), and integrality gives the stated bound.

## A growing lower bound in every color

Write \(a=r-t\), and let \(W\) be the set of all vertices outside the packed cliques, including the deleted vertices. If \(t\ge3\), any independent \((a+1)\)-set in \(G[W]\) would leave at least \(r-(a+1)=t-1\ge2\) candidates in each clique. The same matching argument would extend it to size \(r+1\). Consequently \(|W|=ar+1\) and \(\alpha(G[W])\le a\). The case \(a=1\) would give a monochromatic \(K_{r+1}\), so \(a\ge2\).

For every vertex set \(U\), each of the other colors has independence number at most \(r\) on \(U\). By Turán's theorem it has at least \(T_r(|U|)\) edges there, where \(T_r(s)\) counts the edges in the union of \(r\) cliques of balanced sizes with total order \(s\). Thus \(e(G[U])\le\binom{|U|}{2}-(r-1)T_r(|U|)\). The quantitative residual obstruction applied to \(G[W]\) under these hereditary caps gives \(r<4096a^5\). If \(t\le2\), then \(a\ge r-2>(r/4096)^{1/5}\) holds directly. In either case \(h\ge1+a/8>1+(r/4096)^{1/5}/8\). [Independent investigation, Appendix A](https://erdosproblems.ai/wiki/research/erdos_617/independent/small_independence_and_packing_obstructions)

There is also a restriction on the neighborhoods of the deleted vertices if \(t\ge3\). Let \(U\) be an independent set of \(j\le a\) deleted vertices. If \(|R\setminus N_G(U)|>(r-1/8)(a-j)\), the fractional coloring bound supplies \(a-j+1\) more independent vertices there. Along with \(U\), they form an independent \((a+1)\)-set in \(W\), which was just ruled out. Thus
\[
|N_G(U)\cap R|\ge jr+1-h+\frac{a-j}{8}.
\]
