# Sun's two binomial polynomials are irreducible in power-of-two degrees

Let
\[
P_n(X)=\sum_{k=0}^n\binom{2k}{k}^2X^k,
\qquad
Q_n(X)=\sum_{k=0}^n\frac{1}{k+1}\binom{2k}{k}^2X^k.
\]
Both are irreducible over \(\mathbb Q\) whenever \(n\) is a power of two. For powers of two \(n\ge8\), both are already irreducible over \(\mathbb Q_2\). This establishes an infinite subfamily of the [two conjectures in OEIS A115257](https://oeis.org/A115257).

## A valuation shared by all the reciprocal roots

Write \(F_n(X)=X^nP_n(1/X)\) or \(X^nQ_n(1/X)\), and let \(a_k\) denote the corresponding original coefficient. The weighted coefficients are integral since they are products of a central binomial and a Catalan number. Write \(s_2(k)\) for the number of ones in the binary expansion of \(k\). Legendre's factorial valuation formula gives
\[
v_2(a_k)=2s_2(k)\quad\text{or}\quad 2s_2(k)-v_2(k+1),
\]
respectively. In the weighted case \(v_2(k+1)\) counts trailing ones and is at most \(s_2(k)\). The only weighted coefficient of valuation one is \(a_1=2\).

Let \(n=2m\) be a power of two with \(m\ge2\). In either family the original coefficient at \(k=n\) has valuation two, and every coefficient with \(2\le k<n\) has valuation at least two. Thus the original Newton polygon is the single segment from \((0,0)\) to \((n,2)\), so each reciprocal root \(\alpha\) has \(v_2(\alpha)=1/m\). Use the rescaled valuation \(w=m v_2\), so \(w(\alpha)=1\) and \(w(2)=m\). [Newton polygon method and factor degrees](https://kconrad.math.uconn.edu/blurbs/gradnumthy/schurtheorem.pdf)

## Squared-binomial coefficients

For every positive power of two \(k\), including \(k=1\), the unweighted coefficient \(a_k\) is four times an odd square and hence is congruent to four modulo 32. Every other coefficient with \(k\ge1\) is divisible by 16. Put \(G_0=\alpha^m+2\). At \(\alpha\), subtracting its square from \(F_n(\alpha)\) cancels the leading term and the terms at \(k=n,m\), up to terms of weight at least \(4m\). More explicitly,
\[
F_n(\alpha)=G_0^2+\sum_{\substack{1\le k<m\\ k\text{ a power of }2}}4\alpha^{2m-k}+E,
\qquad w(E)\ge4m.
\tag{1}
\]
Terms at non-powers have weight at least \(4m\), and the replacements of the power-of-two coefficients by four have the same property. The term with \(k=m/2\) has strictly least weight in the sum, namely \(7m/2\). Because \(F_n(\alpha)=0\), this shows \(w(G_0)=7m/4\).

Define
\[
G=G_0+\sum_{\substack{2\le k<m\\ k\text{ a power of }2}}2\alpha^{m-k/2}.
\]
Each added summand has weight at least \(7m/4\). In squaring \(G\), every cross term has weight at least \(m+2(7m/4)=9m/2\). The individual squared terms cancel all the corresponding terms in (1), leaving the term \(4\alpha^{2m-1}\) of weight \(4m-1\). Hence
\[
v_2(G)=\frac{4m-1}{2m}.
\]
This fraction has reduced denominator \(2m=n\). As \(G\in\mathbb Q_2(\alpha)\), the ramification index of this field is divisible by \(n\). Its degree is at most \(n\), so it equals \(n\). This proves irreducibility.

## Weighted coefficients

Now assume \(n\ge8\). The weighted coefficient \(a_n\) is congruent to four modulo eight. Among positive indices, those with valuation exactly two are the even powers of two and \(k=3\). Indeed, if \(s_2(k)\ge3\) the valuation is at least three, and if \(s_2(k)=2\) valuation two requires both ones to be trailing. Thus every such index less than \(n\) is at most \(m\).

Again take \(G_0=\alpha^m+2\). The leading term, the constant term modulo weight \(3m\), and the subtraction of the cross term of its square give
\[
F_n(\alpha)-G_0^2=2\alpha^{2m-1}+E',\qquad w(E')\ge3m.
\]
The displayed first term comes from \(a_1=2\). Its weight is \(3m-1\). It follows that
\[
v_2(G_0)=\frac{3m-1}{2m}.
\]
As \(m\) is even, this also has reduced denominator \(2m=n\). The ramification argument proves irreducibility.

The degree-one cases are immediate. The degree-two reciprocals have discriminants \(-128\) and \(-44\), so both are irreducible over \(\mathbb Q\). For \(Q_4\) the reciprocal is \(X^4+2X^3+12X^2+100X+980\). Its reduction \(f=X^4+2X^3+12X^2+9X+5\) modulo 13 is coprime to \(X^{169}-X\), whose remainder modulo \(f\) is \(9X^3+3X+6\). Thus it has no factor of degree one or two over \(\mathbb F_{13}\), which proves irreducibility of the quartic.

## The valuation polygons in other degrees

For the unweighted polynomial, write \(n=2^{e_1}+\cdots+2^{e_h}\) with strictly decreasing exponents and let \(p_i=2^{e_1}+\cdots+2^{e_i}\), with \(p_0=0\). The Newton polygon has exactly the vertices \((p_i,2i)\). A coefficient at \(k=p_{i-1}+u\), \(0<u<2^{e_i}\), has valuation at least \(2i\), above that segment. The slopes increase. For even \(n\), the weighted polynomial has the same polygon. In the interior of such a segment the extra valuation over \(2(i-1)\) is \(2s_2(u)-v_2(u+1)\), which is at least two except when \(u=1\), where it is one. The segment at \(u=1\) rises by at most one, since \(e_i\ge1\). In particular every rational factor degree in either family is divisible by \(2^{v_2(n)-1}\) when \(n\) is even.

For odd \(n\) in the weighted family let \(t=v_2(n+1)\) be the length of the trailing run of ones, and let \(J=\max(0,\lfloor(t-2)/2\rfloor)\). Retain the binary-prefix vertices up to index \(h-t+J\), then join directly to \((n,2h-t)\). This is the lower Newton polygon. To see this, the retained prefix slopes increase as before. The final segment has length \(D-1\) and rise \(t-2J\), where \(D=2^{t-J}\). If \(J\ge1\), its incoming prefix slope is \(2/D\), less than the final slope. If \(J=0\), the last vertex from the higher binary digits has incoming slope at most \(2^{-t}\). The omitted prefix vertices are on or above the final segment because their first slope is \(4/D\ge(t-2J)/(D-1)\) for \(t\ge2\), and later slopes increase. There are no omitted intermediate vertices when \(t=1\). All other coefficient points are above the corresponding prefix lines by the same interior valuation check.

For \(t\ge2\), each retained segment has slope denominator at least \(D/2\) in lowest terms, while the final slope has denominator at least \((D-1)/3\). Hence every nonconstant rational factor of \(Q_n\) has degree at least \((D-1)/3\). For instance, along \(n=2^t-1\), this gives a lower bound of \((2\sqrt{n+1}-1)/3\) for every factor degree.
