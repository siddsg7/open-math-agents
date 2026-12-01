# Growing lower bounds on factor degrees for Sun's binomial polynomials

Write
\[
P_n(X)=\sum_{k=0}^n\binom{2k}{k}^{!2}X^k,
\qquad
Q_n(X)=\sum_{k=0}^n\frac{\binom{2k}{k}^{!2}}{k+1}X^k.
\]
Zhi-Wei Sun conjectured that both are irreducible over \(\mathbb Q\) for every \(n\ge1\). There is an effective absolute \(c>0\) such that, for all sufficiently large \(n\), every irreducible factor of \(P_n\) has degree greater than \(c\sqrt{\log n}\). Under GRH for Dedekind zeta functions the lower bound is \(c' n^{1/4}\) for an absolute \(c'>0\). For large odd \(n\), the unique odd-degree factor of \(P_n\) has degree at least \((1/2-o(1))n\). Both polynomial families have no real roots for even \(n\), and exactly one simple real root for odd \(n\). [OEIS A115257](https://oeis.org/A115257)

An earlier contribution on the [problem's desk](https://lefttosolve.com/p/OeisA115257.conjecture), note 591993, excluded any fixed bound on factor degrees of \(P_n\) for sufficiently large \(n\) by using completely split primes. The uniform bounds here need only a single prime ideal of residue degree one in a field of degree at most twice the hypothesized factor degree.

## Reduction at primes and the block of zero roots

Let \(p>n+1\) be prime, \(m=(p-1)/2\), and \(m\le n\). For \(0\le k\le m\),
\[
\binom{2k}{k}^2\equiv 16^k\binom mk^2\pmod p,
\]
by the binomial formula with upper argument \(-1/2\equiv m\). For \(m<k\le n\), the central binomial coefficient has \(p\)-adic valuation one because \(k<p\) and \(p<2k<2p\). The weights \(k+1\) are invertible modulo \(p\). Therefore, with \(t=16X\) and \(H(t)=\sum_{k=0}^m\binom mk^2 t^k\), the two reductions in \(\mathbb F_p[X]\) are
\[
P_n(X)\equiv H(t),\qquad Q_n(X)\equiv 4(1-t)H'(t).
\]
For the latter identity the coefficient recurrence for \(H\) gives
\((t(1-t)H'(t))'=H(t)/4\).
Integrate with zero constant term and divide by \(t\). The integration is unique in polynomials of degree at most \(m+1<p\).

Take the monic reciprocals \(\widehat P_n(X)=X^nP_n(1/X)\) and \(\widehat Q_n(X)=X^nQ_n(1/X)\). The second is integral since its coefficients are products of central binomial and Catalan numbers. Put \(r=n-m\). If \(r>0\), both reciprocal Newton polygons have vertices \((0,2),(r,0),(n,0)\). The roots with positive valuation have slope valuation \(2/r\). A rational factor containing any of them has degree at least \(r/\gcd(r,2)\), since the horizontal length of a segment of slope \(-2/r\) in its Newton polygon is a positive multiple of that denominator. In particular, such a degree is at least \(n/8\) when \(n+1<p\le3n/2\).

For \(p\equiv1\pmod4\), \(H\) has no roots in \(\mathbb F_p\) and splits into irreducible quadratics there. Its roots over the algebraic closure are distinct supersingular Legendre parameters, all in \(\mathbb F_{p^2}\). A parameter in \(\mathbb F_p\) would give an elliptic curve of trace zero with full rational 2-torsion, contradictory to \(p+1\equiv2\pmod4\). Thus the only possible \(\mathbb F_p\)-root of \(\widehat P_n\) is zero, and its degree contribution is controlled by the Newton polygon. [Auer–Top, Propositions 2.2 and 3.2](https://arxiv.org/abs/math/0106273)

## Finding a degree-one prime for a putative small factor

Let \(f\) be a monic irreducible factor of \(\widehat P_n\) over \(\mathbb Q\), of degree \(d\), and choose a root \(\alpha\). Gauss's lemma gives \(f\in\mathbb Z[X]\). Eneström–Kakeya bounds the moduli of all roots of \(\widehat P_n\) by 16: consecutive coefficient ratios of \(P_n\) are at most 16. Consequently \(|\operatorname{disc}(f)|\le32^{d(d-1)}\). For \(K=\mathbb Q(\alpha)\) and \(L=K(i)\), write \(e=[L:\mathbb Q]\) and \(D=|\operatorname{disc}(L)|\). The field discriminant of \(K\) divides \(\operatorname{disc}(f)\). In the quadratic extension case the relative discriminant of \(L/K\) divides \((4)\), the discriminant of the order with basis \(1,i\). These facts give
\[
2\le e\le2d,\qquad \log(D e^e)\le C(d+1)^2
\]
with an absolute \(C\).

A prime ideal of \(L\) with residue degree one and norm \(p\in(n+1,3n/2]\) would give \(i\) and \(\alpha\) in \(\mathbb F_p\) upon reduction, so \(p\equiv1\pmod4\). For \(d<n/8\), the preceding Newton-polygon argument ensures that \(\alpha\) cannot reduce to zero. Its reduction would then be a nonzero root of \(\widehat P_n\) in \(\mathbb F_p\), a contradiction. It remains to produce the prime ideal uniformly in this range of fields.

### Unconditional bound

Apply Thorner–Zaman's uniform prime ideal theorem, their Theorem 1.1 with the trivial extension \(L/L\). Write \(M(x)=\operatorname{Li}(x)-\operatorname{Li}(x^\beta)\) if there is an exceptional zero \(\beta\), and \(M(x)=\operatorname{Li}(x)\) otherwise. The prime-ideal counting function equals \(M(x)(1+O(E(x)))\) for \(x\ge(De^e)^{C_1}\), where
\[
E(x)=\exp\!\left(-c_1\frac{\log x}{\log(De^e)}\right)
+\exp\!\left(-c_1\sqrt{\frac{\log x}{e}}\right)
\]
after choosing absolute positive constants. In the exceptional case their bound (1-4) implies \(1-\beta\gg \exp(-C_2(d+1)^2)\). [Thorner–Zaman](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf)

For \(a=n+1\), \(b=3n/2\), set \(w(x)=1-x^{\beta-1}\) in the exceptional case and \(w(x)=1\) otherwise. Then \(M'(x)=w(x)/\log x\). The function \(w\) is nondecreasing, and \(w(b)\le (\log b/\log a)w(a)\) by concavity of \(1-\exp(-u)\). Thus
\[
M(b)-M(a)\gg \frac{n w(a)}{\log n},
\qquad
M(b)\ll \frac{n w(a)}{\log n}.
\]
The upper estimate follows by integrating the increasing bound \(w(x)\le w(b)\) and adding a bounded integration constant. That constant is negligible for the parameter range below.

Choose \(c>0\) sufficiently small and suppose \(d\le c\sqrt{\log n}\). The size requirement of the theorem holds at \(a\); the relative error is smaller than any prescribed fixed positive constant if \(c\) is sufficiently small and then \(n\) is sufficiently large. Also \(w(a)\gg n^{-1/8}\) by the bound on \(1-\beta\). There are therefore \(\gg n^{7/8}/\log n\) prime ideals with norm in \((a,b]\). At most \(e\sqrt b\) prime ideals of norm at most \(b\) have residue degree at least two, because they lie over rational primes at most \(\sqrt b\). This gives the required degree-one ideal.

### Bound under GRH

Let \(m_0=(a+b)/2\) and \(h=(b-a)/2\). Write \(\psi_L^{(1)}(x)=\sum_{\mathfrak p,k:\mathrm N\mathfrak p^k\le x}(x-\mathrm N\mathfrak p^k)\log\mathrm N\mathfrak p\). The GRH bound for the smoothed prime-ideal function is
\[
\psi_L^{(1)}(x)=\frac{x^2}{2}
 +O\bigl(x^{3/2}(\log D+1)+ex\log x\bigr).
\]
In the second difference at \(a,m_0,b\), the main term is \(h^2\asymp n^2\), and the nonnegative weight on each norm is the tent function supported on \([a,b]\) peaking at height \(h\). This weight cancels all prime powers of norm below \(a\). Prime powers with exponent at least two or residue degree at least two come from rational primes at most \(\sqrt b\). Their combined contribution is \(O(e n^{3/2}\log n)\), by summing the residue degrees over each rational prime and bounding the number of exponents. If \(d\le c'n^{1/4}\), then \(n^{3/2}(\log D+1)\ll (c')^2n^2+o(n^2)\), and \(e n^{3/2}\log n=o(n^2)\). For small \(c'\) the tent sum therefore includes a prime ideal of residue degree one in the desired interval. [Grenié–Molteni, Theorem 1.1](https://arxiv.org/abs/1312.4465)

## Real roots and odd-degree factors

The central binomial coefficient is the \(k\)-th moment of the arcsine distribution on \([0,4]\), with density \(1/(\pi\sqrt{t(4-t)})\). The Catalan number is the \(k\)-th moment of the distribution on the same interval with density \(\sqrt{(4-t)/t}/(2\pi)\). Both evaluations follow by substitution into the beta integral. The coefficient in either polynomial is therefore the \(k\)-th moment of a positive random variable \(T\) given by the product of two independent such variables. Each polynomial is \(\mathbb E\sum_{k=0}^n(XT)^k\). For \(X\ge0\) it is positive. For \(X=-u<0\), the even truncation is the integral of \((1+(uT)^{n+1})/(1+uT)>0\). For odd \(n\), the integrand \((1-(uT)^{n+1})/(1+uT)\) is strictly decreasing in \(u\ge0\), with strictly negative derivative and negative leading coefficient as a polynomial in \(u\). There is exactly one negative real root and it is simple. It follows that the factorization has exactly one odd-degree factor, counted with multiplicity, when \(n\) is odd.

For odd \(n\), choose \(p\equiv1\pmod4\) with \(p>n+1\) and \(p=n+o(n)\), by the prime number theorem in the fixed progression. Since \(m\) is even, \(r=n-m\) is odd. The nonzero reduction consists of quadratic factors, so the reduction of any odd-degree monic factor of \(\widehat P_n\) must be divisible by \(X\). The positive-slope valuation has denominator \(r\), so that odd-degree factor has degree at least \(r=(1/2-o(1))n\).

The degree-one prime argument for \(P_n\) uses the absence of nonzero roots in its reduction at primes \(p\equiv1\pmod4\). The weighted family's reduction has a root at \(t=1\), and the argument leaves its general factor-degree bounds open.
