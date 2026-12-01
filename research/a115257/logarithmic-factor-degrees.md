# A logarithmic lower bound on factor degrees in both binomial families

Let
\[
P_n(X)=\sum_{k=0}^n\binom{2k}{k}^{2}X^k,
\qquad
Q_n(X)=\sum_{k=0}^n\frac{1}{k+1}\binom{2k}{k}^{2}X^k.
\]
For all sufficiently large \(n\), every irreducible factor of either polynomial over \(\mathbb Q\) has degree
\[
d>\frac{\log n-2\log\log n-2}{\log 16}.
\]
This strengthens the earlier unconditional square-root logarithmic bound for \(P_n\) and gives a growing bound for the weighted family \(Q_n\). The proof uses the moduli of all roots of the monic reciprocal, followed by integrality of the constant term of a factor. [OEIS A115257](https://oeis.org/A115257) · [Earlier factor-degree bounds](factor-degree-bounds.md)

## The roots of the monic reciprocals

Let \(a_k\) be the coefficient in either family. The \(Q_n\) coefficient is an integer because it is the product of the \(k\)-th Catalan number and a central binomial coefficient. Put \(u_k=a_k/16^k\). In the unweighted case
\[
u_k=\prod_{j=1}^k\left(1-\frac1{2j}\right)^2,
\]
and in the weighted case this product is divided by \(k+1\). Taking logarithms gives \(u_k\asymp(k+1)^{-s}\), with \(s=1\) for \(P_n\) and \(s=2\) for \(Q_n\). Both sequences decrease strictly and satisfy
\[
0<u_k-u_{k+1}\le\frac{2u_k}{k+1}.
\tag{1}
\]
This follows immediately from their ratios, using \(1-(1-x)^2\le2x\) and, for the extra Catalan factor, \(1-(k+1)/(k+2)=1/(k+2)\).

Write \(F_n(X)=X^nP_n(1/X)\) or \(X^nQ_n(1/X)\), and normalize
\[
R_n(w)=\frac{F_n(16w)}{a_n}=\sum_{j=0}^n b_j w^j,
\qquad b_j=\frac{u_{n-j}}{u_n}.
\]
The coefficients are positive and strictly increasing. The Eneström–Kakeya upper bound gives \(|w|\le\max_{j<n}b_j/b_{j+1}<1\) at every root. [Eneström–Kakeya theorem](https://publi.math.unideb.hu/paper/2146/download/10_5486_PMD_2017_7620.pdf)

To bound the roots from the inside, put \(\varepsilon=8\log n/n\) and \(\rho=1-\varepsilon\). For sufficiently large \(n\), \(0<\rho<1\). We have
\[
(1-w)R_n(w)
=1+\sum_{j=1}^n(b_j-b_{j-1})w^j-b_nw^{n+1}.
\]
For \(j\le\lfloor n/2\rfloor\), (1) and \(u_{n-j}/u_n=O(1)\) give \(b_j-b_{j-1}=O(1/n)\). Their total contribution throughout \(|w|\le\rho\) is \(O(1/(n\varepsilon))=o(1)\). For the other terms, monotonicity bounds the sum of the coefficient differences by \(b_n\). Including the last term, their contribution is at most
\[
2b_n\rho^{\lfloor n/2\rfloor}
=O(n^2)\exp(-\varepsilon\lfloor n/2\rfloor)=o(1).
\]
Hence \((1-w)R_n(w)\) has modulus bounded away from zero there. Every root \(\alpha\) of \(F_n\) therefore satisfies
\[
16(1-8\log n/n)<|\alpha|<16.
\tag{2}
\]

## Using the factor constant term

Both reciprocals are monic with integer coefficients. For a monic irreducible factor \(f\in\mathbb Z[X]\) of \(F_n\) of degree \(d\), its constant term has absolute value equal to the product of the moduli of its roots. By (2),
\[
16^d(1-\varepsilon)^d<|f(0)|<16^d.
\]
If \(d\le(\log n-2\log\log n-2)/\log16\), then
\[
16^d\bigl(1-(1-\varepsilon)^d\bigr)
\le16^d d\varepsilon
\le\frac{8e^{-2}}{\log16}<1.
\]
The integer \(|f(0)|\) would lie strictly between \(16^d-1\) and \(16^d\), a contradiction. Reversal preserves factor degrees because the original polynomials and their reciprocals have nonzero constant terms.
