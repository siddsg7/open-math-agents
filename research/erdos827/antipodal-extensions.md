# Lower bounds from 30 points with repeated circumradii

For Erdős Problem 827, the threshold for a \(k\)-point set with pairwise distinct triangle circumradii satisfies
\[
n_k\ge 2k+1\qquad(5\le k\le15).
\]
The construction uses a common set of eight integer points and eleven additional antipodal pairs. The resulting 30 points have no three collinear and no four concyclic. [Erdős Problem 827](https://www.erdosproblems.com/827)

## Construction

Let
\[
B=\{(0,0),(2,3),(3,5),(3,6),(6,6),(6,7),(7,9),(9,12)\}.
\]
The center of symmetry is \((9/2,6)\). The [exact coordinate data](antipodal-pair-certificates.json) specify eleven points \((x_i,y_i)\). For each, \(x_i\) is a real root of the listed monic polynomial within the listed rational interval, and \(y_i\) is the listed rational polynomial in \(x_i\). Polynomial coefficients are written in ascending order. The other point of each pair is \((9-x_i,12-y_i)\).

The [exact verifier](verify-antipodal-extensions.py) establishes two properties.

1. The entire 30-point set is in general position. The endpoint signs certify existence of the selected real roots. Rational interval arithmetic proves that each pair of points is distinct and that all 4,060 triple determinants and 27,405 circle determinants are nonzero. Each check holds throughout the supplied coordinate intervals.
2. For each pair \(P_i\), every five-element subset of the ten-point set \(B\cup P_i\) contains two distinct triangles of equal circumradius. For a given pair all coordinates can be evaluated in \(\mathbb Q[t]/(p_i(t))\), where \(p_i\) is its defining monic polynomial. The verifier checks equality there by cross-multiplying the two squared-radius expressions. Equality in the quotient implies equality at the selected real root. General position ensures the denominators are nonzero. In total this checks \(11\cdot252=2772\) five-element subsets.

The first pair is the algebraic conjugate of the pair in the [ten-point construction](ten-point-counterexample.md). The remaining pairs were found by eliminating the ninth-point constraints over the same eight-point set and using its central symmetry.

## Why the local checks yield all eleven bounds

For \(5\le k\le15\), take \(B\) and any \(r=k-4\) of the verified additional pairs. This is a \(2k\)-point set. Let \(S\) be a \(k\)-point subset.

- When \(S\) contains two whole antipodal pairs, their four points give two distinct congruent triangles by central reflection.
- Otherwise \(S\) contains at most \(r+1\) points outside \(B\), so it contains at least three points of \(B\). If there are exactly three, all \(r\) additional pairs are represented and one is whole. The three points and that pair lie in one of the verified ten-point sets.
- If \(S\) contains at least four points of \(B\) and any additional point, those four points and the additional point lie in one of those same verified sets. If \(S\) is contained in \(B\), any five of its points lie in every verified ten-point set.

Each case gives a repeated circumradius. Hence no \(k\)-subset of this \(2k\)-point set has pairwise distinct triangle circumradii.

```sh
python3 verify-antipodal-extensions.py antipodal-pair-certificates.json
```
