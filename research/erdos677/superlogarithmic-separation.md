# Interval LCM collisions require more than any fixed multiple of k log k

For the published \(k^{3/2-o(1)}\) gap bound of Danesh and Bianchetti and a later improvement, see the [polynomial separation result](polynomial-gap.md).

Let \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). **For every fixed \(C>0\), if \(k\) is sufficiently large and \(k\le m-n\le Ck\log k\), then \(M(m,k)\ne M(n,k)\).** Equivalently, along any sequence of collisions with lengths tending to infinity, the ratio \((m-n)/(k\log k)\) tends to infinity. The question of collisions at larger separations remains open. [Erdős Problem 677](https://www.erdosproblems.com/677)

## Two bounds on a common LCM

Suppose the LCMs are equal to \(L\), and set \(D=m-n+k-1\). Every maximal prime power dividing \(L\) divides a term in each block, so it divides a positive difference at most \(D\). Therefore \(\log L\le\psi(D)\), where \(\psi(D)=\sum_{p^a\le D}\log p\). On the other hand, the later block's product divided by its LCM divides \((k-1)!\), since for every prime power \(q\), the number of its multiples beyond the first is at most \(\lfloor(k-1)/q\rfloor\). Thus
\[
k\log(m+1)\le\log L+\log((k-1)!).
\tag{1}
\]
If \(D\le Ck\log k+k\), the prime number theorem and (1) imply \(m\le k^B\) for a fixed \(B\) depending only on \(C\), for example \(B=C+2\) for large \(k\). If \(m\le k^{3/2}\), the Baker–Harman–Pintz theorem already rules out equality. Indeed, taking \(x=m+k\), it supplies a prime in \([x-x^{21/40},x]\), and \(x^{21/40}<k\). Such a prime is in the later block and exceeds every term of the earlier one. [Previous separation proof](lcm-separation.md) · [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)

## Counting possible large prime divisors

We work uniformly with \(k^{3/2}<m\le k^B\) and \(D\le Ck\log k+k\). Primes \(p\le k\) and higher powers \(p^a\le D\) with \(a\ge2\) contribute at most \(O(k)\) to \(\log L\). This follows from the prime number theorem for \(\sum_{p\le k}\log p\), and from the bound \(O(\sqrt D\log^2D)=o(k)\) for the summed logarithmic weights of higher prime powers. For \(k<p\le D\), the prime can occur at most once in the later block and its square exceeds \(D\) for large \(k\). Its contribution is present only if
\[
N(p)=\left\lfloor\frac{m+k}{p}\right\rfloor-\left\lfloor\frac{m}{p}\right\rfloor=1.
\]

Put \(z=(\log k)/100\) and \(P(z)=\prod_{q\le z,\ q\text{ prime}}q\). All primes greater than \(k\) are coprime to \(P(z)\). We will show
\[
\sum_{\substack{k<s\le D\\(s,P(z))=1}}N(s)\le (e^{-\gamma_E}+o(1))k,
\tag{2}
\]
where \(\gamma_E\) is Euler's constant. The sum includes all rough integers, so (2) also bounds the number of contributing primes.

### Uniform counts in divisibility classes

For \(\ell\mid P(z)\), inclusion–exclusion uses
\[
\sum_{k/\ell<a\le D/\ell}
\left(\left\lfloor\frac{m+k}{\ell a}\right\rfloor
      -\left\lfloor\frac m{\ell a}\right\rfloor\right)
 =\frac{k}{\ell}\log\frac{D}{k}+O_{B,C}(k^{1-\eta})
\tag{3}
\]
for some fixed \(\eta>0\). To establish this, the harmonic sum of the differences of the unfloored expressions gives the displayed main term with error \(O(1)\). For the floor errors, split \((k/\ell,D/\ell]\) into intervals with \(a\asymp P/\ell\), \(k\le P\ll_C k\log k\), and bound the centered fractional-part sums for \(X/(\ell a)\) at \(X=m,m+k\).

Use the classical exponent pair
\[
(\kappa,\lambda)=A^j(1/2,1/2)
  =\left(\frac{1}{2^{j+2}-2},\,1-\frac{j+1}{2^{j+2}-2}\right)
\]
with a fixed integer \(j\ge0\) large enough that \(j+3>B\). For frequency \(h\ge1\), the reciprocal phase on a dyadic interval has amplitude \(hX/P\) and length scale \(P/\ell\). The exponent-pair estimate gives
\[
\left|\sum_a e\!\left(\frac{hX}{\ell a}\right)\right|
\ll_j
\left(\frac{hX\ell}{P^2}\right)^\kappa
\left(\frac{P}{\ell}\right)^\lambda
+\frac{P^2}{hX\ell}.
\]
It applies on any subinterval of the dyadic block. For \(1\le h\le k^\rho\) with a sufficiently small fixed \(\rho>0\), the first term is at most
\[
k^{\lambda+\kappa(B-2+\rho)+o(1)}
 =k^{1-\kappa(j+3-B-\rho)+o(1)}.
\]
Here \(\ell^{\kappa-\lambda}\le1\). The second term is \(O_C(k^{1/2}\log^2 k)\). The truncated Fourier bound for the centered fractional part adds \(O((P/\ell)k^{-\rho})\) and multiplies the exponential-sum bound by at most a logarithmic factor. Summing the dyadic blocks leaves a fixed power saving, proving (3). [Olivier Robert, equations (5), (20) and the \(A\)-process](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

By the prime number theorem, \(P(z)=k^{1/100+o(1)}\), so all dyadic scales above are large, and \(2^{\pi(z)}=k^{o(1)}\). Inclusion–exclusion using (3) therefore gives
\[
\sum_{\substack{k<s\le D\\(s,P(z))=1}}N(s)
=k\log(D/k)\prod_{q\le z}\left(1-\frac1q\right)+o(k).
\]
The product is over primes. By Mertens' product theorem it is \((e^{-\gamma_E}+o(1))/\log z\), and \(\log(D/k)\le\log\log k+O_C(1)\) while \(\log z=\log\log k+O(1)\). This proves (2).

## Finishing the separation bound

Using (2) with weight at most \(\log D\) on the large primes,
\[
\log L\le (e^{-\gamma_E}+o(1))k\log k.
\]
Substituting into (1) yields \(m\le k^{1+e^{-\gamma_E}+o(1)}\). In particular, \(m\le k^{9/5}\) for large \(k\), since \(\gamma_E\ge 1-\log 2\) gives \(e^{-\gamma_E}\le 2/e<4/5\). Now \((m+k)^{21/40}<k\), so the same prime-in-short-interval theorem gives a prime in the later block. Because this prime exceeds the whole earlier block, the LCMs cannot coincide.
