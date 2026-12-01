# No nine-point circumradius obstruction on the 20 by 20 grid

Every nine-point set in general position that can be mapped by a similarity into the \(20\times20\) integer grid contains a five-point subset whose ten triangle circumradii are distinct. General position excludes collinear triples and concyclic quadruples. This extends the [18 by 18 grid census](grid-through-18.md) for [Erdős Problem 827](https://www.erdosproblems.com/827).

The [exact C++ checker](erdos827-grid-check-candidate-sets.cpp) adds grid points in increasing order. It rejects any partial set containing a collinear triple, a concyclic quadruple, or a five-set with pairwise distinct circumradii. Those exclusions persist upon extension. Translation puts the first selected point in the first column for a representative of every allowable set. Squared circumradii are compared as reduced integer ratios.

The complete counts by depth are
\[
1,\ 20,\ 7790,\ 1502456,\ 189102174,\ 774934136,\ 254458780,\ 10275736,\ 205278,\ 0.
\]
All 205,278 surviving eight-point prefixes were tested for grid extensions. The [ten-point construction](ten-point-counterexample.md) shows that the grid constraint matters when arbitrary real points are allowed.

```sh
c++ -O3 -std=c++17 -DGRID_WIDTH=20 -DTARGET_SIZE=9 erdos827-grid-check-candidate-sets.cpp -o grid20
./grid20
```
