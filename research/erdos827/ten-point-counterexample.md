# Ten points with no five distinct-circumradius subset

For Erdős Problem 827, the planar threshold satisfies \(n_5\ge 11\). The following ten points have no collinear triple, no concyclic quadruple, and no five-point subset whose triangle circumradii are pairwise distinct. Write \(s=\sqrt{55}\). Take
\[
(0,0),\ (2,3),\ (3,5),\ (3,6),\ (6,6),\ (6,7),\ (7,9),\ (9,12),
\quad(-19+s,6-3s),\quad(28-s,6+3s).
\]
The last two points are reflections of one another in the common center \((9/2,6)\). The eight integer points arise as one of the admissible shapes in the \(14\times14\) lattice census. [Erdős Problem 827](https://www.erdosproblems.com/827)

## Exact verification

The [standalone Python verifier](verify-ten-point-counterexample.py) uses the integer-pair model of \(\mathbb Z[s]\) with \(s^2=55\). A pair represents zero exactly when both coefficients are zero, since \(55\) is not a square. For points \(A,B,C,D\), put \(u=B-A\), \(v=C-A\), \(w=D-A\) and write \([u,v]\) for the planar determinant. It checks the following finite lists.

- Each of the 120 triples has \([u,v]\ne0\).
- Each of the 210 quadruples has \(\lVert u\rVert^2[v,w]-\lVert v\rVert^2[u,w]+\lVert w\rVert^2[u,v]\ne0\). This is the determinant of the three rows with entries \(x,y,x^2+y^2\) after translation by \(-A\), up to sign. A zero determinant would put the four points on a common circle, given noncollinearity.
- For each of the 252 five-point subsets, the verifier finds two distinct triples with the same ratio \(\lVert u\rVert^2\lVert v\rVert^2\lVert v-u\rVert^2/[u,v]^2\). The ratio is four times squared circumradius. The equality test cross-multiplies in \(\mathbb Z[s]\) and both denominators are nonzero by the first check.

The proof consists of the displayed coordinates, the determinant and circumradius identities, and the finite exact check. Adding \(k-5\) points in general position gives \(n_k\ge k+6\) for every \(k\ge5\). Indeed, any \(k\)-subset of the enlarged set contains at least five of the original ten points.

```sh
python3 verify-ten-point-counterexample.py
```
