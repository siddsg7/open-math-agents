# Distinct distances in concentric regular polygons

Every union of two concentric regular polygons determines at least \(\lfloor n/2\rfloor\) distinct positive distances, where \(n\) is the number of distinct vertices in the union. This holds for arbitrary polygon orders, radii and relative rotations, including configurations with collinear triples. It proves the global distance bound in this family of Erdős Problem 1082. The unrestricted problem remains open. [Erdős Problem 1082](https://www.erdosproblems.com/1082)

For \(k\) concentric regular \(m\)-gons with pairwise distinct radii, the number of distances is at least

\[
\binom{k+1}{2}\left\lfloor \frac m2\right\rfloor
-\binom{\binom{k+1}{2}}{2}\left(8+8m^{2/3}\right).
\]

In particular, the minimum for two equal-order polygons on distinct circles is \(3m/2+O(m^{2/3})\), uniformly in the radii and rotations. The upper bound for this minimum follows by taking a relative rotation of \(\pi/m\) and counting the three distance lists below.

## Intersection of two distance lists

We count squared distances, which preserves the number of distinct distances. Consider lists of the form \(a-b\cos x\) and \(a'-b'\cos y\), with \(b,b'>0\), \((a,b)\ne(a',b')\). Take angles \(x,y\) in \([0,\pi]\) from translated grids of mesh \(2\pi/M\) and \(2\pi/N\), respectively. There are at most

\[
2+2S^{2/3},\qquad S=(M+N)/2,
\tag{1}
\]

common squared distances. A sharper bound for integer \(S\) is \(2+B(S)\), where \(B(S)\) is the largest number of entries of total weight at most \(S\) in the multiset containing two copies of each positive primitive integer vector \((u,v)\), with weight \(u+v\). Here primitive means \(\gcd(u,v)=1\).

Indeed, a common distance determines a grid point on the increasing graph

\[
y=\arccos(A+B\cos x),\qquad A=(a'-a)/b',\quad B=b/b'>0.
\]

The graph's domain in \([0,\pi]\) is an interval. If it is empty or a singleton the bound follows directly. On the open interior of a nondegenerate domain, the sign of the second derivative is the sign of

\[
(1-A^2-B^2)z-AB(1+z^2),\qquad z=\cos x.
\]

When \(A\ne0\), the quadratic's two roots, if real, have product 1. At most one distinct root lies in \((-1,1)\). When \(A=0\) the expression is linear, with a nonzero coefficient because the identical-list case \(A=0,B=1\) is excluded. Thus the graph can be divided into at most two strictly convex or strictly concave arcs. A grid point at the division may be assigned to either arc.

In grid coordinates, the successive increments along each arc are positive integer vectors with strictly ordered slopes. Divide an increment by the greatest common divisor of its coordinates. The resulting primitive directions are distinct within an arc, so each appears at most twice in both arcs combined. Their total weight is at most \(S\): the actual increments use at most \(M/2\) units in the horizontal grid and \(N/2\) in the vertical grid, and reducing to primitive directions only decreases the weight. This proves the sharper bound, allowing the first grid point of each arc separately. This use of successive directions is the elementary lattice-point argument of Jarník. [Jarník's 1926 paper](https://dmlcz-proxy.ics.muni.cz/handle/10338.dmlcz/500690)

For (1), set \(T=\lceil S^{1/3}\rceil\). Each arc has at most \((T-1)(T-2)/2\) positive directions of integral weight less than \(T\) even if primitiveness is ignored. There are at most \(S/T\) heavier directions across both arcs. Since \((T-1)(T-2)\le S^{2/3}\) and \(S/T\le S^{2/3}\), the claim follows.

## Applying the bound to concentric polygons

For orders \(m\) and \(l\), the angular differences between the two polygons form a translated regular grid of size \(L=\operatorname{lcm}(m,l)\) modulo \(2\pi\). If the translation is not an integer multiple of \(\pi/L\), taking cosines is injective on that grid. Otherwise it gives the same cosine list as the grid of angles \(j\pi/L\) in \([0,\pi]\), with \(j\) even or odd according to the translation. Each such list has at least \(\lceil L/2\rceil\) entries. The within-polygon list for order \(m\) has \(\lfloor m/2\rfloor\) entries. Both lists are strictly increasing in the represented angle when interpreted as squared distances.

For distinct radii the within- and cross-polygon parameters \((a,b)=(R_i^2+R_j^2,2R_iR_j)\) are distinct for distinct unordered pairs of the indicated radii. The two numbers determine the unordered pair of squared radii via its sum and product. For \(k\) polygons of order \(m\), each cross-polygon angular grid can be folded into \([0,\pi]\) as at most two grids of mesh \(2\pi/m\). Applying (1) to each pair of constituent grids bounds each list intersection by \(8+8m^{2/3}\). Subtracting all pairwise intersections from the sum of the \(k(k+1)/2\) list sizes gives the stated bound for \(k\) polygons.

For two polygons at equal radius, all distinct vertices are on the same circle. Each positive distance from a fixed vertex reaches at most two other vertices, giving at least \(\lceil(n-1)/2\rceil=\lfloor n/2\rfloor\) distances. Hence suppose the radii differ, so \(n=m+l\). If neither order divides the other, write \(m=g a\), \(l=g b\) with \(g=\gcd(m,l)\) and distinct coprime \(a,b\ge2\). Then \(ab\ge a+b\), so \(L\ge m+l\), and the cross distances suffice. If one order divides the other, \(L=\max(m,l)\). For nonexceptional relative rotations the \(L\) cross distances again suffice. It remains to consider the two angular grids described above when one order divides the other.

For equal orders \(m=l\), the three lists have at least \(m+\lfloor m/2\rfloor\) entries in total. Each pair intersects in at most \(2+2m^{2/3}\), by (1) on the two single grids. For \(m\ge2197=13^3\), subtracting the three intersection bounds leaves at least \(m\) squared distances. This also proves the sharper leading term \(3m/2\) for equal orders, since the nonexceptional rotations have an even larger cross list and satisfy the same leading bound by applying (1) after folding that list into two grids.

For unequal orders with the smaller dividing the larger, the larger order is \(L\) and the smaller is at most \(L/2\). The list within the larger polygon and the cross list have at least \(L\) entries in total. Subtracting one intersection bound leaves at least \(L-2-2 L^{2/3}\), which is at least \(3L/4\) for \(L\ge729=9^3\). This is enough for \(\lfloor(m+l)/2\rfloor\).

## Exact verification below the analytic cutoffs

Run `python3 erdos1082-two-rings.py` with Python 3.10 or later. The script uses only the standard library and no floating-point arithmetic. For each order below the analytic cutoffs it first evaluates \(B(S)\) by listing primitive vectors in increasing order of weight. This leaves 292 equal-order pairs up through order 299 and 54 unequal-order pairs up through larger order 84. It checks both exceptional rotations for each pair and exchanges the inner and outer orders when they differ. This gives 800 radius families.

Normalize the outer radius to 1 and let the inner radius be \(r\in(0,1)\). The three squared-distance lists have entries \(a_i=2-2\cos x_i\), \(r^2a'_j\), and \(1+r^2-2r\cos y\). Within a list, entries are injective at every allowed radius. Within-outer versus within-inner collisions can occur only at \(r=\sqrt{a_i/a'_j}\). Outer versus cross collisions are roots of \(r^2-2r\cos y+1-a_i=0\), and inner versus cross uses the same quadratic with \(1/r\) and \(a'_j\). Exact endpoint roots at 0 and 1 are removed using factorizations. Machin's identity and Taylor's formula give outward rational intervals for the cosines. Fixed-point integer operations with outward rounding then enclose every candidate radius.

For any given radius, form a graph whose vertices are the individual list entries. Join two entries if an interval for a collision between them contains the radius. Actual equalities occur only along edges of this graph. Its component count therefore lower-bounds the number of distinct squared distances, even when rounding makes two intervals overlap unnecessarily. The script sweeps the interval starts, keeping all intervals that contain the current start. This suffices because edges can only disappear between successive starts. It checks that the component count always reaches the required \(\lfloor(m+l)/2\rfloor\).
