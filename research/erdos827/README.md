# Nine-point circumradius obstructions from lattice subsets

A five-point set is called rainbow if its ten triangles have distinct circumradii. Throughout, the ambient point set has no collinear triple and no concyclic quadruple.

Every nine-point set containing eight points that can be carried by a similarity into the \(10\times10\) integer grid has a rainbow five-point subset. The ninth point can have arbitrary real coordinates. The proof exhaustively generates the eight-point configurations that lack a rainbow five, then uses exact elimination to rule out a ninth-point extension for each of the 240 representatives. The result concerns the stated lattice-subset family, while the unrestricted threshold \(n_5\) in Erdős Problem 827 remains open. [Erdős Problem 827](https://www.erdosproblems.com/827)

Every nine-point set that can be carried by a similarity into the \(14\times14\) integer grid also has a rainbow five. This second result follows from a direct exhaustive search on the larger grid.

Sallerk's independent grid census produced the same 240 representatives after translation and square symmetries. Sallerk also considered ninth-point extensions numerically. The extension test here treats all real ninth points exactly. [Prior grid and numerical work](https://github.com/sallerk/erdos-notes/blob/91416d132a251a9eb76dc2a2e8cf58ab05829d53/p827/general/small_k/NOTES.md)

## Exact grid enumeration

The C++ verifier enumerates subsets in lexicographic grid order. An added point is checked against every pair and every triple of points already selected to exclude collinear triples and concyclic quadruples. It also checks every newly created five-point subset for a repeated radius. Every condition is inherited by subsets, so this pruning preserves all sets with the required properties. Triangles are compared by the reduced ratio of the product of their three squared side lengths to the square of their signed double area. The common factor \(1/4\) in squared circumradii is irrelevant to the comparisons.

Integer translations let us take the least horizontal coordinate and the least vertical coordinate to be zero. The search requires the first chosen vertex to be in the first column and retains completed sets with a point in the bottom row. It then uses horizontal and vertical reflections and interchange of axes to select one representative from each orbit. The independent search visits 2,506 qualifying eight-point sets with a point in the first column. The translation and symmetry normalization yields 240 representatives, listed in `erdos827-grid-shapes.txt`.

On the \(14\times14\) grid, the same search visits 24,484 qualifying eight-point sets with a point in the first column. It tests their possible extensions within the grid and reaches zero qualifying nine-point sets. On the \(12\times12\) grid the corresponding counts are 8,900 and zero.

## Exact test for a ninth point

Fix an eight-point set from the census and denote the proposed ninth point by \(p=(x,y)\). Start with every four-point subset \(Q\) whose four circumradii are distinct. If a ninth-point extension lacks a rainbow five, then at least one pair of triangles in \(Q\cup\{p\}\), with at least one triangle using \(p\), must have equal circumradius. This gives a finite list of necessary polynomial equations for each \(Q\). We use all such lists to test the extension. A point that would be allowed geometrically must satisfy at least one equation from each list.

For two triangles sharing a chord with endpoints \(a,b\) and other vertices \(c,d\), equality of radii forces their circumcircles to be reflections across \(ab\). The circles are distinct because four concyclic points are forbidden. Thus, writing \(D(a,b,c)=\det(b-a,c-a)\), a necessary equation is

\[
D(a,b,c)\,(d-a)\!\cdot\!(d-b)+D(a,b,d)\,(c-a)\!\cdot\!(c-b)=0.
\]

Indeed the signed perpendicular component of the circumcenter relative to the midpoint of the chord is proportional to \((c-a)\cdot(c-b)/D(a,b,c)\), with the same proportionality for \(d\), and reflection negates it. For two triangles sharing one vertex, the verifier clears denominators in the equality of their squared circumradii. These denominators are nonzero in an allowable extension. The verifier also records the equations of every line through two old points and every circle through three old points. An allowable extension avoids all these equations, including both-coordinate coincidence with any old point.

Choose one four-point list and factor its polynomials over the rationals. An allowable extension must lie on the zero set of at least one resulting factor \(f(x,y)\), and factors that are lines or circles forbidden above can be discarded. For each remaining factor, and each other list, take the resultants in \(y\) of \(f\) against the equations in the list. A common real solution would make at least one such resultant zero. The product of the nonzero resultants supplies a necessary equation in \(x\) when every resultant in the list is nonzero as a polynomial. A zero resultant contributes no restriction from that list. Taking gcds across lists can only narrow the candidates. For a factor already in \(\mathbb Q[x]\), it gives the initial equation directly.

Every surviving factor in \(x\) is linear in the checked instances. For each rational candidate \(x\), substitute it and repeat the product and gcd operation in the single variable \(y\), retaining the seed factor and testing all other lists. Each irreducible factor still possible for \(y\) divides at least one of the forbidden collinearity or concyclicity equations at that \(x\). Thus no allowable real ninth point remains. At every stage a polynomial may have more zeros than the associated geometric condition. The verifier only claims exclusion when the resulting necessary conditions rule out all allowable points.

## Reproducing the checks

The grid enumeration uses C++17. The extension checker uses Python, SymPy 1.14.0 and python-flint 0.6.0. The grid census and the algebraic elimination both use exact arithmetic.

```sh
c++ -O3 -std=c++17 erdos827-grid-check.cpp -o grid-check
./grid-check > shapes.txt
cmp shapes.txt erdos827-grid-shapes.txt
python3 erdos827-exact-extension.py shapes.txt
c++ -O3 -std=c++17 -DGRID_WIDTH=14 -DTARGET_SIZE=9 erdos827-grid-check.cpp -o grid-check-14
./grid-check-14
```

The checker can also run disjoint index ranges using `--start` and `--stop`. In each output record an empty `unresolved` array reports that all extension possibilities for the configuration have been excluded. The program returns a nonzero exit code if any shape in its range remains undecided.
