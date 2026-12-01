# Pinned distances on polynomial graphs and noncircular conics

Let \(P\) be a set of \(n\) distinct real plane points, and let \(d_P(p)\) count the distinct distances from \(p\) to \(P\setminus\{p\}\). Suppose \(P\) lies on the graph of a real polynomial of degree \(d\ge 2\), or on a nondegenerate noncircular real conic. Then the number of ordered triples of pairwise distinct points \((p,q,r)\) in \(P\) with \(|p-q|=|p-r|\) is \(O_d(n^{12/7})\). The constant is absolute for conics. In particular,
\[
\frac1n\sum_{p\in P}d_P(p)\ge n-1-O_d(n^{5/7}).
\]
For each fixed \(0<\epsilon<1\), all but \(O_{d,\epsilon}(n^{1/2})\) pins satisfy \(d_P(p)\ge n-1-\epsilon n\). The points may be sampled arbitrarily on the curve. These bounds apply to the indicated curve subfamilies of [Erdős Problem 982](https://www.erdosproblems.com/982).

## The equidistance polynomial for a polynomial graph

Write \(Q(t)=(t,g(t))\), where \(g(t)=\sum_{j=0}^d g_jt^j\). The bisector condition for distinct endpoints \(Q(y),Q(z)\) is
\[
F(x,y,z)=y+z-2x+H(y,z)(g(y)+g(z)-2g(x))=0,
\qquad H(y,z)=\frac{g(y)-g(z)}{y-z}.
\]
Indeed, \((y-z)F\) is the difference of the squared distances from \(Q(x)\) to \(Q(y)\) and \(Q(z)\).

For \(d\ge3\), we prove irreducibility over \(\mathbb C\). The polynomial \(g(y)-g(z)\) in \(y\) is separable over \(\mathbb C(z)\). A common root with \(g'(y)\) would be a constant \(c\in\mathbb C\) with \(g(z)=g(c)\), which is impossible. Its leading coefficient is constant, which precludes a factor depending only on \(z\). Thus \(H\) is squarefree in \(R=\mathbb C[y,z]\). The coefficient of \(x^d\) in \(F\) is \(-2g_dH\) and the coefficient of \(x\) is \(-2-2g_1H\). They are coprime in \(R\), so \(F\) is primitive in \(R[x]\).

Suppose \(F=AB\) in \(R[x]\) with both factors of positive \(x\)-degree. For every irreducible \(h\) dividing \(H\), exactly one of the leading coefficients of \(A,B\) is divisible by \(h\), because \(h\) occurs to exponent one in the leading coefficient of \(F\). In the domain \(R/(h)\) the product reduces to \(y+z-2x\), of degree one in \(x\). The factor whose leading coefficient survives reduction must therefore have degree one before reduction. Since \(d\ge3\), only one factor has degree one, and its leading coefficient is coprime to every \(h\) dividing \(H\). That leading coefficient divides \(-2g_dH\) and is therefore constant.

Consequently a factorization would give a polynomial root \(x=S(y,z)\) satisfying
\[
2S-(y+z)=H(y,z)(g(y)+g(z)-2g(S)).
\]
If \(\deg S\ge2\), the term \(H,g(S)\) has degree \(d-1+d\deg S\), strictly higher than all other terms. Hence \(\deg S\le1\). Since \(\deg H=d-1\ge2\), the displayed identity then forces \(2S=y+z\) and \(g(y)+g(z)=2g((y+z)/2)\). Setting \(z=0\) and comparing the coefficients of \(y^d\) contradicts \(d\ge3\). Primitivity now gives irreducibility. For a quadratic graph, the parabola calculation in the [conic proof](README.md) gives irreducibility after a Euclidean similarity.

## Excluding the additive case

The real-grid theorem of Solymosi and Zahl applies to an irreducible complex polynomial in three variables. Unless its surface is cylindrical or has local additive group structure, the number of zeros on an \(a\)-by-\(b\)-by-\(c\) real grid, with \(a\le b\le c\), is
\[
O_D((abc)^{4/7}+bc^{1/2}),
\]
where \(D\) is the degree. The additive case has a local description \(\phi_1(x)+\phi_2(y)+\phi_3(z)=0\) in invertible analytic coordinates outside a proper algebraic subset. The local criterion is stated explicitly in the earlier theorem of Raz, Sharir and de Zeeuw. [Solymosi–Zahl, Theorem 1.4](https://arxiv.org/abs/2211.13294) · [Raz–Sharir–de Zeeuw, Theorem 1.1](https://arxiv.org/abs/1504.05012)

Use arc length on a small real analytic arc, with signed curvature \(\kappa\). In arc-length coordinates the bisector equation has an implicit analytic graph \(s=f(m+u,m-u)\) near \(s=m\), where the endpoints are \(m+u,m-u\). In the following formula \(y=m+u\) and \(z=m-u\) are arc lengths. The chord expansion proved in the [conic proof](README.md#variable-curvature-excludes-the-local-additive-form) uses only the unit-speed Frenet identities and yields
\[
f(m+u,m-u)=m-\frac{\kappa(m)\kappa'(m)}{24}u^4+O(u^6),
\qquad
\partial_y\partial_z\log(f_y/f_z)
=\frac{\kappa(m)\kappa'(m)}{2}u+O(u^3).
\]
Here \(f_y,f_z\) are both close to \(1/2\), and the original equation has nonzero derivative in the pin coordinate near the diagonal. Thus this graph depends on all three coordinates. The local additive form would imply \(f_y/f_z=\phi_2'(y)/\phi_3'(z)\) and make the mixed logarithmic derivative zero. These statements are invariant under the separate local change from the original parameters to arc length. If \(\kappa\kappa'\ne0\) at some point, the mixed derivative is nonzero on an open two-parameter patch. The patch cannot lie in the exceptional set because a proper algebraic subset of an irreducible surface has dimension at most one. Its projection onto the two original endpoint parameters cannot contain a product of real intervals.

For a polynomial graph of degree at least two, \(\kappa^2\) is positive somewhere and tends to zero as \(|t|\to\infty\), by the formula \(\kappa=g''/(1+(g')^2)^{3/2}\). Its derivative in arc length is therefore nonzero somewhere, giving the required point. For the noncircular conics the [same curvature test](README.md#variable-curvature-excludes-the-local-additive-form) already proves this property.

## Real grid parameters for conics

The parabola and hyperbola already have real parameters in the [conic proof](README.md#the-equidistance-polynomial-is-irreducible), which proves irreducibility of their equidistance polynomials. An ellipse there uses a parameter \(t\) on the unit circle. Choose \(|\lambda|=1\) so that \(-\lambda\) is absent from the finite parameter set, and set \(t=\lambda(1+i v)/(1-i v)\) for \(v\in\mathbb R\). This gives a real grid of the same cardinalities. The Möbius change in each coordinate is an isomorphism of localized complex polynomial rings. On the original side invert the factors \(t\) and \(t+\lambda\) in each variable. On the new side invert \(1-i v\) and \(1+i v\). The original irreducible equidistance polynomial stays irreducible and nonunit, since it depends on all three coordinates and no coordinate-only factor is inverted. Clearing denominators and removing the inverted factors gives an irreducible polynomial in the new coordinates. Its degree is bounded absolutely, because each substitution has degree one. The real patch in the curvature argument can be chosen within this chart.

## Counting pins with many repeated distances

In the balanced case \(a=b=c=n\), the grid bound gives \(O_d(n^{12/7})\) proper ordered isosceles triples. At a pin an occupied distance shell of size \(e\) contributes \(e-1\) to \(n-1-d_P(p)\) and \(e(e-1)\) to the ordered triple count. The balanced estimate therefore gives the mean bound.

For a given \(\epsilon\), let \(k\) be the number of pins with \(n-1-d_P(p)>\epsilon n\). Use those pins as the first parameter set and all of \(P\) as the two endpoint sets. For \(k>0\),
\[
k\epsilon n\le C_d\bigl(k^{4/7}n^{8/7}+n^{3/2}\bigr).
\]
At least one of the two terms on the right is at least half the left side, so
\[
k=O_d\bigl(\epsilon^{-7/3}n^{1/3}+\epsilon^{-1}n^{1/2}\bigr).
\]
For fixed \(\epsilon\) this gives the stated exceptional-set estimate.
