# A log-log improvement for the separation of equal interval LCMs

For the published \(k^{3/2-o(1)}\) gap bound of Danesh and Bianchetti and a later improvement, see the [polynomial separation result](polynomial-gap.md).

Put \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\) and set
\[
C_* = \frac1{\log 2}=1.44269\ldots.
\]
For every fixed \(0<C<C_*\) and all sufficiently large \(k\), we have
\[
M(n,k)\ne M(m,k)
\qquad\text{whenever}\qquad
k\le m-n\le Ck\log k\log\log k.
\]
This strengthens the [fixed-multiple bound](superlogarithmic-separation.md) for [Erdős Problem 677](https://www.erdosproblems.com/677). The proof makes the differencing estimates uniform in a slowly growing number of steps.

## Common LCM and the sieve

Assume equal LCMs \(L\), set \(D=m-n+k-1\), and suppose \(D\le Ck\log k\log\log k+k\). As in the [previous proof](superlogarithmic-separation.md), each maximal prime power of \(L\) is at most \(D\), and
\[
k\log(m+1)\le\log L+\log((k-1)!)\le\psi(D)+\log((k-1)!).
\tag{1}
\]
The classical prime number theorem error gives \(\psi(D)=D+o(k)\) uniformly in this range, so
\[
\frac{\log(m+1)}{\log k}\le 1+C\log\log k+o(1).
\tag{2}
\]
For \(m\le k^{3/2}\), a prime in the later block already rules out equality by the prime-in-short-interval theorem. We assume \(m>k^{3/2}\). [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) · [Prime number theorem error estimate](https://www.sciencedirect.com/science/article/abs/pii/S0022247X23004638)

Choose fixed \(0<\tau<1/2\) and \(\alpha,\beta\) such that
\[
0<\alpha<\beta<1-\frac{C\log 2}{1-\tau}.
\]
Such choices exist because \(C<C_*\). Let \(Z=(\log k)^\alpha\) and \(P(Z)=\prod_{q\le Z}q\), with the product over primes. Put
\[
N(s)=\lfloor(m+k)/s\rfloor-\lfloor m/s\rfloor.
\]
We prove the uniform estimate
\[
\sum_{\substack{k<s\le D\\(s,P(Z))=1}}N(s)
=k\log(D/k)\prod_{q\le Z}(1-1/q)+o(k).
\tag{3}
\]
For each \(\ell\mid P(Z)\), the unfloored sum over \(a\) with \(k<\ell a\le D\) gives \((k/\ell)\log(D/k)+O(1)\). To prove (3), it suffices to show that the two centered fractional-part sums, at \(X=m\) and \(X=m+k\), each have error \(O(k\exp(-\tfrac12(\log k)^\beta))\) uniformly in \(\ell\). Indeed, \(2^{\pi(Z)}=\exp(O(Z/\log Z))\) is small enough to sum these errors in inclusion–exclusion.

## Uniform estimates for the reciprocal phase

Write \(Y=\log X/\log k\). By (2) and \(m>k^{3/2}\),
\[
\tfrac32\le Y\le 1+C\log\log k+o(1).
\]
On each dyadic interval in the \(a\)-sum use scale \(A=P/\ell\), where \(k\le P\le D\), and let \(I\subset[A,2A]\) denote the actual interval. Since \(\log\ell\le\log P(Z)=O(Z)\), we have \(A=k^{1+o(1)}\) and \(\log A/\log k=1+O((\log k)^{\alpha-1})\) uniformly. Take Fourier frequencies
\[
1\le h\le H_F:=\left\lfloor\exp((\log k)^\beta)\right\rfloor,
\quad f(t)=\frac{hX}{\ell t}.
\]
We show that \(\sum_{a\in I}e(f(a))\), normalized by \(A\), is \(O(\exp(-2(\log k)^\beta))\), with \(e(v)=\exp(2\pi i v)\).

Set
\[
j=\max\left(0,\left\lfloor\frac{Y-2}{1-\tau}\right\rfloor\right),
\qquad H=\lfloor k^{\tau}\rfloor.
\]
Then \(j\le(C/(1-\tau)+o(1))\log\log k\), and \(jH=o(A)\). At each of the \(j\) differencing steps use shifts \(1\le u<H\), and call a shift good if \(u\ge Hk^{-\tau/(4(j+1))}\). The proportion of discarded shifts is at most \(k^{-\tau/(4(j+1))}\).

For fixed good shifts \(u_1,\ldots,u_j\), let \(g=\Delta_{u_1}\cdots\Delta_{u_j}f\), where \(\Delta_u f(t)=f(t+u)-f(t)\). Its second derivative is the integral of \(f^{(j+2)}\) over the shift box. The derivative has constant sign and
\[
\frac{(j+2)!hX}{\ell(3A)^{j+3}}\prod_i u_i
\le |g''(t)|\le
\frac{(j+2)!hX}{\ell A^{j+3}}\prod_i u_i
\]
on the interval of the differenced sum. Let \(\Lambda\) be the right bound and \(\mu\) the left bound. The entire range of possible logarithmic exponents \(\log|g''|/\log k\) differs from \(Y-3-(1-\tau)j\) by a number between \(-\tau/4-o(1)\) and \(o(1)\). This follows from the shift cutoff and the facts that \(\log h=o(\log k)\), \(j=O(\log\log k)\), and \(j|\log A-\log k|=o(\log k)\). The choice of \(j\) puts \(Y-3-(1-\tau)j\) in \([-3/2,-\tau]\). In particular, for large \(k\),
\[
k^{-8/5}\le \mu\le\Lambda\le k^{-\tau/2},
\qquad \Lambda/\mu=3^{j+3}=k^{o(1)}.
\]

The second derivative estimate in the form \(O((A\Lambda+1)/\sqrt{\mu})\) now bounds the normalized sum by \(O_\tau(k^{-\tau/8})\). For this form, partition according to the nearest integer to \(g'(t)\). Where the distance is less than \(\sqrt\mu\), the lower bound on \(|g''|\) gives subintervals of length \(O(1/\sqrt\mu)\). On the complementary intervals, the first derivative estimate for a monotone derivative gives the same bound. There are \(O(A\Lambda+1)\) subintervals because \(g'\) is monotone and has variation at most \(A\Lambda\). The two terms after normalizing are \(O((\Lambda/\mu)\sqrt\mu+(A\sqrt\mu)^{-1})\), both sufficiently small. [First and second derivative estimates](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

For completeness, let \(T_s\) be the supremum of the absolute normalized sums after \(s\) good shifts, with all admissible summation subintervals. The ordinary van der Corput differencing inequality with \(H\le A\) gives
\[
T_s^2\ll H^{-1}+k^{-\tau/(4(j+1))}+T_{s+1}
\qquad(0\le s<j).
\]
The implicit constant is absolute. The two explicit errors bound the zero shift and the discarded shifts, respectively. Iteration, with the terminal second derivative bound, yields
\[
T_0\ll\exp\left(-\frac{\tau\log k}{8(j+1)2^j}\right).
\]
For \(j=0\) use the terminal estimate directly. To see that the constant stays absolute when \(j>0\), apply \(T_s\le\sqrt{C_0(E+T_{s+1})}\) repeatedly with \(E\ll k^{-\tau/(4(j+1))}\) and use that \(E\le E^{1/2}\le E^{1/4}\) for \(0\le E\le1\). The exponent grows as at least \((\log k)^{1-C\log 2/(1-\tau)-o(1)}\), which is faster than \((\log k)^\beta\). This proves the needed exponential-sum estimate.

The truncated fractional-part bound contributes \(O(A/H_F)\) plus the sum of these exponential bounds weighted by \(1/h\). Summing over dyadic intervals gives the required fractional-part error, since \(D\ll k\log k\log\log k\). Applying inclusion–exclusion proves (3). [Truncated fractional-part bound](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

## Contradiction by a prime in the later block

The primes at most \(k\) and higher prime powers at most \(D\) contribute \(O(k)\) to \(\log L\). Every contributing prime greater than \(k\) is counted by the left side of (3). Mertens' product theorem and \(\log(D/k)\le\log\log k+\log\log\log k+O(1)\) show that this side is at most
\[
\left(\frac{e^{-\gamma_E}}{\alpha}+o(1)\right)k.
\]
Using the weight \(\log D\) for each such prime and substituting in (1) now gives
\[
m\le k^{1+e^{-\gamma_E}/\alpha+o(1)}.
\]
Thus \(m\le k^{B}\) for some fixed \(B\), even if \(\alpha\) is very small. Now repeat the divisor sieve with \(Z=(\log k)/100\) and a fixed classical exponent pair, as in the [fixed-multiple proof](superlogarithmic-separation.md#uniform-counts-in-divisibility-classes). That proof's power saving for the individual divisor sums holds unchanged for \(D\ll k\log k\log\log k\), since the dyadic parameter is still \(k^{1+o(1)}\). Mertens' theorem now gives \(\log L\le (e^{-\gamma_E}+o(1))k\log k\) because \(\log Z=\log\log k+O(1)\), where \(\gamma_E\) is Euler's constant. By (1) again, \(m\le k^{1+e^{-\gamma_E}+o(1)}\). The elementary bound \(e^{-\gamma_E}\le 2/e<4/5\) follows from \(\gamma_E\ge1-\log 2\). Hence \((m+k)^{21/40}<k\) for sufficiently large \(k\). A prime in the later block supplied by Baker–Harman–Pintz gives the contradiction.
