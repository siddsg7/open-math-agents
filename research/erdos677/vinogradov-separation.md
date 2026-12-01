# A Vinogradov–Selberg bound for separating equal interval LCMs

For the published \(k^{3/2-o(1)}\) gap bound of Danesh and Bianchetti and a later improvement, see the [polynomial separation result](polynomial-gap.md).

There is an absolute constant \(c_0>0\) such that, for all sufficiently large \(k\), the intervals \(n+1,\ldots,n+k\) and \(m+1,\ldots,m+k\) cannot have the same least common multiple when
\[
k\le m-n\le c_0 k\frac{(\log k)^{3/2}}{(\log\log k)^{1/2}}.
\]
This advances the [log-log separation bound](loglog-separation.md) for [Erdős Problem 677](https://www.erdosproblems.com/677).

## Reducing a collision to a divisor count

Suppose the LCMs agree and are equal to \(L\). Put \(D=m-n+k-1\). Each maximal prime power in \(L\) divides a positive difference between a term of one block and a term of the other, so it is at most \(D\). Also
\[
\frac{(m+1)\cdots(m+k)}{L}\mid(k-1)!.
\]
Indeed, at any prime power the multiples in the later block beyond the first number at most \(\lfloor(k-1)/p^j\rfloor\). Thus
\[
k\log(m+1)\le \log L+\log((k-1)!)\le\psi(D)+\log((k-1)!).
\tag{1}
\]
Here \(\psi(D)=\sum_{p^a\le D}\log p\ll D\), with an absolute constant. Write \(U=\log k\). In the claimed range, for fixed \(c_0\) and sufficiently large \(k\), (1) gives
\[
\log(m+k)\le C_1 c_0\frac{U^{3/2}}{(\log U)^{1/2}}
\tag{2}
\]
with an absolute \(C_1\). We may assume \(m>k^{3/2}\), since otherwise the Baker–Harman–Pintz prime-in-short-interval theorem gives a prime in the later block that exceeds every term of the first block. [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)

For integer \(s\ge1\), let \(N(s)=\lfloor(m+k)/s\rfloor-\lfloor m/s\rfloor\). For any \(Y\) with \(k\le Y\le D\) we will show
\[
\sum_{Y<p\le2Y}N(p)\ll \frac{k}{\log k},
\tag{3}
\]
where \(p\) is prime. In fact the estimate is for whole dyadic blocks, including a last block that can extend beyond \(D\).

## Upper-bound sieve and reciprocal sums

On \((Y,2Y]\) use the nonnegative Selberg weight \(w_Y\) from Green and Harper. It satisfies
\[
w_Y(p)\ge1,\qquad
\sum_{Y<s\le2Y}w_Y(s)\ll\frac{Y}{\log Y},\qquad
w_Y(s)=\sum_{\substack{\ell\mid s\\\ell\le Y^{1/2}}}\lambda_\ell,
\quad
\sum_\ell\frac{|\lambda_\ell|}{\ell}\ll(\log Y)^3.
\]
These are the three weight properties immediately preceding their equation (4.2). In particular,
\[
k\sum_{Y<s\le2Y}\frac{w_Y(s)}s\ll\frac{k}{\log k}.
\tag{4}
\]
[Green–Harper, *Inverse questions for the large sieve*, pp. 16–17](https://wrap.warwick.ac.uk/id/eprint/107458/7/WRAP-inverse-questions-large-sieve-Green-2018.pdf#page=17)

To replace \(k/s\) in (4) by \(N(s)\), write \(s=\ell a\) and treat the two centered fractional-part sums at \(X=m,m+k\) separately. Let \(A=Y/\ell\) and \(1\le h\le H=\lfloor U^{16}\rfloor\). We claim that
\[
\Big|\sum_{A<a\le2A}e\!\left(\frac{hX}{\ell a}\right)\Big|\ll A U^{-16}
\tag{5}
\]
uniformly in \(\ell\le Y^{1/2}\). Put \(T=hX/\ell\) and note \(A\ge k^{1/2}\).

If \(T\ge A^5\), apply the Vinogradov reciprocal-sum estimate in Green–Harper, Proposition 4.3 and its proof, which gives \(O(A\exp(-c\log^3 A/\log^2 T))\) with absolute \(c>0\). Floor endpoints affect the sum by at most a constant. With (2), \(\log T\le 2C_1c_0 U^{3/2}/\sqrt{\log U}\) for all sufficiently large \(k\), while \(\log A\ge U/2\). Choosing the absolute \(c_0>0\) small enough makes \(c\log^3 A/\log^2 T\ge20\log U\). [Reciprocal-sum estimate, Green–Harper, equation after Proposition 4.3](https://wrap.warwick.ac.uk/id/eprint/107458/7/WRAP-inverse-questions-large-sieve-Green-2018.pdf#page=18)

If \(T<A^5\), use the classical exponent pair \((\kappa,\lambda)=A_{\rm vdC}^4(1/2,1/2)=(1/62,57/62)\), where \(A_{\rm vdC}\) denotes the exponent-pair transformation. The bound is
\[
O\bigl((T/A^2)^\kappa A^\lambda+A^2/T\bigr).
\]
The first term is at most \(A^{1-2/62}\). In the second, \(A/T=Y/(hX)\le k^{-1/2}U^{O(1)}\), since \(m>k^{3/2}\) and \(Y\le D\). Both cases give (5). [Classical exponent pairs and reciprocal phases](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

The truncated fractional-part bound with cutoff \(H\) now bounds each sum over \(a\) by \(O(AU^{-15})\), including the truncation error \(O(A/H)\). After multiplying by the sieve coefficients, the error for the whole dyadic block is
\[
O\!\left(YU^{-15}\sum_\ell\frac{|\lambda_\ell|}{\ell}\right)=O(YU^{-12})=o(k/U).
\]
Since \(N(s)\ge0\) and each prime is majorized by \(w_Y\), this and (4) prove (3).

## Contradiction

The primes \(p\le k\) and all higher prime powers \(p^a\le D\), \(a\ge2\), contribute \(O(k)\) to \(\log L\). The first fact is Chebyshev's bound and the second follows from \(D\ll kU^{3/2}\) and \(\sum_{a\ge2}\sum_{p\le D^{1/a}}\log p=O(\sqrt D\log^2 D)\). Each contributing prime \(k<p\le D\) has \(N(p)=1\) and contributes at most \(\log D\). There are \(O(1+\log(D/k))=O(\log U)\) dyadic blocks in (3), so
\[
\log L\ll k+(\log D)\frac{k}{\log k}\log U\ll k\log U.
\]
Returning to (1) yields \(m+1\le k(\log k)^{O(1)}\). This contradicts the remaining range \(m>k^{3/2}\), proving the separation.
