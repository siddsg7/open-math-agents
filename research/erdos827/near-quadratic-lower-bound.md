# A near-quadratic lower bound for the circumradius problem

For Erdős Problem 827, with no three points collinear and no four concyclic, there is an absolute constant \(c>0\) such that, for all sufficiently large \(k\),
\[
n_k\ge c k^2\left(\frac{\log\log k}{\log k}\right)^2.
\]
The construction uses a lattice sphere and an Erdős–Turán bound for Sidon subsets of a lattice ball. The earlier paraboloid construction bounds a Sidon subset by counting all differences in a projected configuration. Here the lattice ball is enlarged only enough to count short differences. [Erdős Problem 827 and the earlier lower bound](https://www.erdosproblems.com/forum/thread/827) · [Cilleruelo, *Sidon sets in \(\mathbb N^d\)*](https://matematicas.uam.es/~franciscojavier.cilleruelo/Preprints/Sidon%20in%20Nd.pdf)

## Sidon subsets of a high-dimensional ball

Write \(b_d=\operatorname{vol}(B_d(\sqrt d))\), where \(B_d(R)\) is the closed Euclidean ball of radius \(R\) in \(\mathbb R^d\). Unit cubes centered at integer points give
\[
b_d(v-1/2)^d\le|B_d(v\sqrt d)\cap\mathbb Z^d|\le b_d(v+1/2)^d\qquad(v\ge1/2).
\tag{1}
\]
The same cube argument gives the upper bound for every nonnegative \(v\). We use \(2^d\le b_d\le C_0^d\) for an absolute \(C_0\). The lower bound follows from the inscribed cube. For the upper bound, integrate \(e^{-\|x\|^2/2}\) on \(\mathbb R^d\) and use its lower bound \(e^{-d/2}\) on \(B_d(\sqrt d)\).

Fix \(r\ge d\), put \(V=b_dr^d\), and let \(S\subset B_d(r\sqrt d)\cap\mathbb Z^d\) have all its ordered nonzero differences distinct. Let \(M=|S|\), \(u=\sqrt r+1\), and \(T=B_d(u\sqrt d)\cap\mathbb Z^d\). By (1),
\[
|T|\ge b_d(u-1/2)^d\ge\sqrt V.
\]
For each \(s\in S\), at least half the \(t\in T\) satisfy \(s\cdot t\le0\), by symmetry. The corresponding sums \(s+t\) belong to
\[
\Omega=B_d\bigl(\sqrt{d(r^2+u^2)}\bigr)\cap\mathbb Z^d.
\]
Since \(u^2\le4r\) for \(r\ge1\), (1) gives
\[
|\Omega|\le b_d(r+5/2)^d\le e^{5/2}V.
\]
Let \(a(z)\) be the number of representations \(z=s+t\) with \(s\in S\), \(t\in T\). On the diagonal there are \(M|T|\) ordered pairs of identical representations. For each \(t\ne t'\), the difference \(t'-t\) identifies at most one ordered pair \(s,s'\) with \(s+t=s'+t'\). Therefore
\[
\sum_z a(z)^2\le M|T|+|T|^2.
\]
Cauchy–Schwarz on \(\Omega\) now gives
\[
\frac{M^2|T|^2}{4}\le |\Omega|\sum_z a(z)^2,
\qquad
M^2\le 4e^{5/2}V(1+M/\sqrt V).
\]
In particular, \(M<100\sqrt V\).

## A lattice sphere with many points

For \(d\ge20\), consider the integer points with squared norm between \((d-10)r^2\) and \(dr^2\). By (1) the outer ball contains at least
\[
b_d(r-1/2)^d\ge (1-1/(2d))^d V\ge \tfrac12 V
\]
points. The inner ball contains at most
\[
b_d\left(r\sqrt{1-10/d}+1/2\right)^d
\le b_d\left(r(1-9/(2d))\right)^d\le e^{-9/2}V.
\]
The inequality uses \(r\ge d\) and \(\sqrt{1-y}\le1-y/2\). Thus at least \(V/3\) integer points lie in the annulus. If \(r\) is integral, the squared norms take at most \(10r^2+1\) values. Some sphere contains a set \(X\) of at least \(V/(33r^2)\) lattice points. No line meets that sphere in more than two points.

## Projection to the plane and the choice of parameters

A generic affine projection of \(X\) to the plane is injective and puts it in general position. For each triple, the collinearity determinant is a nonzero polynomial in the projection coefficients because the source triple is noncollinear. For a quadruple of affine dimension three, an affine map can assign arbitrary planar images to its four points. For a quadruple of affine dimension two, put the first three points at \((0,0),(1,0),(0,1)\) in affine coordinates and the fourth at \((a,b)\), with \(ab\ne0\). With a positive definite inner product matrix \(Q\), concyclicity of these four points is equivalent to
\[
(a^2-a)Q_{11}+2abQ_{12}+(b^2-b)Q_{22}=0.
\]
Varying \(Q_{12}\) shows that this condition is also avoidable. Thus each exclusion is the zero set of a nonzero polynomial, and the finite union of these zero sets is proper.

A subset of the projection with all triangle circumradii distinct lifts to a Sidon subset of \(X\). Indeed, two equal nonzero ordered differences would have four distinct endpoints because no three points of \(X\) are collinear. Their equal difference relation projects to a parallelogram, and its centrally reflected triangles are congruent. By the preceding Sidon bound, the projection has no rainbow \(k\)-point subset whenever \(V\le (k/100)^2\).

Choose \(d\) maximal with \(b_dd^d\le(k/100)^2\), and choose the maximal integer \(r\ge d\) with \(b_dr^d\le(k/100)^2\). Since \((1+1/r)^d\le e\), maximality of \(r\) gives \(V>(k/100)^2/e\). Maximality of \(d\) gives \(b_dr^d<b_{d+1}(d+1)^{d+1}\), and the bounds \(2^j\le b_j\le C_0^j\) show \(r=O(d)\) and \(d\asymp\log k/\log\log k\). Hence the projection gives a counterexample of size
\[
|X|\ge \frac{V}{33r^2}\gg k^2\left(\frac{\log\log k}{\log k}\right)^2.
\]
