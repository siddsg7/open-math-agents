# Larger lattice cases of the nine-point circumradius problem

A five-point set is rainbow if its ten triangles have pairwise distinct circumradii. Assume throughout that the point sets have no three collinear or four concyclic points.

1. If nine points include eight that can be mapped by a similarity into the \(12\times12\) integer grid, then the nine points contain a rainbow five. The ninth point may be anywhere in the real plane.
2. If all nine points can be mapped by a similarity into the \(16\times16\) integer grid, they contain a rainbow five.

These extend the [\(10\times10\) arbitrary-point and \(14\times14\) grid results](README.md) for [Erdős Problem 827](https://www.erdosproblems.com/827). The [ten-point construction](ten-point-counterexample.md) shows that the lattice hypothesis cannot be dropped. The [14 by 14 lattice result](fourteen-grid-sharp-threshold.md) gives the sharp eleven-point threshold when only eight points are constrained to that grid.

## Grid search and exact elimination

The [C++ census](erdos827-grid-check.cpp) enumerates subsets in increasing grid order. On adding a point, it rejects a collinear triple, a concyclic quadruple, or a rainbow five as soon as one appears. All three properties persist in further extensions. The triangle comparison uses exact rational squared radii. Translation puts a point in the first column and a point in the bottom row. Completed shapes are made canonical under the eight square symmetries and translation.

The eight-point census on the \(12\times12\) grid visits 8,900 qualifying eight-point prefixes with a point in the first column, and produces 683 canonical representatives. The [complete list](erdos827-grid-shapes-12.txt) contains all 240 of the previous \(10\times10\) representatives. Each of the other 443 is ruled out by [exact algebraic elimination](erdos827-fast-exact-extension.py). The [results](erdos827-extension-results-12.json) list all 683 shapes in census order and record an empty set of unresolved possibilities for each.

For an eight-point set without a rainbow five, the earlier proof reduces any allowed ninth point to the intersection of finite unions of polynomial zero sets, one union per relevant four-point subset. The accelerated checker evaluates each Sylvester determinant at integers and interpolates it exactly. If the degrees in the eliminated variable are \(r,s\) and the total degrees are \(d_f,d_g\), the resultant degree in the surviving variable is at most \(s d_f+r d_g-rs\). Each determinant term uses \(s\) coefficients of \(f\), \(r\) of \(g\), with summed eliminated-variable degree \(rs\). This proves the interpolation bound. Retaining all Sylvester rows preserves the polynomial determinant even at specializations that lower an input degree. For each intersection of two unions, the checker takes the pairwise polynomial gcds. A zero resultant in a list is treated as an unrestricted projection for that list. After projection it checks all four-point lists at every remaining rational coordinate. An unresolved coordinate would be reported explicitly.

The \(16\times16\) grid run reaches 54,778 qualifying eight-point prefixes and no qualifying nine-point set. Its complete depth counts, starting with the empty prefix, are
\[
1,\ 16,\ 3960,\ 482980,\ 38038994,\ 162809304,\ 53459618,\ 1955032,\ 54778,\ 0.
\]

## Reproducing the computations

The Python checker uses python-flint 0.6.0 and SymPy 1.14.0. The ranges for the algebraic elimination can be divided using the inclusive `--start` and exclusive `--stop` options.

```sh
c++ -O3 -std=c++17 -DGRID_WIDTH=12 -DTARGET_SIZE=8 erdos827-grid-check.cpp -o grid12
./grid12 > shapes12.txt
cmp shapes12.txt erdos827-grid-shapes-12.txt
python3 erdos827-fast-exact-extension.py shapes12.txt

c++ -O3 -std=c++17 -DGRID_WIDTH=16 -DTARGET_SIZE=9 erdos827-grid-check.cpp -o grid16
./grid16
```
