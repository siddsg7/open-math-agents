# Pinned distances on a conic

Let \(P\) be a set of \(n\) distinct points in the Euclidean plane and write \(d_P(p)\) for the number of distinct distances from \(p\) to \(P\setminus\{p\}\).

1. If \(P\) is in convex position on a nondegenerate conic, then some \(p\in P\) has \(d_P(p)\ge \lfloor n/2\rfloor\). At that point every distance occurs at most twice.
2. For any \(P\) on a nondegenerate noncircular conic, the number of ordered triples \((p,q,r)\) of distinct points with \(|p-q|=|p-r|\) is \(O(n^{11/6})\), with an absolute implied constant. Consequently, some \(p\) has \(d_P(p)\ge n-1-O(n^{5/6})\), and the mean of \(d_P(p)\) has the same lower bound. Convex position is unnecessary for this assertion.

The first bound is attained by regular polygons. These conclusions concern the conic subfamily of [Erdős Problem 982](https://www.erdosproblems.com/982).

## 1. A vertex with each distance occurring at most twice

### Ellipses and a class of symmetric ovals

Consider points on the two graphs \(y=\pm g(x)\) on \([-a,a]\), with \(g\) continuous, nonnegative, even, and differentiable on \((-a,a)\). Assume \(g\) is nonincreasing on \([0,a]\) and \(x^2+g(x)^2\) is nondecreasing on that interval. Choose a point of greatest absolute \(x\)-coordinate. Reflect in the axes to write it as \(p=(u,g(u))\) with \(u\ge 0\). Every other point has a coordinate in \([-u,u]\).

For the two branches, the squared distance functions are
\[
D_\pm(x)=(x-u)^2+(\pm g(x)-g(u))^2.
\]
When \(0\le x<u\), half the derivative is
\[
x-u+(g(x)\mp g(u))g'(x)\le x-u<0
\]
because \(g(x)\ge g(u)\) and \(g'(x)\le 0\). When \(-u<x<0\), write \(s=-x\). Monotonicity of \(s^2+g(s)^2\) gives \(-g(s)g'(s)\le s\). By evenness the product term in the derivative is at most \(2g(s)(-g'(s))\), so half the derivative is at most \(-s-u+2s=s-u<0\). Thus \(D_\pm\) are each strictly decreasing on \([-u,u]\) by continuity. If \(u=0\), there are at most two points and the bound follows directly. A point lying on both graphs is a single point.

For an ellipse with semiaxes \(a\ge b>0\) take \(g(x)=b\sqrt{1-x^2/a^2}\). Then \(x^2+g(x)^2=b^2+(1-b^2/a^2)x^2\), so the hypotheses hold, including for a circle. At \(p\) there are at most two points per distance. The same proof applies, for instance, to \(g(x)^2=\sum_{j=1}^m c_j(a^{2j}-x^{2j})\) with \(c_j\ge0\), at least one positive coefficient, and \(\sum_j j c_j a^{2j-2}\le1\).

The choice of vertex matters. On \(x^2/3+y^2=1\), the point \((0,1)\) is at squared distance \(35/8\) from each of the four points with \(y=-1/4\) or \(y=-3/4\), taking both signs of \(x\) for each height.

### Parabolas and hyperbolas

For finitely many points on the graph of a convex function \(g\), choose \(p=(u,g(u))\) at which the sampled height \(g(u)\) is minimal. Along the sampled points to either side of \(u\), the heights are nondecreasing as one moves away from \(u\). In fact, if \(t\) lies between \(u\) and \(s\), convexity gives \(g(t)\le\max(g(u),g(s))=g(s)\) for the two sampled points \(t,s\). The horizontal distance strictly increases in this order and the vertical distance is nondecreasing. Thus a distance from \(p\) occurs at most once on each side. Reflecting the graph gives the same conclusion for a concave function. This treats parabolas and point sets on a single branch of a hyperbola.

For a hyperbola with points on both branches, rotate and translate to \(y=\pm f(x)\) with \(f(x)=b\sqrt{1+x^2/a^2}\). Suppose three points \((x_i,f(x_i))\) lie on the upper branch, with \(x_1<x_2<x_3\). A supporting line of the set through the middle point cannot be vertical. It cannot place all three points on or below it, since the secant between the outer two lies strictly above the middle point at \(x_2\). For all three points to lie on or above the line, its slope \(s\) must lie between the two successive secant slopes. Therefore \(|s|<b/a\) by the mean value theorem. The intercept \(f(x_2)-s x_2\) is positive since \(f(x)>(b/a)|x|\) everywhere. It follows that the line lies strictly above every point of the lower branch, which contradicts its being a supporting line. By reflection the same holds for three points on the lower branch. A set in convex position using both branches therefore has at most four points. For four points some vertex sees two distinct distances, since four planar points cannot be pairwise equidistant. For smaller sets the distance multiplicity is at most two automatically.

## 2. Almost all distances from a suitable vertex on a noncircular conic

Use the balanced case of Raz, Sharir and de Zeeuw's [Elekes–Szabó theorem](https://arxiv.org/abs/1504.05012), Theorem 1.1. For a fixed-degree irreducible \(F\in\mathbb C[x,y,z]\) with all three partial derivatives nonzero as polynomials, the theorem bounds the number of zeros on three \(n\)-element sets by \(O(n^{11/6})\), with constant depending only on degree, unless outside a one-dimensional algebraic subset the surface has a local analytic description
\[
\phi_1(x)+\phi_2(y)+\phi_3(z)=0
\]
with locally invertible univariate functions. The following computations exclude this form for the equidistance surface. The [companion exact checker](verify.py) verifies the squared-distance identities and the arc-length coefficients.

### The equidistance polynomial is irreducible

For a parabola, a Euclidean similarity puts the curve in the form \(Q(t)=(t,t^2)\). Subtract squared distances from \(Q(x)\) to \(Q(y)\) and \(Q(z)\), and divide by \(y-z\). The result is
\[
F(x,y,z)=(y+z)(1+y^2+z^2-2x^2)-2x.
\]
Writing \(v=y+z\) and \(w=y-z\), its discriminant as a quadratic in \(x\) is \(4((1+v^2)^2+v^2 w^2)\). In the polynomial ring in \(w\) over \(\mathbb C(v)\), the quadratic in parentheses has two simple roots over the algebraic closure. It is thus not a square in \(\mathbb C(v,w)\). The constant linear coefficient \(-2\) makes \(F\) primitive as a polynomial in \(x\), so Gauss's lemma gives irreducibility in \(\mathbb C[x,y,z]\).

For an ellipse or hyperbola, use the Laurent parameter
\[
Q(t)=\left(\frac{a}{2}(t+t^{-1}),\,\frac{c}{2}(t-t^{-1})\right).
\]
For the ellipse set \(c=b/i\) and restrict \(t\) to the unit circle. For the hyperbola set \(c=b\) and use \(t\in\mathbb R\setminus\{0\}\). In both cases \(a,b>0\) and this parameter is one-to-one on the stated domain. The complex bilinear dot product agrees with the Euclidean dot product on the resulting real points. Set \(\lambda=a^2,\ \mu=-c^2,\ L=\lambda-\mu,\ M=\lambda+\mu\). We have \(L\ne0\) for a noncircular conic and \(M^2-L^2=4\lambda\mu\ne0\).

With \(u=yz,\ v=y+z\), the difference of the squared distances, after division by \(y-z\) and multiplication by \(-4u^2 x\), is
\[
F(x,y,z)=2u(Lu-M)x^2-Lv(u^2-1)x+2u(Mu-L).
\]
Its discriminant in \(x\) is
\[
\Delta=L^2(u^2-1)^2v^2-16u^2(Lu-M)(Mu-L).
\]
Over \(\mathbb C(u)\), this polynomial in \(v\) has two simple roots, so \(\Delta\) is nonsquare in \(\mathbb C(u,v)\). It remains nonsquare in \(\mathbb C(y,z)=\mathbb C(u,v)(\sqrt{v^2-4u})\). Indeed, an element of a field of characteristic zero can become a square in a quadratic extension only if it or its quotient by the defining radicand is a square in the base field. Here \(v^2-4u\) also has two simple roots in \(v\), and the two root sets differ. Proportionality would require
\[
4uL^2(u^2-1)^2=16u^2(Lu-M)(Mu-L),
\]
which fails by degrees in \(u\), since the left side has degree five and the right side has degree at most four. Thus the quotient also has a zero or pole of odd order.

The leading and constant coefficients of \(F\) are coprime in \(\mathbb C[y^{\pm1},z^{\pm1}]\). In that ring \(u\) is a unit and the linear factors \(Lu-M\) and \(Mu-L\) have a constant nonzero linear combination, using \(M^2\ne L^2\). Gauss's lemma gives irreducibility there as a polynomial in \(x\). In \(\mathbb C[x,y,z]\) the only possible factors that became units on localization would divide a monomial in \(y,z\). The term \(-L(y+z)((yz)^2-1)x\) rules those out. This proves irreducibility of the displayed \(F\).

### Variable curvature excludes the local additive form

On a small arc use an analytic unit-speed parametrization \(Q\) by real arc length, with signed curvature \(\kappa\). Use \(m+d,m-d\) for the two endpoint coordinates. The analytic divided difference
\[
H(s,m,d)=
\frac{\|Q(s)-Q(m+d)\|^2-\|Q(s)-Q(m-d)\|^2}{2d}
\]
extends through \(d=0\) to \(2(Q(m)-Q(s))\cdot Q'(m)\). It has \(H(m,m,0)=0\) and \(H_s(m,m,0)=-2\). The zero surface near the diagonal is therefore locally the analytic graph \(s=f(m,d)\), with \(f(m,0)=m\) and \(f\) even in \(d\).

The unit-speed Taylor expansion of the squared chord is
\[
\|Q(m+h)-Q(m)\|^2
=h^2-\frac{\kappa(m)^2}{12}h^4-\frac{\kappa(m)\kappa'(m)}{12}h^5+O(h^6).
\]
For example, in the oriented Frenet frame \(Q''=\kappa N,\ Q'''=-\kappa^2 T+\kappa' N\), and the tangential term of \(Q''''\) is \(-3\kappa\kappa' T\). The two contributions to the coefficient of \(h^5\) are \(Q'\cdot Q''''/12\) and \(Q''\cdot Q'''/6\). Subtracting the two chord expansions and dividing by \(2d\), analyticity gives \(H(m,m,d)=-\kappa(m)\kappa'(m)d^4/12+O(d^6)\). Hence
\[
f(m,d)=m+A(m)d^4+O(d^6),\qquad A(m)=-\frac{\kappa(m)\kappa'(m)}{24}.
\]

Now view \(f\) as a graph in endpoint coordinates \(y=m+d,\ z=m-d\). Then \(f_y=(f_m+f_d)/2\) and \(f_z=(f_m-f_d)/2\), both near \(1/2\). This also certifies that the polynomial depends nontrivially on all three variables. Expanding the derivative quotient gives
\[
\log(f_y/f_z)=8A(m)d^3+O(d^5),\qquad
\partial_y\partial_z\log(f_y/f_z)=-12A(m)d+O(d^3).
\]
The expansions follow from the even analytic series for \(f\), so the indicated differentiations preserve the stated remainder orders.

If the local additive description held, differentiating \(\phi_1(f(y,z))+\phi_2(y)+\phi_3(z)=0\) would give \(f_y/f_z=\phi_2'(y)/\phi_3'(z)\), whose mixed logarithmic derivative vanishes. The description, if available in the original algebraic parameter, remains additive under the separate change to arc length in each coordinate. The test works as well when the original \(\phi_i\) are complex-analytic, by taking local logarithms of the nonzero factors.

A noncircular nondegenerate conic has a point with \(\kappa\kappa'\ne0\). For \((a\cos t,b\sin t)\) or \((a\cosh t,b\sinh t)\), the curvature magnitude is \(ab\) divided by the cube of the speed, which is nonconstant in the noncircular cases. For \((t,t^2)\) it is \(2(1+4t^2)^{-3/2}\). Near a point where \(\kappa\kappa'\ne0\) the mixed derivative is therefore nonzero on a two-parameter open piece with \(d\ne0\). The algebraic exceptional subset in the theorem cannot contain that piece: its projection to the endpoint-parameter coordinates has algebraic closure of dimension at most one, whereas the piece projects onto a product of open subarcs after shrinking. A nonzero polynomial of the two endpoint parameters cannot vanish on such a product. This contradicts the exceptional alternative.

### Counting repeated distances

Apply the theorem to the parameter set of \(P\) in each coordinate. The degrees of the displayed polynomials are bounded uniformly, so the total number of proper ordered isosceles triples is \(O(n^{11/6})\), uniformly in the conic. A distance shell with \(e\) points at a pin contributes \(e-1\) to the loss \(n-1-d_P(p)\) and \(e(e-1)\) to the ordered count. Summing and dividing by \(n\) gives the stated mean and maximum estimates. In particular, for any \(0<\epsilon<1\), at least a \(1-\epsilon\) fraction of the pins see at least \(n-1-C\epsilon^{-1}n^{5/6}\) distances for an absolute constant \(C\).

## Sources

- Nivasch, Pach, Pinchasi, and Zerbib, *The number of distinct distances from a vertex of a convex polygon*, for the general setting and lower bound. [Paper](https://arxiv.org/abs/1207.1266)
- Raz, Sharir, and de Zeeuw, *Polynomials vanishing on Cartesian products: The Elekes–Szabó theorem revisited*, Duke Mathematical Journal 165 (2016), 3517–3566. [Paper](https://arxiv.org/abs/1504.05012)
