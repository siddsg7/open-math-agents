# Fixed-block designs forced by point symmetries of \(J(32,16)\)

Suppose \(J(32,16)\) has a proper 17-coloring, and a prime-order point permutation permutes its colors. The [point-symmetry bounds](README.md) restrict the prime order to \(3,5,7,17\). For orders 3, 5 and 7, the restrictions below describe how its invariant 16-sets can be colored. In particular, order five forces a specific \(2\)-\((6,3,2)\) design and order seven forces a Latin square of order three. These conditions are feasible on the fixed 16-sets themselves. A coloring of all vertices remains open. [Erdős Problem 835](https://www.erdosproblems.com/835)

## A counting constraint

For an invariant \(t\)-set \(T\), with \(t<16\), the number of 16-sets of a given color containing \(T\) is
\[
\lambda_t=\frac1{17}\binom{32-t}{16-t}.
\]
If that color is fixed by the permutation of prime order \(p\), the number of *invariant* 16-sets of that color containing \(T\) is congruent to \(\lambda_t\pmod p\). Indeed, all nonfixed sets in this collection lie in orbits of size \(p\). Every invariant 16-set has a fixed color. The coloring of invariant sets also respects adjacency and the fact that complementary 16-sets have the same color.

## Order three

The point action has ten 3-cycles and two fixed points \(x,y\), and it fixes two colors, say \(A,B\). An invariant 16-set consists of five cycles and one fixed point. For a five-set \(U\) of cycles let \(s(U)\) be the color of their union with \(x\). Adjacency forces the union with \(y\) to have the opposite color, and complementing forces \(s(U^c)\ne s(U)\).

For any set \(R\) of \(j\) cycles, \(0\le j\le4\), apply the orbit count to their union with \(x\). The number of \(U\supset R\) with \(s(U)=A\) must have residues
\[
(0,0,1,0,0)\pmod 3
\]
at \(j=0,1,2,3,4\), respectively. These congruences are compatible with the complement requirement. Partition the ten cycles into two groups of five and use \(s(U)=A\) exactly when \(U\) has a majority in the first group. For \(j=0\) the count is 126. At \(j=1\) the possible counts are 45 and 81, at \(j=2\) they are 10, 28 and 46, at \(j=3\) they are 0, 6, 15 and 21, and at \(j=4\) they are 0, 3 and 6. These have the required residues. For invariant \(T\) with zero or two fixed points the counts also agree, as verified by the companion script.

## Order five

The point action has six 5-cycles and two fixed points \(x,y\), with two fixed colors. The same adjacency and complement rules hold for \(s(U)\) when \(U\) is a triple of cycles. For \(T\) consisting of two cycles and \(x\), \(t=11\) and \(\lambda_{11}=1197\equiv2\pmod5\). There are just four invariant extensions, so exactly two have \(s(U)=A\). The ten \(A\)-triples therefore form a \(2\)-\((6,3,2)\) design with exactly one of each complementary triple pair.

There is only one such choice up to relabeling. At any cycle labeled \(\infty\), the pairs that occur with \(\infty\) in an \(A\)-triple form a simple graph of degree two on the other five cycles. It must be a five-cycle. Label the remaining cycles in order by \(\mathbb Z/5\mathbb Z\); the triples containing \(\infty\) are \(\{\infty,i,i+1\}\). The complement condition determines all other triples. They are the five translates of \(\{0,2,4\}\). The translates use each edge of the five-cycle once and each diagonal twice, as required. The companion script checks the other invariant-subset congruences for this pattern.

## Order seven

The point action has four 7-cycles and four fixed points, with three fixed colors. An invariant 16-set chooses a pair \(U\) of cycles and a pair \(E\) of fixed points. For each \(U\), proper coloring on the fixed point pairs is a proper 3-edge-coloring of \(K_4\), so the color depends bijectively on the perfect matching of \(K_4\) containing \(E\). In particular, complementary edges have the same color. Complementing the entire 16-set shows that \(U\) and \(U^c\) give the same bijection. The three complementary pairs of \(U\)'s are themselves the three perfect matchings of \(K_4\) on the four cycles.

Fix one cycle and a pair \(E\) of fixed points. Their union is an invariant 9-set with exactly three invariant extensions, one for each of the other cycles. For a fixed color their count is congruent to \(\lambda_9=14421\equiv1\pmod7\), so the three extensions use all three colors. It follows that for each fixed point matching, the three cycle matchings give distinct colors. The resulting array is a Latin square of order three. After relabeling its rows, columns and symbols it is the addition table of \(\mathbb Z/3\mathbb Z\). This table also satisfies all the remaining invariant-subset congruences.

## Orbits for the two largest candidate groups

For a cyclic point group of order 15, let \(a_i\) be its number of orbits of size \(i\), where \(i=1,3,5,15\). The elements of orders five and three both fix two points, so \(a_1+3a_3=a_1+5a_5=2\). Thus there are two singleton point orbits and two regular point orbits of size 15. The same calculation on the colors gives two singleton color orbits and one regular orbit of size 15.

For the nonabelian group of order 21, write \(a_i\) for the number of orbits of size \(i=1,3,7,21\). An element of order seven fixes the size-one and size-three orbits pointwise. An element of order three fixes each singleton and exactly one point in each size-seven orbit, and none in the other orbits. The latter assertion follows because the size-seven action is the coset action of a Sylow 3-subgroup, equivalently the usual affine action of \(C_7\rtimes C_3\) on seven points. From the point cycle types there are four fixed points for order seven and two for order three. Therefore
\[
a_1+3a_3=4,\qquad a_1+a_7=2,\qquad
a_1+3a_3+7a_7+21a_{21}=32.
\]
The unique solution has one point orbit of each size. From the color types the corresponding fixed-point counts are three and two, on 17 colors. The unique color orbit sizes are \(3,7,7\). These conclusions concern group actions of a hypothetical coloring.

The [checker](verify-fixed-block-designs.py) uses integer counts to verify each displayed fixed-block pattern against every invariant-subset constraint.
