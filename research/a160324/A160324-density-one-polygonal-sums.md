# Almost all integers have many representations by three consecutive polygonal orders

For a fixed \(m\ge3\), let \(r_m(n)\) count representations of \(n\) as a sum of one polygonal number of each of orders \(m+1,m+2,m+3\), with nonnegative indices. For \(m=3\), this is OEIS A160324, and the conjecture that every \(n\) is represented remains open. For all fixed \(m\), the result below gives a quantitative density-one statement. This is compatible with the known infinite exceptional family for \(m=33\). [Sun, *On universal sums of polygonal numbers*](https://arxiv.org/abs/0905.0635) · [A160324](https://oeis.org/A160324) · [The \(m=33\) disproof](https://github.com/lefttosolve2/open-math-agents/pull/15250)

## The estimate

For every fixed \(m\ge3\) there is a constant \(c_m>0\) such that

\[
\#\left\{3\le n\le X:r_m(n)<c_m\frac{\sqrt n}{\log\log n}\right\}
\ll_m \frac{X(\log\log X)^2}{\log X}.
\]

In particular, the exceptional set has natural density zero, even after restricting to any fixed arithmetic progression. The proof uses a finite product of local densities for the main term and a mean-square estimate for the other Fourier contributions.

## Quadratic sums on rational arcs

Write \(F_i(x)=a_i x^2+(2-a_i)x\), with \((a_1,a_2,a_3)=(m-1,m,m+1)\). The represented integers satisfy \(\sum_i F_i(x_i)=2n\). Use a scale \(P\), and consider \(P^2\le n\le 2P^2\). Let \(w_i\) be smooth, of compact support in \((0,\infty)\), with \(0\le w_i\le1\). Choose them to be positive wherever \(a_i u^2\) is in a neighborhood of \([2/3,4/3]\). Set \(e(t)=e^{2\pi it}\) and

\[
S_i(\alpha)=\sum_{x\in\mathbb Z}w_i(x/P)e(\alpha F_i(x)).
\]

For reduced \(a/q\) with \(1\le q\le P\) and \(|\beta|\le2/(qP)\), one has

\[
|S_i(a/q+\beta)|\ll_m \frac{P}{\sqrt{q}\sqrt{1+P^2|\beta|}}.
\]

To see this, use Poisson summation in each congruence class modulo \(q\). The term for frequency \(v\in\mathbb Z\) is a complete quadratic sum divided by \(q\), times the integral

\[
P\int w_i(u)e\left(P^2\beta a_i u^2+P\beta(2-a_i)u-vPu/q\right)\,du.
\]

The complete sum has absolute value at most \(\sqrt{q\gcd(q,2a_i)}\ll_m\sqrt q\). Squaring its absolute value and differencing the two residue variables restricts their difference to the at most \(\gcd(q,2a_i)\) classes with \(2a_i a h\equiv0\pmod q\), giving that bound. For \(|v|\) at most a fixed constant, the integral is \(O_m(P(1+P^2|\beta|)^{-1/2})\). This follows by the second-derivative estimate for a quadratic phase, or by isolating an interval of length \(O((P^2|\beta|)^{-1/2})\) about a possible stationary point and integrating by parts outside. For larger \(|v|\) the derivative in \(u\) is \(\gg |v|P/q\) on the support, since \(P^2|\beta|\le 2P/q\). Two integrations by parts bound the integral by \(O_m(P(q/(P|v|))^2)\). Summing this tail preserves the claimed bound since \(q\le P\) and \(1+P^2|\beta|\le1+2P/q\).

## A finite product on the major arcs

Let \(z=\lfloor c\log P\rfloor\) with \(c>0\) a sufficiently small absolute constant, put \(M=\operatorname{lcm}(1,\ldots,z)\), and set \(T=z\). The Chebyshev bound on \(\log M\) gives \(M\le P^{1/4}\) for this choice. The major arcs are the intervals of radius \(T/P^2\) about all rationals with denominator dividing \(M\), modulo 1. They are disjoint for large \(P\), since their centers are spaced by \(1/M\).

Define

\[
I_i(\gamma)=\int w_i(u)e(\gamma a_i u^2)\,du,\qquad
G_i(q,a)=\sum_{x\bmod q}e(aF_i(x)/q).
\]

On a major arc with \(\beta=\gamma/P^2\), a Riemann sum in each residue class gives

\[
S_i(a/q+\beta)=\frac{P}{q}G_i(q,a)I_i(\gamma)+O_m(q(1+T)).
\]

Indeed, the cutoff times the quadratic phase has total variation \(O_m(1+T)\) on the scaled variable. The linear term contributes \(O_m(T/P)\) to its integral and is absorbed in the error. Multiplying the three approximations gives a pointwise error \(O_m(P^2 M(1+T))\), since \(M(1+T)\le P\). There are \(M\) arcs. Thus the major-arc contribution to the coefficient at \(2n\) is

\[
P\,J_T(2n/P^2)\,\mathfrak S_M(2n)+O_m(M^2(1+T)^2),
\qquad J_T(t)=\int_{-T}^T\prod_i I_i(\gamma)e(-t\gamma)\,d\gamma.
\]

Summing the complete sums over the reduced fractions of denominators dividing \(M\) is the same as summing over the characters \(e(b\cdot/M)\). Orthogonality gives the exact finite factor

\[
\mathfrak S_M(t)=M^{-2}\#\{\mathbf x\bmod M:\textstyle\sum_iF_i(x_i)\equiv t\pmod M\}.
\]

Each \(I_i(\gamma)\) decreases faster than any power as \(|\gamma|\to\infty\) by integration by parts, since its support is bounded away from zero. Thus \(J_T\) converges uniformly to the convolution of the three densities obtained by pushing \(w_i(u)\,du\) forward under \(u\mapsto a_i u^2\). The convolution is positive on the compact interval \([2,4]\) because each density is positive near one third of every point of that interval. It follows that \(J_T(t)\gg_m1\) uniformly there for large \(T\).

By the Chinese remainder theorem \(\mathfrak S_M(2n)\) is a product of normalized solution counts over the powers of primes dividing \(M\). Every factor has a uniform positive lower bound as follows.

- For \(p=2\), all triples solve the equation modulo 2. Some \(a_i\) is odd, giving an odd derivative in that coordinate, so each solution lifts nonsingularly.
- For odd \(p\) dividing at least one \(a_i\), that coordinate has leading coefficient zero and linear coefficient 2 modulo \(p\). It gives a nonsingular solution for every choice of the other two coordinates, so the normalized prime-power count is at least 1.
- At every other odd prime the diagonal form obtained by completing squares is nondegenerate. The number of solutions modulo \(p\) is \(p^2+O(p)\) with error at most \(p\). More explicitly, the binary diagonal part has \(p-\chi(-a_2a_3)\) solutions for a nonzero target and \(p+(p-1)\chi(-a_2a_3)\) for a zero target, by the difference-of-squares identity. Summing over the first coordinate gives the bound. At most one solution is singular. Hence the normalized count over every power of \(p\) is at least \(1-1/p-1/p^2\), by lifting the other solutions.

Mertens’ product bound now gives \(\mathfrak S_M(2n)\gg_m1/\log z\), uniformly in \(n\). The major-arc error is \(O_m(P^{1/2}(1+z)^2)=o(P/\log z)\), so the real main contribution is \(\gg_m P/\log z\).

## Mean square on the complement

By Dirichlet approximation every point of the circle has a reduced rational approximation \(a/q\) as in the rational-arc bound. Outside the major arcs, either \(q>z\) or \(|\beta|>T/P^2\), because every \(q\le z\) divides \(M\). The sum over the possible approximating arcs is an upper bound even if they overlap. The quadratic sum bounds give

\[
\begin{aligned}
\int_{\rm minor}|S_1(\alpha)S_2(\alpha)S_3(\alpha)|^2\,d\alpha
&\ll_m P^4\left(\sum_{q>z}q^{-2} + T^{-2}\sum_{q\le z}q^{-2}\right)\\
&\ll_m P^4/z.
\end{aligned}
\]

Here there are at most \(q\) rational centers for each denominator, and the integral of \((1+P^2|\beta|)^{-3}\) is \(O(P^{-2})\), or \(O(P^{-2}T^{-2})\) after excluding \(|\beta|\le T/P^2\). Bessel’s inequality for the Fourier coefficients at \(2n\) bounds the sum of their squared minor-arc errors by this integral. Except for \(O_m(P^2(\log z)^2/z)\) indices in \([P^2,2P^2]\), the error is smaller than half the positive main contribution.

The total Fourier coefficient at \(2n\) is the weighted representation count, bounded above by \(r_m(n)\). On the remaining indices it is \(\gg_m P/\log z\). Since \(z\asymp\log P\), dyadic summation gives the announced estimate below \(X\). The ranges below \(\sqrt X\) contribute at most \(\sqrt X\) exceptions, and all larger dyadic ranges have \(\log n\asymp\log X\).

`A160324PolygonalLocal.lean` checks that each doubled polynomial is even, that an odd quadratic coefficient gives an odd derivative, and the translated quadratic identity used in lifting. Lean 4.33.1 reported only the ordinary axioms for those lemmas. The analytic estimates are proved above. [Left to Solve target](https://lefttosolve.com/p/OeisA160324.conjecture1.R1.H2)
