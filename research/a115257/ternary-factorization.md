# Ternary powers in Sun's squared-binomial conjecture

Let
\[
P_n(X)=\sum_{k=0}^n\binom{2k}{k}^2X^k.
\]
For \(n=3^t\), we give all irreducible factor degrees of \(P_n\) modulo three. This proves irreducibility over \(\mathbb Q\) in the following degrees, which include the 694-digit degree \(3^{1454}\):
\[
n=3^t,\quad
t\in\{1,2,3,4,6,7,16,23,27,30,35,54,60,132,320,696,782,822,1252,1454\}.
\]
These certificates use modular powers of integers and do not require storing coefficients of the large polynomials. The [power-of-two theorem](powers-of-two.md) gives a separate infinite family. The present result concerns the unweighted polynomial. [Zhi-Wei Sun's conjecture, OEIS A115257](https://oeis.org/A115257)

## A formula for every factor degree modulo three

Put \(N=3^t\) and \(M=2N+(-1)^t\), with \(t\ge1\). For each divisor \(d>1\) of \(M\), let
\[
h_d=\min\{h\ge1:3^h\equiv 1\text{ or }-1\pmod d\}.
\]
Then the reduction of \(P_N\) is squarefree and has \(\varphi(d)/(2h_d)\) factors of degree \(h_d\) for each such \(d\), together with the linear factor \(X-1\) when \(t\) is odd. If different divisors give the same degree, their contributions are added.

Lucas's congruence gives \(\binom{2k}{k}^2\equiv1\pmod3\) when the base-three digits of \(k\) all belong to \(\{0,1\}\), and gives zero otherwise. In the latter case doubling has a carry, which forces the central binomial coefficient to be divisible by three. Thus
\[
P_N(X)\equiv X^N+\prod_{j=0}^{t-1}(1+X^{3^j})
=X^N+(1+X)^{(N-1)/2}\pmod3 .
\]
With \(Y=X+1\), the polynomial is \(Y^N+Y^{(N-1)/2}-1\). Its derivative over \(\mathbb F_3\) is a nonzero multiple of \(Y^{(N-3)/2}\), and \(Y=0\) is not a root, so it is squarefree.

Over \(\overline{\mathbb F}_3\), write \(Y=w^2\), where \(w\ne0\), and put \(v=w^N\). The equation is \(v^2+v/w-1=0\), or \(w=v/(1-v^2)\). Fix \(i\) with \(i^2=-1\) and define the fractional linear map
\[
z(w)=\frac{1+iw}{1-iw}.
\]
On the projective line, direct algebra gives
\[
z\left(\frac{w}{1-w^2}\right)=z(w)^{-2},
\qquad
z(w^N)=z(w)^{(-1)^t N}.
\]
For the first identity, squaring \(z(w)\) corresponds to the argument \(2w/(1-w^2)\), and \(2=-1\) in characteristic three. The second uses \(i^N=(-1)^ti\).

For finite nonzero \(z(w)\), it follows that \(z(w)^M=1\). Conversely, every nontrivial \(M\)-th root of unity gives a solution by the inverse fractional linear map. The value \(z=1\) corresponds to \(w=0\), which is excluded, and \(z=-1\) cannot occur because \(M\) is odd. The exceptional values \(z=0,\infty\) correspond to \(w=\pm i\), and give the additional root \(X=1\) exactly when \(t\) is odd, by substitution in the equation for \(Y\). Finally, replacing \(w\) by \(-w\) inverts \(z\), so the other roots \(X=w^2-1\) correspond to unordered pairs \(\{z,z^{-1}\}\). Frobenius acts on these pairs by raising their entries to the third power, since changing \(i\) to \(-i\) only inverts the pair. This gives the formula from Frobenius orbit lengths.

## Lifting the irreducibility certificates

When \(t\) is even, if \(M\) is prime and \(h_M=N\), the reduction is irreducible of full degree \(N\). The two exact checks
\[
3^{M-1}\equiv1\pmod M,qquad
\gcd(3^{(M-1)/3}-1,M)=1
\]
prove both conditions here. For every prime \(p\mid M\), the order of three modulo \(p\) then divides \(2N\) and is divisible by \(N=3^t\). This requires \(p\ge N+1>\sqrt M\), so \(M\) is prime. The order modulo \(M\) is \(N\) or \(2N\), in either case giving \(h_M=N\).

When \(t\) is odd and three has order \(M-1\) modulo prime \(M\), the only modular factor degrees are \(1,N-1\). It suffices to rule out a rational linear factor. Use the monic reciprocal \(F(X)=X^N P_N(1/X)\), whose rational roots would be negative integers of absolute value less than \(16\), by the coefficient ratio bound of [Eneström–Kakeya](logarithmic-factor-degrees.md#the-roots-of-the-monic-reciprocals). The [binary Newton polygon](powers-of-two.md#the-valuation-polygons-in-other-degrees) shows the only integer valuations possible for such a root are one and two.

In fact \(F\) has no rational root of valuation one. Since \(N\equiv3\pmod4\), write \(N=H+3\) with \(4\mid H\), and let \(s=s_2(H)\). For an odd integer \(z\), the terms at indices \(H,H+1,H+2,H+3\) give
\[
2^{-(2s+3)}F(2z)\equiv z^3+2z^2+z+2\equiv2\pmod4.
\]
All earlier terms vanish modulo four after the division. For an earlier index \(H-\ell\) with \(\ell\ge3\), the binary Newton polygon up to \(H\) has slopes at most \(1/2\), so the excess valuation over \(2s+3\) is at least \(\ell/2\), hence at least two. For \(\ell=1,2\) and \(H>0\), the binary borrow gives \(s_2(H-1)-s=v_2(H)-1\) and \(s_2(H-2)-s=v_2(H)-2\), which give excesses at least two as well. The four displayed coefficients follow because each central binomial coefficient divided by its highest power of two is odd and its square is one modulo four.

A negative integer of absolute value less than \(16\) and valuation two is \(-4\) or \(-12\). Neither reduces to the unique possible linear root \(1\) of the reciprocal modulo three. Thus no rational linear factor exists. Since the reduction retains degree and is squarefree, its two-factor pattern now forces irreducibility over \(\mathbb Q\).

The [certificate checker](verify-ternary-certificates.py) verifies the listed even exponents with the two modular checks above. For odd exponents it verifies full primality and order by factoring \(M-1\) and testing \(\gcd(3^{(M-1)/q}-1,M)=1\) at every prime \(q\mid M-1\), as well as \(3^{M-1}\equiv1\pmod M\). These imply that the order modulo every prime factor of \(M\) is \(M-1\), hence that the prime factor is \(M\) itself. The theorem does not require any conjecture on primes of the form \(2\cdot3^t\pm1\) for the listed cases.

```sh
python3 verify-ternary-certificates.py
```
