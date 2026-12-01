# Divisibility of factor degrees in Sun's binomial families

Let
\[
P_n(X)=\sum_{k=0}^n\binom{2k}{k}^2X^k,
\qquad
Q_n(X)=\sum_{k=0}^n\frac{1}{k+1}\binom{2k}{k}^2X^k .
\]
Write \(e=v_2(n)\). Every rational factor of \(P_n\) has degree divisible by \(2^e\) if \(e\ge2\), and the same holds for \(Q_n\) if \(e\ge3\). In each case the last binary segment gives one irreducible local factor of degree \(2^e\). Its Newton slope alone would only force a multiple of \(2^{e-1}\). [Zhi-Wei Sun's conjecture, OEIS A115257](https://oeis.org/A115257)

## Reducing the last segment to its coefficients

Put \(u=2^e\), \(m=u/2\), \(H=n-u\), and \(s=s_2(H)\). Here \(s_2(k)\) is the number of ones in the binary expansion of \(k\). Write \(a_k\) for the original coefficients, and \(F_n(X)=\sum_{k=0}^n a_kX^{n-k}\) for the monic reciprocal. The [binary Newton polygons](powers-of-two.md#the-valuation-polygons-in-other-degrees) are the same for both families at even \(n\). The final segment of the original polynomial has length \(u\) and slope \(1/m\). It supplies exactly \(u\) reciprocal roots \(\alpha\) with \(v_2(\alpha)=1/m\), counted with multiplicity. Use the rescaled valuation \(w=mv_2\), so \(w(\alpha)=1\).

Divide \(F_n(\alpha)\) by \(a_H\). The terms from \(k=H+i\), \(0\le i\le u\), are \(c_i\alpha^{u-i}\), with \(c_i=a_{H+i}/a_H\) and \(c_0=1\). Since \(H\) is divisible by \(2u\), the valuation formulas give
\[
v_2(c_i)=2s_2(i)\quad(P_n),\qquad
v_2(c_i)=2s_2(i)-v_2(i+1)\quad(Q_n).
\tag{1}
\]
In the first case \(c_i/2^{2s_2(i)}\) is the ratio of two odd squares, so it is one modulo eight.

For the earlier terms \(k=H-\ell\), the weight is
\[
2m+\ell+m(v_2(a_{H-\ell})-v_2(a_H)).
\tag{2}
\]
In the unweighted case this is at least \(4m\). For \(\ell\ge4m\), use the fact that the Newton slopes up to \(H\) are at most \(1/(2m)\), so the last two terms in (2) sum to at least \(\ell/2\). For \(1\le\ell<4m\) and \(H>0\), set \(g=v_2(H)\ge e+1\). The binary borrow gives
\[
s_2(H-\ell)-s=g-1-s_2(\ell-1).
\]
This difference is nonnegative throughout that range and at least one when \(\ell<2m\), which proves the claim.

In the weighted case (2) is at least \(3m\). The slope argument already gives this for \(\ell\ge2m\). If \(H>0\) and \(\ell=1\), the difference of coefficient valuations is \(g-2\ge1\). If \(2\le\ell<2m\), put \(t=\ell-1\). Then \(v_2(H-\ell+1)=v_2(t)\), and
\[
v_2(a_{H-\ell})-v_2(a_H)=2(g-1)-2s_2(t)-v_2(t)\ge1 .
\]
For the inequality, \(1\le t\le2^e-2\) gives \(2s_2(t)+v_2(t)\le2e-1\). If \(t\) is odd it has at most \(e-1\) ones. If it is even, its trailing zeros give \(s_2(t)\le e-v_2(t)\). When \(H=0\), there are no earlier terms.

## Full ramification on the last segment

For \(P_n\), set \(G_0=\alpha^m+2\). By (1) and (2), subtracting \(G_0^2\) from \(F_n(\alpha)/a_H\) leaves, up to weight at least \(4m\), the terms
\[
\sum_{\substack{1\le i<m\\i\text{ a power of }2}}4\alpha^{2m-i}.
\]
The term \(i=m/2\) is uniquely of least weight \(7m/2\), so \(w(G_0)=7m/4\). Put
\[
G=G_0+\sum_{\substack{2\le i<m\\i\text{ a power of }2}}2\alpha^{m-i/2}.
\]
Each summand has weight at least \(7m/4\). Upon squaring, the cross terms all have weight at least \(9m/2\). Thus \(G^2\) cancels the corresponding terms except for \(4\alpha^{2m-1}\), of weight \(4m-1\). It follows that \(v_2(G)=(4m-1)/(2m)\), of reduced denominator \(u\).

For \(Q_n\), where \(u\ge8\), use \(G_0=\alpha^m+2\) again. In (1), the only coefficient of valuation one is \(c_1\), and those of valuation two occur at the even powers of two and at \(i=3\). Among indices below \(u\), all of the latter are at most \(m\). Consequently
\[
F_n(\alpha)/a_H-G_0^2=2\alpha^{2m-1}+E,qquad w(E)\ge3m .
\]
The first term has weight \(3m-1\), giving \(v_2(G_0)=(3m-1)/(2m)\), again of reduced denominator \(u\).

Thus in either case the ramification index of \(\mathbb Q_2(\alpha)\) is divisible by \(u\). All conjugates have the same valuation over \(\mathbb Q_2\) and there are only \(u\) roots of this valuation, so the local degree is exactly \(u\). Every other Newton slope has denominator divisible by \(u\), since it comes from a binary segment of length at least \(2u\) and rise two. The ramification index, and hence the degree, of each irreducible local factor on those segments is a multiple of \(u\). Any rational factor is a product of local factors, giving the stated divisibility.
