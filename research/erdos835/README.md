# Point symmetries of tight Johnson graph colorings

If \(k\ge4\) is divisible by four, a proper \((k+1)\)-coloring of \(J(2k,k)\) has no point permutation of order two that permutes its color classes. In the first unresolved case \(k=16\), the group of point permutations that permute the classes must be trivial, cyclic of order 3, 5, 7, 15 or 17, or the nonabelian group of order 21. These restrictions leave the existence of a coloring open. The point action concerns permutations of the 32 ground points. The map sending every vertex to its complementary 16-set is a separate graph operation. [Erdős Problem 835](https://www.erdosproblems.com/835) [Earlier symmetry work](https://www.erdosproblems.com/forum/thread/835)

## Color counts and complement pairs

The \(k\)-sets containing any given \((k-1)\)-set form a clique of size \(k+1\), so every color occurs once. When \(T\) has size \(t<k\), the number of supersets of \(T\) with any specified color is

\[
  \lambda_t=\frac{1}{k-t}\binom{2k-t}{k-1-t}
           =\frac{1}{k+1}\binom{2k-t}{k-t}.
\]

This counts the \((k-1)\)-sets containing \(T\) inside the colored supersets. For a \(k\)-set \(B\), use inclusion-exclusion on the points of \(B\) to count the colored \(k\)-sets disjoint from \(B\). The terms for subsets of size below \(k\) are their unrestricted counts divided by \(k+1\). When \(k\) is even those terms sum to zero, because the unrestricted count is one and its last term is also one. The last colored term is the indicator of \(B\)'s color. Thus \(B\) and \(B^c\) have the same color, as in the earlier spectral argument. [Erdős problem discussion](https://www.erdosproblems.com/forum/thread/835)

On a \((k-1)\)-set fixed as a set by a point permutation, its action on the colors is conjugate to the point action on the complement. The bijection sends each point of the complement to the color of the set obtained by adjoining that point.

## Excluding involutions

Assume \(k\ge4\) is even and the involution has \(m\) transpositions and \(f=2k-2m\) fixed points. An invariant \((k-1)\)-set can consist of \(j\) pairs and \(k-1-2j\) fixed points. If \(f\ge4\), the interval

\[
  \max(0,(k-f)/2)\le j\le\min(m,(k-2)/2)
\]

contains at least two integers. The resulting invariant sets give different cycle types on their complements, incompatible with a single color permutation. It remains to consider \(f=0,2\).

Write \(h=k/2\). For \(f=0\), let \(T_c\) count the transversals of the \(k\) pairs of color \(c\), and \(U_c\) the unions of \(h\) complete pairs of that color. A transversal is a \(k\)-set with no double occupation. Inclusion-exclusion on doubled pairs uses \(\lambda_{2j}\) for \(j<h\), and the term for \(j=h\) is \((-1)^hU_c\). Summing the constant term over all colors gives

\[
  T_c=\frac{2^k-(-1)^h\binom{k}{h}}{k+1}+(-1)^hU_c.
\]

If the involution moved color \(c\), then \(U_c=0\) because every union of complete pairs is invariant. Also \(T_c=0\) because a transversal is mapped to its complement. The displayed constant is positive, so every color is fixed. If \(4\mid k\), fix any \(h-1\) whole pairs. The colors of their \(k\)-element supersets give \(k+1\) disjoint perfect matchings of \(K_{k+2}\), because each \((k-1)\)-set containing those pairs has exactly one extension of each color. Each matching has odd size \(h+1\) and is invariant under the involution. Each therefore uses an individually fixed edge, but there are only \(h+1\) such edges.

For \(f=2\), denote the fixed points by \(x,y\). The involution fixes exactly one color, as seen from a \((k-1)\)-set made of \(h-1\) complete pairs and \(x\). Let \(T_c\) count the transversals of the \(k-1\) pairs with \(x\) added and \(y\) omitted. Let \(U_c\) count the unions of \(h-1\) complete pairs with both fixed points. Inclusion-exclusion now subtracts the supersets containing \(y\). Its only size-\(k\) term is \((-1)^h U_c\), since the coefficient for doubling \(h-1\) pairs is \((-1)^{h-1}\) and requiring \(y\) contributes an additional minus sign. As before, summing over colors gives

\[
  T_c=\frac{2^{k-1}-(-1)^h\binom{k-1}{h-1}}{k+1}+(-1)^hU_c.
\]

A transversal of the stated form is mapped to a set adjacent to its complement, so its color moves. Every block counted by \(U_c\) is invariant and has the unique fixed color. When \(h\) is even the formula gives strictly positive \(T_c\) for the fixed color, a contradiction. When \(h\) is odd the formula gives \((2^{k-1}-k\binom{k-1}{h-1})/(k+1)<0\) for that color. The inequality holds because \(\binom{k-1}{h-1}\) is the maximum among the \(k\) binomial coefficients in that row and at least one coefficient is smaller. Thus two fixed points are impossible for every even \(k\ge4\). A fixed-point-free involution at \(k\equiv2\pmod4\) would have to fix every color.

## The group for \(J(32,16)\)

For a point permutation of odd prime order \(p\), write \(p^a1^b\) for its cycle type, so \(ap+b=32\). An invariant 15-set consists of \(j\) whole cycles and \(15-jp\) fixed points, whenever \(0\le15-jp\le b\). Its complement has \(a-j\) cycles of length \(p\). The color permutation is fixed across all such choices, so two viable values of \(j\) exclude the type. For \(p=3,5,7,11,13\), this leaves only the rows below. The last column gives the color action dictated by the fixed 15-set.

| Order | Point action after the 15-set test | Color action |
| ---: | --- | --- |
| 3 | \(3^{10}1^2\) | \(3^51^2\) |
| 5 | \(5^61^2\) | \(5^31^2\) |
| 7 | \(7^41^4\) | \(7^21^3\) |
| 11 | \(11^21^{10}\) | \(11^11^6\) |
| 13 | \(13^21^6\) | \(13^11^4\) |
| 17 | \(17^11^{15}\) | \(17^1\) |

Orders 11 and 13 are excluded by adjoining two points to an invariant 14-set consisting of one whole cycle and \(14-p\) fixed points. Each fixed color gives an invariant perfect matching on the remaining 18 points. Those points include, respectively, seven or five fixed points. In an invariant matching a fixed point must be joined to a fixed point, so an odd number is impossible. For any prime \(p>17\), 16 consecutive points on a \(p\)-cycle form a set adjacent to its image, so the color action must be nontrivial. A permutation of 17 colors has no element of that prime order. The trial of these finite cycle types can be replayed with the accompanying Python checker.

Let \(G\) be the group of ground-point permutations that permute the classes. Its action on the colors is faithful. A nontrivial kernel would contain an element of prime order, and every surviving prime type acts nontrivially on colors. The group has odd order by the involution obstruction.

If \(17\mid |G|\), the action on colors is transitive and has prime degree. Burnside's theorem gives a normal Sylow 17-subgroup, since a doubly transitive group on 17 points has even order. The normalizer of a 17-cycle embeds in the affine group of order \(17\cdot16\). Its odd-order subgroup containing a 17-cycle is just cyclic of order 17. [Burnside’s prime-degree theorem](https://arxiv.org/abs/math/0310200) [Normal Sylow formulation](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/JACO/Volume16_1/p318700717h23834.fulltext.pdf)

Otherwise all primes in the group order belong to \(\{3,5,7\}\). For each corresponding Sylow subgroup \(H\), every nonidentity element has prime order. A 25-cycle or 49-cycle cannot act on 17 colors, and the cube of an element of order nine would have a multiple of three 3-cycles, inconsistent with the five required by the table. Since each nonidentity element of \(H\) fixes a constant number \(F\) of colors, the number of orbits is \(F+(17-F)/|H|\). For orders 3, 5 and 7 the values of \(F\) are 2, 2 and 3, so each Sylow subgroup has prime order.

The remaining group order divides 105. An element of order 35 or 21 cannot act on 17 colors with these cycle types. Its prime-order powers would have disjoint supports of sizes 15 and 14, since a cycle of length 35 or 21 is unavailable. A group of order 35 has both Sylow subgroups normal and would contain an element of order 35. In a group of order 105 the possible numbers of Sylow 5- and 7-subgroups are 1 or 21, and 1 or 15, respectively. Both cannot be nonnormal, since their nonidentity elements alone would number 174. If either is normal, the other centralizes it because its automorphism group has order 4 or 6, again giving an element of order 35. A group of order 15 is cyclic by Sylow's theorem, and order 21 can occur only for the nonabelian group \(C_7\rtimes C_3\). This proves the claimed list of necessary possibilities.

## A partial coloring with cyclic order 17

Let the moving points be \(\mathbb Z/17\mathbb Z\) and let the other 15 points form a fixed set \(F\). The vertices with 1, 2, 15 or 16 moving points admit a proper 17-coloring equivariant under translation. The included certificate gives one perfect matching \(M_f\) on the 16 nonzero moving points for each \(f\in F\). The matchings partition the edges of the complete graph on those points, and each matching uses each of the eight nonzero differences up to sign exactly once.

Color \(F\cup\{z\}\) by \(z\). Color \((F\setminus\{f\})\cup\{x,y\}\) by the unique \(t\) such that \(\{x-t,y-t\}\in M_f\). The difference property guarantees uniqueness, and matching edges avoid zero, so \(t\) differs from \(x\) and \(y\). For a fixed \(f\), adjacent vertices must have intersecting moving pairs, which receive different colors because \(M_f\) is a matching. For different \(f\), adjacent vertices have the same moving pair, which cannot receive the same color in two disjoint matchings. Complementing these vertices defines the upper two layers, which have no edges to the lower two. The checker verifies all 4,114 vertices, their 98,192 edges, and the action of translation on the colors. Extending to all intermediate layers remains open.

```sh
python3 erdos835-verify.py
```
