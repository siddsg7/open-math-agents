# A uniform bound for collisions between concentric-polygon distance lists

Consider regular polygons on distinct circles with a common center. Their orders, radii and rotations can be arbitrary. The number of common squared distances from two different unordered pairs of radii is at most 44, independent of the polygon orders. Here a within-circle distance list uses the same radius twice. If one list has a rational angular offset in units of \(\pi\), the bound is 23. If both do, the bound is 12.

This replaces the order-dependent collision estimate in the [previous concentric-polygon result](README.md). It gives the main term for \(k\) equal-order polygons with a bounded error for fixed \(k\), and it bounds the deficit in the number of distances seen from each vertex. The general first question of [Erdős Problem 1082](https://www.erdosproblems.com/1082) remains open.

## A number-theoretic intersection bound

Consider two sets of values of the form
\[
a-b\cos(\alpha+2\pi j/m),\qquad
a'-b'\cos(\beta+2\pi h/m'),
\]
with \(b,b'>0\) and \((a,b)\ne(a',b')\). Let \(u=e^{i\alpha}\), \(v=e^{i\beta}\). Every collision gives a point with both coordinates roots of unity on
\[
f(x,y)=a-a'-\tfrac b2(ux+u^{-1}x^{-1})
                  +\tfrac{b'}2(vy+v^{-1}y^{-1})=0.
\]
Different common values use disjoint sets of such points. The Newton polygon is the diamond with vertices \((1,0),(0,1),(-1,0),(0,-1)\), of area two.

Beukers and Smyth's theorem in §4.1 gives at most \(22\) times the area many points with both coordinates roots of unity unless \(f\) has a binomial factor \(x^i y^j-\omega\) for some root of unity \(\omega\) and integers \(i,j\) with \((i,j)\ne(0,0)\). Such a factor implies that \(f\) vanishes identically on a curve parametrized by \(x=\xi t^r,y=\eta t^s\), for nonzero constants \(\xi,\eta\) and integers \(r,s\) with \((r,s)\ne(0,0)\). Indeed, choose a point on the binomial curve and take \((r,s)\) in the kernel of \((i,j)\).

After this substitution, if one of \(r,s\) is zero, the two terms with exponents from the other variable cannot cancel. If both are nonzero and \(|r|\ne|s|\), again there are uncancelled monomials. If \(|r|=|s|\ne0\), cancellation forces the constant \(a-a'\) to vanish. The products of the paired coefficients must agree, so \(b^2/4=b'^2/4\). Positivity gives \(b=b'\), contradicting the hypothesis. Thus no excluded factor occurs, and there are at most 44 collisions between distinct values. [Beukers and Smyth, *Cyclotomic points on curves*](https://www.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf)

Suppose \(\alpha/\pi\) is rational. For a fixed common value with an \(x\)-solution, the substitution \(x\mapsto u^{-2}x^{-1}\) gives another root-of-unity solution, since \(u^{-2}\) is a root of unity. It is distinct except at \(a-b\) and \(a+b\). The second solution counts towards the bound of 44 whether or not it belongs to the original grid, as the theorem applies to all roots of unity. At most two common values have a singleton on the first side. If there are \(q\) common values, the torsion count is at least \(2q-2\), giving \(q\le23\).

If both offsets are rational, each interior common value has at least four torsion points from the independent involutions. Only the endpoints of the intersection of \([a-b,a+b]\) and \([a'-b',a'+b']\) can be exceptional, so there are at most two exceptions. The torsion count is at least \(4q-6\). Thus \(q\le12\).

## Consequences for regular polygons

Let \(r_1,\ldots,r_k>0\) be the distinct radii and \(m_i\ge3\) their polygon orders. For radii \(r_i,r_j\) the squared distances use \(a=r_i^2+r_j^2\) and \(b=2r_i r_j\). The unordered pair of squared radii is recovered as the roots of \(T^2-aT+b^2/4=0\). Hence the collision bounds apply to every pair of different distance lists.

The list within circle \(i\) has exactly \(\lfloor m_i/2\rfloor\) positive distances. The angle differences between circles \(i\) and \(j\) form a translated grid of size \(\operatorname{lcm}(m_i,m_j)\), because the groups of \(m_i\)-th and \(m_j\)-th roots of unity together generate the group of that order. Each cosine value has at most two angles modulo the full period. Thus there are at least \(\lceil \operatorname{lcm}(m_i,m_j)/2\rceil\) distances between the two circles. With \(p=\binom k2\), summing the list sizes and subtracting the upper bounds on their pairwise intersections gives
\[
\#\{\text{distinct positive distances}\}\ge
\sum_i\left\lfloor\frac{m_i}{2}\right\rfloor+
\sum_{i<j}\left\lceil\frac{\operatorname{lcm}(m_i,m_j)}{2}\right\rceil
-12\binom k2-23kp-44\binom p2.
\]
The improvement to 12 applies to pairs of within-circle lists, and 23 applies when exactly one list is within a circle. Additional rational offsets can only strengthen the estimate.

In particular, for \(m_i=m\) and fixed \(k\) the minimum number of distances equals
\[
\binom{k+1}{2}\frac m2+O_k(1).
\]
The lower bound holds for every choice of radii and rotations. For the upper bound align the starting angles of all polygons. Each cross list then has at most \(\lfloor m/2\rfloor+1\) values and each within-circle list has \(\lfloor m/2\rfloor\).

For a specified vertex on circle \(i\), the within-circle list is unchanged. Its angle differences to circle \(j\ne i\) form a translated grid of size \(m_j\), so each gives at least \(\lceil m_j/2\rceil\) values. The same collision bounds give at least
\[
\left\lfloor\frac{m_i}{2}\right\rfloor+
\sum_{j\ne i}\left\lceil\frac{m_j}{2}\right\rceil
-23(k-1)-44\binom{k-1}{2}
\]
distinct distances at that vertex. For two equal-order polygons this is at least \(m-23\) at every vertex. If their relative rotation is rational in units of \(\pi\), it is at least \(m-12\).
