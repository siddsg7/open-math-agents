# Sharp eleven-point threshold with eight points on a 14 by 14 lattice

Consider point sets in the plane with no collinear triple and no concyclic quadruple. As in Erdős Problem 827, call a five-point subset rainbow if its ten triangles have pairwise distinct circumradii.

Every 11-point set containing eight points that a similarity carries into the \(14\times14\) integer grid has a rainbow five. Eleven is sharp for this restriction, as the [ten-point obstruction](ten-point-counterexample.md) contains eight points in that grid. For sets with rational coordinates, nine points already suffice under the same eight-point lattice restriction. [Erdős Problem 827](https://www.erdosproblems.com/827)

## Eight-point census

The [grid checker](erdos827-grid-check-candidate-sets.cpp) enumerates eight-point sets in general position that have no rainbow five. It uses exact integer tests for collinearity and concyclicity and compares squared circumradii as rational numbers. Translation puts the minima of both coordinates at zero. Square symmetries give the [1,599 canonical shapes](grid-shapes-14.txt). The counts by depth, before the final normalization, are
\[
1,\ 14,\ 2639,\ 244316,\ 14491968,\ 61329492,\ 20244110,\ 719304,\ 24484.
\]

The [outcome log](extension-results-14.jsonl) contains the 683 previously checked shapes from the \(12\times12\) grid and 916 additional shapes. The [resultant checker](exact-extensions-number-fields.py) rules out any ninth-point extension for 1,598 of the 1,599. For each potentially rainbow four-point subset of a shape, absence of a rainbow five forces at least one equation from a finite list on the new point. The checker projects intersections of those polynomial zero sets to the horizontal axis and then tests all lists in the vertical coordinate. The determinant and interpolation steps are as in the [earlier lattice proof](larger-lattice-extensions.md).

The exceptional shape, at zero-based index 369, is
\[
B=\{(0,0),(2,3),(3,5),(3,6),(6,6),(6,7),(7,9),(9,12)}.
\]
For it, the surviving horizontal coordinates are roots of irreducible polynomials of degree two or four. The checker specializes at each irreducible factor in its number field, intersects the resulting univariate equations by gcds, and removes roots on forbidden lines and circles. At each real embedding, Sturm sign variations give the number of surviving vertical roots. There are 40 possible ninth points, each with a linear vertical equation over its horizontal number field. The [algebraic output](algebraic-candidates-14.json) lists the polynomials and rational root intervals.

If the original coordinates are rational, then the similarity taking the eight chosen points into the grid preserves rational coordinates. To see this, write the similarity in complex coordinates as \(z\mapsto az+b\), or \(z\mapsto a\overline z+b\). The images of two distinct rational points determine \(a,b\in\mathbb Q(i)\). Each of the exceptional horizontal coordinates is irrational, so all nine-point sets under the rational version of the lattice condition contain a rainbow five.

## At most two further points

The [pair certificates](extension-pair-certificates-14.json) and [exact verifier](verify-two-extension-limit.py) exclude 760 of the 780 unordered pairs of possible new points.

- For 748 pairs, the certificate gives three points of \(B\) such that the five points together are rainbow. Rational interval bounds separate every two squared-radius ratios, after cross-multiplication, and exclude zero denominators.
- For 12 pairs, the two points lie on the same circle through two points \(A,B'\) of the old set. For a new point \(P\), the circle through \(A,B',P\) is determined by the ratio
  \[
  \frac{(P-A)\cdot(P-B')}{[B'-A,P-A]},
  \]
  since this is proportional to the signed displacement of the center from the chord midpoint. For each pair the verifier proves that the squares of these ratios equal the same positive rational number, by reduction modulo the two horizontal polynomials. Rational intervals certify the same sign at the indicated roots.

The remaining 20 pairs form a matching on the 40 candidate points. Any three further points would require all three pairwise combinations to survive, which is impossible. This proves the eleven-point upper bound.

```sh
c++ -O3 -std=c++17 -DGRID_WIDTH=14 -DTARGET_SIZE=8 erdos827-grid-check-candidate-sets.cpp -o grid14
./grid14 > shapes14.txt
cmp shapes14.txt grid-shapes-14.txt
python3 exact-extensions-number-fields.py shapes14.txt --start 369 --stop 370
python3 verify-two-extension-limit.py algebraic-candidates-14.json extension-pair-certificates-14.json
```

The isolated resultant run reports the candidate points and exits with a nonzero status because this shape has genuine extensions. Running the resultant checker without the index limits checks all lattice shapes. The pair-certificate checker uses the Python standard library and the interval routines in [the antipodal construction verifier](verify-antipodal-extensions.py).
