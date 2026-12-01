# A pointwise bound for five consecutive polygonal orders

For \(m\ge5\), consider the sum of one polygonal number of each order \(m+1,m+2,m+3,m+4,m+5\). For every \(\eta>0\) there is a constant \(C_\eta>0\) such that every integer \(n\ge C_\eta m^{15+\eta}\) has such a representation with positive indices. In fact the number of representations is at least \(c\,n^{3/2}/m^{5/2}\) in this range, with \(c>0\) absolute.

This gives a pointwise large-\(n\) result for the diagonal conjecture associated with A160324 using just its first five summands. The full diagonal range for \(m\ge7\) already has separate proofs through the Left to Solve reductions. The five-summand restriction and the uniform estimate here concern a different range of representations. The argument leaves the original three-summand problem and the conjecture's remaining small cases open. [OEIS A160324](https://oeis.org/A160324) · [Diagonal conjecture and existing reductions](https://lefttosolve.com/p/OeisA160324.conjecture2)

## Circle-method setup

For \(i=1,\ldots,5\), set \(a_i=m+i-2\), so that \(F_i(x)=a_i x^2+(2-a_i)x\) is twice the polygonal number of order \(m+i\). Put \(P=\sqrt{n/m}\) and \(A_i=a_i/m\). Fix a smooth function \(0\le w\le1\), with compact support in \((1/4,2)\) and equal to one on \([0.45,0.80]\). Define
\[
S_i(\alpha)=\sum_{x\in\mathbb Z}w(x/P)e(\alpha F_i(x)),\qquad
I_i(\gamma)=\int_{\mathbb R} w(u)e(\gamma A_i u^2)\,du,\qquad e(t)=e^{2\pi it}.
\]
The desired weighted representation count is the \(2n\)-th Fourier coefficient of \(\prod_i S_i\). All counted indices are positive. The argument extends the quadratic-sum method of the [three-summand density proof](A160324-density-one-polygonal-sums.md) to a pointwise estimate.

## Uniform rational-arc bound

For a reduced fraction \(b/q\) with \(q\le P\), set \(\beta=\alpha-b/q\), \(\gamma=mP^2\beta\), \(z=q/P\). Poisson summation in residue classes modulo \(q\) expresses \(S_i\) as a sum over \(v\in\mathbb Z\) of a complete quadratic sum divided by \(q\) times
\[
P\int w(u)\,
e\!\left(\gamma A_i u^2+\frac{\gamma(2-a_i)u}{mP}-\frac{vPu}{q}\right)\,du.
\]
The complete sum has absolute value at most \(\sqrt{q\gcd(q,2a_i)}\). In the square of its absolute value, differencing the two residue variables restricts their difference to solutions of \(2b a_i h=0\bmod q\), giving this bound.

By the second derivative bound, the integral is \(O(P/\sqrt{1+|\gamma|})\), uniformly in \(v\). There are \(O(1+|\gamma|z)\) frequencies with \(|v|\le C(1+|\gamma|z)\). Beyond this range the first phase derivative has magnitude \(\gg |v|/z\) on the support, and two integrations by parts bound the integral by \(O(P z^2/|v|^2)\). The tail is \(O(P z^2/(1+|\gamma|z))\), at most the size of the preceding bound summed over the smaller frequencies. It follows that
\[
|S_i(b/q+\beta)|
\ll P\sqrt{\frac{\gcd(q,2a_i)}{q}}\,
          \frac{1+|\gamma|z}{\sqrt{1+|\gamma|}}.
\]

Set \(D=\prod_{i=1}^5 2a_i\) and \(g(q)=\sqrt{\gcd(q,D)}\). The product of the five square roots of the gcds is \(O(g(q))\). For primes \(p\ge5\), at most one \(a_i\) is divisible by \(p\), so the exponents on both sides agree. At \(p=2\), apart from at most one \(2a_i\), the valuation is at most three, because two distinct \(2a_i\) differ by at most eight. The corresponding bound at \(p=3\) is one. This gives an absolute bound on the extra factors. For every \(\varepsilon>0\), divisor expansion and the usual divisor bound give
\[
\sum_{q>Q}\frac{g(q)}{q^{3/2}}\ll_\varepsilon m^\varepsilon Q^{-1/2},
\quad
\sum_{q\le P}g(q)\ll_\varepsilon m^\varepsilon P,
\quad
\sum_{q\ge1}\frac{g(q)}{q^{3/2}}\ll_\varepsilon m^\varepsilon.
\]
For example, use \(g(q)\le\sum_{d\mid(q,D)}\sqrt d\), then write \(q=dv\). In the first bound the sum over \(v>Q/d\) has size \(O(\min(1,\sqrt{d/Q}))\) and leaves \(Q^{-1/2}\sum_{d\mid D}d^{-1/2}\). The other two estimates follow the same way.

## Minor arcs

Use \(Q=\lfloor P^{1/6}\rfloor\), and take as major arcs the neighborhoods \(|\alpha-b/q|\le Q/(mP^2)\) for reduced fractions with \(q\le Q\). They are disjoint for large \(P\), since two distinct centers differ by at least \(Q^{-2}\). Every point of the circle has a Dirichlet approximation with \(q\le P\) and \(|\beta|\le2/(qP)\). On the minor arcs any such approximation has \(q>Q\) or \(|\gamma|>Q\).

