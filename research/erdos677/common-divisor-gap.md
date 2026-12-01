# A 40/21 gap exponent for equal interval LCMs

Write \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). For each fixed \(\eta>0\) and all sufficiently large \(k\), if \(m\ge n+k\) and \(M(n,k)=M(m,k)\), then
\[
m-n>k^{40/21-\eta}.
\]
This improves the [\(17/10\) exponent](seventeen-tenths-gap.md). The proof counts all sufficiently large shared divisors by two complementary estimates. Its only result on the distribution of primes beyond the elementary upper bound for \(\pi(x)\) is the Baker–Harman–Pintz prime-gap theorem. [Erdős Problem 677](https://www.erdosproblems.com/677) · [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)

The [rational constraint on the quotients](near-quadratic-gap.md) improves this to exponent \(2-\eta\).

## Consequences of a collision

Suppose a collision has \(d=m-n\le k^{40/21-\eta}\), and write
\[
L=M(m,k),\qquad K=\operatorname{lcm}(d-k+1,\ldots,d+k-1).
\]
Each maximal prime power in \(L\) divides the difference of an earlier and a later term, so \(L\mid K\). Product bounds for consecutive terms give
\[
\log L\ge k\log((m+1)/k)-O(k),
\quad
\log K\le2k\log(d/k)+O(k),
\quad
m\ll d^2/k.
\tag{1}
\]
The [factorial bounds](polynomial-gap.md) give these estimates directly. In particular \(d/k\to\infty\) once the lower bound on \(m\) below is used.

The later block contains no prime because any prime in it exceeds the earlier terms. The prime-gap theorem gives \(m\gg k^{40/21}\). Hence
\[
d/m\ll k^{-\eta},\qquad d\le k^{2-\eta},\qquad \log(m+k)=O(\log k).
\tag{2}
\]

Let \(Y_0=k(\log k)^{1/2}\). Call an integer \(s\) a shared divisor if it divides a term in the later block and a term in the difference window. We show that the number of shared divisors with \(s\ge Y_0\) is \(o(k)\).

## Larger shared divisors

Fix a small \(\delta>0\), depending only on \(\eta\), and put \(Y_1=\max(Y_0,\sqrt m\,k^\delta)\). A shared divisor \(s\ge Y_1\) gives positive quotients \(q,j\) with
\[
sq=d+u,\quad |u|<k,\qquad sj=m+v,\quad 1\le v\le k.
\]
Here \(q\le Q=(d+k)/Y_1\), and
\[
\left|j-\frac{m}{d}q\right|\ll\frac{mk}{d^2}q.
\]
Indeed, substitute \(j=q(m+v)/(d+u)\) and use \(d\gg k\), \(m\ge d\). Thus there are \(O(1+mkq/d^2)\) possible integers \(j\) for each \(q\). For fixed \(q,j\), the constraint on \(sj\) places \(s\) in an interval of length \(k/j\ll kd/(mq)\), since \(j\asymp mq/d\). If \(Q<1\) there are no such divisors. Otherwise, summing the resulting product of bounds gives
\[
\#\{s\ge Y_1\}\ll
\frac d{Y_1}+\frac{kd}{m}\log(2d)+\frac{mk}{Y_1^2}+\frac{k^2}{Y_1}=o(k).
\tag{3}
\]
The first term is small by \(d\le k^{2-\eta}\) and \(Y_1\ge Y_0\). The second uses \(d/m\ll k^{-\eta}\), and the last two use the definition of \(Y_1\).

## Smaller shared divisors

It remains to consider dyadic intervals \(I\subset[Y,2Y]\) in \([Y_0,Y_1)\). If this range is nonempty then \(Y_1=\sqrt m\,k^\delta\). A shared divisor must satisfy
\[
\|m/s\|\le k/Y,\qquad \|d/s\|\le k/Y
\]
where \(\|\cdot\|\) is distance to the nearest integer. Set \(\epsilon=k/Y\). Use a smooth periodic majorant of \(\|x\|\le\epsilon\), formed by scaling and periodizing a fixed nonnegative smooth function supported on \([-2,2]\) and at least one on \([-1,1]\). Its Fourier coefficients have mean \(O(\epsilon)\), absolute sum \(O(1)\), and satisfy \(|\widehat g(h)|\ll_J\epsilon(1+\epsilon|h|)^{-J}\) for each fixed \(J\).

Multiply the two majorants, and truncate both Fourier series at \(H=\lfloor(Y/k)k^\delta\rfloor\). The discarded tail contributes \(O(k^{-1})\) per dyadic interval if \(J\) is chosen sufficiently large. The constant term contributes \(O(k^2/Y)\). Each remaining numerator is \(T=h_1m+h_2d\), with \(|h_i|\le H\). If \(h_1=0\), then \(|T|\ge d\). Otherwise \(|T|\ge m-Hd\), and
\[
\frac{Hd}{m}\le \frac{d}{k\sqrt m}k^{2\delta}\le \frac{\sqrt d}{k}k^{2\delta}\le k^{-\eta/2+2\delta}=o(1).
\]
Taking \(\delta<\eta/8\) therefore gives \(|T|\gg d\) in both cases. Also \(|T|/Y\ll (m/k)k^\delta\).

For the reciprocal phase on \([Y,2Y]\), the first-derivative bound gives \(O(Y^2/|T|)\) when \(|T|\le Y^2/2\). For larger \(|T|\) the second-derivative bound gives \(O(\sqrt{|T|/Y}+\sqrt Y)\). Consequently both cases are bounded by
\[
O\left(\frac{Y^2}{|T|}+\sqrt{\frac{|T|}{Y}}+\sqrt Y\right).
\tag{4}
\]
The first term is \(O((m/d)k^{2\delta})=O(k^{1-\eta+2\delta})\) by (1) and (2). The second is \(O((d/k) k^{\delta/2})=O(k^{1-\eta+\delta/2})\). For the last, \(Y\le \sqrt m\,k^\delta\ll d k^{-1/2+\delta}\), so it too saves a fixed power of \(k\). The sum of the absolute Fourier coefficients is bounded. Therefore the number of shared divisors below \(Y_1\) is
\[
O\left(\sum_Y k^2/Y + k^{1-c}\log k\right)
=O\left(k^2/Y_0+k^{1-c}\log k\right)=o(k)
\]
for some fixed \(c>0\). [First and second derivative estimates](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

## Contradiction

Every prime factor of \(L\) greater than \(Y_0\) is one of the \(o(k)\) shared divisors. The other prime factors number at most \(\pi(Y_0)\ll k/(\log k)^{1/2}=o(k)\). Each maximal prime power in \(L\) is at most \(m+k\), so \(\log L=o(k\log k)\). This contradicts the first inequality in (1) and \(m\gg k^{40/21}\).
