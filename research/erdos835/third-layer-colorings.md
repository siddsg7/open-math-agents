# A cyclic partial coloring of 19,074 vertices of J(32,16)

The [boundary coloring](README.md) uses 17 colors and is equivariant under a 17-cycle on the ground set. It colors 4,114 vertices in the layers with 1, 2, 15, or 16 moving points. The [certificate](erdos835-third-layer.json) extends it to 19,074 vertices by adding eleven sections of the layer with three moving points and their complements in the layer with fourteen moving points. The [direct verifier](verify-third-layer.py) checked color rotation at every vertex and distinct colors across all 511,632 edges of the induced subgraph. A 17-coloring of the full Johnson graph, the case relevant to [Erdős Problem 835](https://www.erdosproblems.com/835), remains open.

## Exact cover for the three-moving-point layer

Let the moving points be \(\mathbb Z/17\mathbb Z\) and the fifteen fixed points form a set \(F\). Write \(M_f\) for the color-zero matching of moving pairs used by the boundary coloring at fixed part \(F\setminus\{f\}\). The fifteen matchings in the [boundary certificate](erdos835-starters.json) partition the edges on the sixteen nonzero moving points. Translating \(M_f\) by \(c\) gives the moving pairs of color \(c\) in its section.

A section of the third layer has fixed part \(F\setminus\{f,g\}\). Its other part is an arbitrary three-element set of moving points. To color that section equivariantly, choose color-zero triples and assign color \(c\) to their translates by \(c\). The following exact-cover conditions characterize when the chosen sections fit together with the boundary coloring.

1. For each section, the selected triples represent every translation orbit exactly once. There are \(\binom{17}{3}/17=40\) orbits, all of length 17.
2. For each section, the selected triples partition the 120 moving edges outside \(M_f\cup M_g\). Within the section, same-colored triples cannot share an edge. An edge of \(M_f\) or \(M_g\) would also conflict with a boundary vertex. Conversely, edge-disjoint triples outside these two matchings avoid all such conflicts, and 40 triples use exactly \(40\cdot3=120\) edges.
3. For two sections whose missing fixed pairs share one point, no triple may be selected in both. A vertex from one section can be adjacent to a vertex from the other only when their moving triples are identical and the missing fixed pairs share one point. Disjoint missing pairs give no such edge.

These conditions only need checking in color zero, because translation preserves incidence and increments colors. Taking complements in the 32-point ground set gives an isomorphism with the upper layers, where the complementary vertices retain the same colors. No edge joins a lower layer of at most three moving points to an upper layer of at least fourteen moving points.

If all fourteen sections incident to one fixed point \(f\) are included, condition 3 becomes an exact cover of the triples avoiding \(M_f\). Of the 680 moving triples, \(8\cdot15=120\) contain an edge of \(M_f\), and no triple contains two matching edges. There are therefore exactly 560 available triples, matching the \(14\cdot40\) selections in those sections. This gives an exact-cover formulation for filling the third layer relative to the stated boundary coloring.

The certificate uses the missing pairs
\[
\{0,2\},\{0,8\},\{1,6\},\{2,5\},\{3,14\},\{4,7\},
\{5,11\},\{7,14\},\{8,11\},\{9,12\},\{10,13\}.
\]
Each section has 680 vertices, so the extension adds \(2\cdot11\cdot680=14,960\) vertices. The certificate was constructed by first finding a disjoint family of sections, then testing further sections with the already-used triples forbidden at each shared fixed point. The verifier reads only the two certificates and checks the coloring on the actual Johnson graph.

```sh
python3 verify-third-layer.py erdos835-starters.json erdos835-third-layer.json
```