Sum the absolute integral over the possible approximating arcs. There are at most \(q\) centers per denominator. Using \((1+u)^5\ll1+u^5\) for \(u\ge0\), the bound above reduces the integral, after extraction of \(P^3/m\), to a constant times
\[
\sum_{q\le P}\frac{g(q)}{q^{3/2}}
\int_{\substack{|\gamma|\le2m/z\\q>Q\ \text{or}\ |\gamma|>Q}}
\frac{1+(z|\gamma|)^5}{(1+|\gamma|)^{5/2}}\,d\gamma.
\]
For the constant numerator term this is \(O_\varepsilon(m^\varepsilon(Q^{-1/2}+Q^{-3/2}))\), by the denominator and integral tails. For the other term, ignore the minor-arc restriction. Its integral is \(O(m^{7/2}z^{3/2})\), as seen by integrating \(\gamma^{5/2}z^5\) up to \(2m/z\). Since \(\sum_{q\le P}g(q)\ll_\varepsilon m^\varepsilon P\), its contribution is \(O_\varepsilon(m^{7/2+\varepsilon}P^{-1/2})\).

## Major arcs and local positivity

Write \(G_i(q,b)=\sum_{x\bmod q} e(bF_i(x)/q)\). On a major arc, a Riemann sum in each residue class gives
\[
S_i(b/q+\beta)=\frac Pq G_i(q,b)I_i(\gamma)+O\!\bigl(q(1+Q)\bigr).
\]
In the scaled variable the integrand has total variation \(O(1+Q)\). Dropping the linear term changes the integral by \(O(Q/P)\), contributing only \(O(Q)\) after multiplication by \(P|G_i|/q\le P\). Each main term and each original sum is \(O(P)\). Thus the integrated error in multiplying the five approximations is \(O(P^2Q^5/m)\), using \(O(Q^2)\) arcs of length \(O(Q/(mP^2))\).

The main term is \(P^3/m\) times the product of the following truncated factors:
\[
\begin{aligned}
J_Q&=\int_{-Q}^Q\prod_i I_i(\gamma)e(-2\gamma)\,d\gamma,\\
\mathfrak S_Q&=\sum_{q\le Q}q^{-5}
  \sum_{\substack{b\bmod q\\(b,q)=1}} e(-2nb/q)\prod_iG_i(q,b).
\end{aligned}
\]
The integrals \(I_i\) have uniform rapid decay by integration by parts away from zero. The limit of \(J_Q\) is the fivefold convolution at 2 of the densities obtained from \(w(u)\,du\) under \(u\mapsto A_i u^2\), with \(1-1/m\le A_i\le1+3/m\). Each of these densities is bounded below by an absolute positive constant in a common neighborhood of \(2/5\), by the choice of \(w\). The limit is therefore bounded below uniformly in \(m\).

The complete-sum estimate bounds the absolute \(q\)-th term of \(\mathfrak S_Q\) by \(O(g(q)q^{-3/2})\), so the series converges absolutely with tail \(O_\varepsilon(m^\varepsilon Q^{-1/2})\). The Chinese remainder theorem gives the Euler product. Orthogonality identifies each factor at \(p\) with the limiting count of solutions of \(\sum_i F_i(x_i)=2n\bmod p^h\), divided by \(p^{4h}\). Concretely, the sum of the series terms at \(1,p,\ldots,p^h\) is this normalized count, by grouping characters modulo \(p^h\) by their reduced denominators.

At \(2\), all residue vectors satisfy the equation modulo two. At least one \(a_i\) is odd, so the corresponding derivative is odd; every solution has exactly \(2^4\) lifts to each next modulus. The local factor is exactly 2. At an odd \(p\) dividing some \(a_i\), the corresponding form is linear with coefficient 2 modulo \(p\), and the derivative is a unit. Every assignment of the other four coordinates gives exactly one solution for that coordinate at every modulus. The factor is exactly 1. At all other odd primes, the complete sums at \(p^h\) are bounded by \(p^{h/2}\), so the local factor differs from 1 by at most \(p^{-3/2}/(1-p^{-3/2})\). These lower bounds are positive and have a positive product independent of \(m,n\). Hence the full singular series is bounded below by an absolute positive constant.

Together, the tails, approximation error and minor arcs are bounded relative to \(P^3/m\) by
\[
O_\varepsilon\!\left(\frac{Q^5}{P}+m^\varepsilon Q^{-1/2}
                          +m^{7/2+\varepsilon}P^{-1/2}\right)+o(1),
\]
where the final term is from the uniform singular-integral tail. Given \(\eta>0\), take \(\varepsilon<\min(\eta/4,1/8)\). If \(n\ge C_\eta m^{15+\eta}\), then \(P\ge\sqrt{C_\eta}\,m^{7+\eta/2}\). Increasing \(C_\eta\) makes the displayed error smaller than half the uniform positive main term. The weighted count is then \(\gg P^3/m=n^{3/2}/m^{5/2}\), which also lower-bounds the ordinary count.
