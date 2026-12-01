# A quadratic-over-logarithm gap for equal interval LCMs

Let \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). There are absolute constants \(c_1,c_2>0\) such that, for all sufficiently large \(k\), if \(m\ge n+k\) and \(M(n,k)=M(m,k)\), then
\[
m-n>c_1\frac{k^2}{\log k},\qquad m>c_2 k^2(\log k)^2.
\]
The first inequality sharpens the [near-quadratic gap](near-quadratic-gap.md). The second concerns the position of the later block. Its proof uses a lattice count on the pairs of quotients of a shared prime. The gap bound then uses that position estimate together with a count of all shared divisors. [Erdős Problem 677](https://www.erdosproblems.com/677)

## Consequences of a collision

Write \(d=m-n\), \(L=M(n,k)=M(m,k)\), and \(\mathcal L=\log k\). As in the [factorial and prime-gap bounds](common-divisor-gap.md#consequences-of-a-collision),
\[
\log L\ge k\log((m+1)/k)-O(k),\qquad m\ll d^2/k,
\qquad m\gg k^{40/21}.
\tag{1}
\]
The second bound uses that \(L\) divides the LCM of \(d-k+1,\ldots,d+k-1\). The last uses that the later block is prime-free. In particular \(m\ge k^{19/10}\) for large \(k\), and \(d/k\) tends to infinity by a fixed power.

If \(p>k\) is a prime of \(L\), each block contains exactly one multiple of \(p\). Write them as \((j-q)p\) and \(jp\), so \(j>q\ge1\) and
\[
pq=d+u,\quad |u|<k,qquad pj=m+v,\quad 1\le v\le k.
\tag{2}
\]
Put \(r=m/d\ge1\). Substitution gives \(j\asymp rq\) and \(|j-rq|\ll rkq/d\), with absolute constants.

## The later block starts beyond the quadratic scale

Assume \(m\le c_2 k^2\mathcal L^2\), where \(c_2\le1\) will be small. Thus \(\log(m+k)\le3\mathcal L\) for large \(k\). Fix a small absolute \(\gamma>0\) and take \(Y_0=\gamma k\mathcal L\). For primes \(p>Y_0\), the pairs (2) have \(q\le Q_0=(d+k)/Y_0\). On each dyadic range \(Q\le q<2Q\) their images \((q,j-rq)\) lie in the symmetric rectangle
\[
R_Q=\{(x,y): |x|\le2Q,\ |y|\le C rkQ/d\}
\]
for an absolute \(C\). These images belong to the determinant-one lattice \(\Lambda=\{(a,b-ra):a,b\in\mathbb Z\}\). The rectangles, for dyadic \(Q\le Q_0\), are nested.

If a symmetric rectangle \(R\) contains two linearly independent vectors of \(\Lambda\), then \(\#(\Lambda\cap R)\le4\operatorname{area}(R)\). To see this, let the two vectors generate a sublattice of index \(D\) with a centered fundamental parallelogram contained in \(R\). In each coset, translates of that parallelogram by the points of the coset in \(R\) have disjoint interiors in \(2R\). Each has area \(D\). Summing over the \(D\) cosets gives the estimate.

Thus any rectangle containing two independent vectors contributes at most \(O(rkQ^2/d)\) pairs. For each pair the interval for \(p\) has length \(k/j\ll k/(rQ)\) by (2), and contains \(O(1+k/(rQ))\) integers. Summing over these dyadic ranges, the number of primes they account for is at most
\[
O\left(\frac{mk}{Y_0^2}+\frac{k^2}{Y_0}\right)
=O\left(\frac{c_2}{\gamma^2}k\right)+o(k).
\tag{3}
\]
All other rectangles have their lattice points in a single common line through the origin, by nesting. In the original \((q,j)\) coordinates, a line containing a prime's pair has a primitive direction \((b,a)\) with coprime integers \(a>b\ge1\), by \(j>q\ge1\). Every prime from these rectangles has \(a\mid j\) and hence its later multiple is divisible by \(a\).

There must be at least one such prime for small enough \(\gamma\) and \(c_2/\gamma^2\). Indeed, the primes at most \(Y_0\) number \(O(\gamma k)\) by Chebyshev, the other exceptions satisfy (3), and (1) forces a positive absolute multiple of \(k\) distinct prime factors in \(L\). For this primitive direction, consider the product of the later terms not divisible by \(a\). Its log is at least
\[
(1-1/a)k\log(m+1)-O(\mathcal L).
\]
Primes greater than \(Y_0\) in this product come only from (3). Each contributes at most \(\log(m+k)\) since it can divide at most one later term. The small primes contribute at most
\[
(1-1/a)k\log Y_0+O(\gamma k\mathcal L)+o(k\mathcal L).
\]
For \(p\nmid a\), the Chinese remainder theorem gives \((1-1/a)k/p^e+O(1)\) terms divisible by \(p^e\) outside the multiples of \(a\). Sum over the prime powers, using \(\sum_{p\le x}\log p/(p-1)\le\log x+O(1)\), as in the [earlier bound](near-quadratic-gap.md#prime-factor-weight-outside-the-forced-residue-class). The errors total \(O(\pi(Y_0)\log(m+k))=O(\gamma k\mathcal L)\). For the primes dividing \(a\), the additional main terms total \(O(k\log\log(3a))=o(k\mathcal L)\). In fact \(\sum_{p\mid a}\log p/(p-1)\ll\log\log(3a)\), by splitting at \(\log(3a)\) and using \(\sum_{p\mid a}\log p\le\log a\) on the upper part. Here \(a\le m+k\).

The lower bound on the log of the product is at least \((1-1/a)k\mathcal L+(9/20-o(1))k\mathcal L\) by (1) and \(a\ge2\). The upper bound is at most \((1-1/a)k\mathcal L+O((\gamma+c_2/\gamma^2)k\mathcal L)+o(k\mathcal L)\). Choose \(\gamma\) small, then \(c_2/\gamma^2\) small enough to contradict this inequality. This establishes the position bound.

## Using the position bound to separate the blocks

Assume \(d\le c_1 k^2/\mathcal L\), with \(c_1\le1\) small. From (1), \(\log(m+k)\le4\mathcal L\) for large \(k\), and there are at least \(c_0 k\) distinct prime factors in \(L\) for an absolute \(c_0>0\). Put \(Z_0=k\sqrt{\mathcal L}\) and \(Z_1=E\sqrt m\), where \(E\) is a large absolute constant. The position bound ensures \(Z_1>Z_0\) for large \(k\). Primes up to \(Z_0\) number \(o(k)\).

For \(s\ge Z_1\) count all integers dividing both a later term and a term in the difference window. The [quotient count](common-divisor-gap.md#larger-shared-divisors) gives
\[
O\left(\frac d{Z_1}+\frac{kd}{m}\log(2d)
        +\frac{mk}{Z_1^2}+\frac{k^2}{Z_1}\right)
= O(k/E^2)+o(k).
\tag{4}
\]
Indeed, \(m>c_2 k^2\mathcal L^2\) makes the first, second and fourth terms \(o(k)\) under \(d\le c_1 k^2/\mathcal L\). The third term is \(k/E^2\).

For the intermediate divisors, use dyadic intervals \(I\subset[Y,2Y]\) with \(Z_0\le Y<Z_1\). A shared divisor \(s\) satisfies \(\|m/s\|,\|d/s\|\le \epsilon_0=k/Y\). Let \(\chi\) be the indicator of \(\|x\|\le2\epsilon_0\) on the circle. Convolve \(\epsilon_0^{-1}(\chi*\chi)\) with the Fejér kernel of degree less than \(H=\lfloor E Y/k\rfloor\). The resulting trigonometric polynomial is a nonnegative majorant of the indicator of \(\|x\|\le\epsilon_0\) for large enough \(E\). Indeed, the triangle \(\epsilon_0^{-1}(\chi*\chi)\) is at least two on \(\|x\|\le2\epsilon_0\), and the kernel has mass \(1-O(E^{-1})\) on \(\|x\|\le\epsilon_0\), by its geometric sum formula. The majorant has mean \(O(\epsilon_0)\) and absolute sum of coefficients \(O(1)\), since the triangle's coefficients are bounded by \(O(\min(\epsilon_0,1/(\epsilon_0 h^2)))\) for \(h\ne0\).

The product of the two majorants contributes \(O(k^2/Y)\) from the constant term. For every nonzero pair of frequencies, \(T=h_1m+h_2d\) satisfies \(|T|\gg d\), since \(Hd/m\le E^2\sqrt d/k=o(1)\). Also \(|T|/Y\ll Em/k\). The [first and second derivative estimates](common-divisor-gap.md#smaller-shared-divisors) bound the sum of the reciprocal phase by
\[
O\left(Y^2/d+\sqrt{Em/k}+\sqrt Y\right).
\]
The product coefficients have absolute sum \(O(1)\). Over all dyadic intervals, the first and last terms sum geometrically, while there are \(O(\mathcal L)\) copies of the middle term. The total intermediate count is therefore
\[
O\left(k^2/Z_0 + Z_1^2/d + \mathcal L\sqrt{Em/k}+\sqrt{Z_1}\right)
=O(c_1\sqrt E\,k)+o(k).
\tag{5}
\]
To obtain the final bound, use \(m\ll d^2/k\) from (1). In particular \(Z_1^2/d\ll E^2d/k=o(k)\) for fixed \(E\).

Fix \(E\) sufficiently large that (4) accounts for fewer than \(c_0k/4\) prime factors for large \(k\), and then \(c_1\) sufficiently small that (5) accounts for fewer than \(c_0k/4\). Together with the primes up to \(Z_0\), this contradicts the lower bound \(c_0k\) on the number of prime factors.
