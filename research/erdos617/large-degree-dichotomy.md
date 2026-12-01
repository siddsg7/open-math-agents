# A large-degree dichotomy in balanced colorings

Suppose a graph \(G\) on \(ar+1\) vertices has independence number at most \(a\ge2\) and satisfies the hereditary edge caps of a color in a hypothetical balanced coloring. If \(r\ge4096a^2\), then \(G\) has at least
\[
\left\lceil\frac{r-1}{8\sqrt{ar+64a^4}+8a^2}\right\rceil
\tag{1}
\]
vertices of degree greater than \(9r/8\). Consequently a color graph in a hypothetical counterexample to Erdős Problem 617 either has a vertex of degree greater than \(9r/8\), or has more than \(1+\sqrt r/512\) vertices of degree greater than \(r\), for \(r\ge6\). [Erdős Problem 617](https://www.erdosproblems.com/617)

Use the stability partition from the [cubic obstruction](cubic-independence-obstruction.md). Its extraction of disjoint cliques \(C_i\) and exceptional set \(B_0\) uses only \(r\ge64a^2\). Write \(b=|B_0|\le8a^2\) and \(d_i=r-|C_i|\), with \(\sum_i d_i=b-1\). Between each pair of cliques there are at most \(r+d_i d_j\) edges. The total number of crossing edges among the original parts is at most \(a^2r\), and each vertex of \(C_i\) has at most \(r/4\) neighbors outside its original part.

Put \(L=8\sqrt{ar+64a^4}\). For an exceptional vertex, if every \(C_i\) has more than \(L\) nonneighbors of it, select one such nonneighbor uniformly and independently per clique. The crossing-edge event on \(i,j\) has probability at most \(p_{ij}=(r+d_i d_j)/L^2\). Each row sums to at most \((ar+64a^4)/L^2=1/64\). The same asymmetric local lemma used in the cubic proof, with parameters \(2p_{ij}\), gives an independent transversal, contradicting \(\alpha(G)\le a\). Therefore each exceptional vertex can be assigned to a clique in which it has at most \(L\) nonneighbors.

Consider an enlarged part \(V_i\) consisting of a clique and its assigned vertices. Its vertices having at most \(r/4\) neighbors in each other \(C_j\) form a clique. A nonadjacent pair among them would leave at least \(|C_j|-r/2\ge r/4\) choices in every other clique. Independent uniform choices from those lists have expected at most \(16a^2/r<1\) crossing edges, giving an independent \((a+1)\)-set with the pair.

All other vertices in \(V_i\) were assigned to it. Each has more than \(r/4\) neighbors in some other \(C_j\) and at least \(r-d_i-L\) in its own \(C_i\). Thus its degree is greater than \(9r/8\), since \(d_i+L\le r/8\). For that inequality, \(d_i/r\le1/512\), and
\[
(L/r)^2
\le64\left(\frac1{8192}+\frac1{262144}\right)=\frac{33}{4096}.
\]
Take a part with \(|V_i|\ge r+1\). Every missing edge in the part meets one of the vertices above \(9r/8\). Each such vertex misses at most \(L+b\) neighbors in the part, while every \(r+1\)-subset must have at least \(r-1\) missing edges by the hereditary cap. This proves (1).

Finally, suppose the maximum degree of the full color graph is at most \(9r/8\). In the [bounded-degree clique packing argument](high-degrees-and-clique-packings.md), let \(t\) be the number of packed cliques and \(h\) the number of vertices of degree greater than \(r\). For \(t\ge3\), the residual graph including the high-degree vertices has order \((r-t)r+1\) and independence number at most \(r-t\ge2\). By (1), \(r<4096(r-t)^2\). For \(t\le2\), the same inequality follows from \(r\ge6\). In both cases \(h\ge1+(r-t)/8>1+\sqrt r/512\).
