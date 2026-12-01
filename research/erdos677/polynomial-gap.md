# A separation exponent above three halves for equal interval LCMs

Let \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). For every fixed \(\eta>0\) and all sufficiently large \(k\), equality \(M(n,k)=M(m,k)\) with \(m\ge n+k\) implies
\[
m-n>k^{112/73-\eta}.
\]
The exponent \(112/73=1.534246\ldots\) improves the \(k^{3/2-o(1)}\) lower bound of Danesh and Bianchetti. The proof counts a set of primes that divide the LCM of the possible differences and are absent from the later block. [Erdős Problem 677](https://www.erdosproblems.com/677) · [Danesh–Bianchetti, Theorems 17 and 23](https://ijmttjournal.org/public/assets/volume-72/issue-9/IJMTT-V72I9P101.pdf)

## The LCM of the differences

Suppose the two blocks have equal LCM \(L\), and write \(d=m-n\) and
\[
K=\operatorname{lcm}(d-k+1,\ldots,d+k-1).
\]
Every maximal prime power in \(L\) divides a positive difference between a term of the later block and a term of the earlier one. Therefore \(L\mid K\).

For a block of \(h\) consecutive positive integers with product \(P\) and LCM \(C\),
\[
P/C\mid(h-1)!,
\qquad
C\mid\frac{P}{(h-1)!}\operatorname{lcm}(1,\ldots,h-1).
\tag{1}
\]
For each prime power \(p^j\), the number of multiples in the block beyond the first is at most \(\lfloor(h-1)/p^j\rfloor\), giving the first divisibility. For \(p^j\le h-1\), the number of multiples is at least \(\lfloor(h-1)/p^j\rfloor\) and the last LCM supplies one additional unit at that level. For larger powers the factorial contributes nothing, giving the second divisibility by summation over levels. The quotient \(P/(h-1)!\) is integral by the binomial formula. It follows from Stirling's formula and Chebyshev's bound that
\[
\log L\ge k\log((m+1)/k)-O(k),\qquad
\log K\le2k\log(d/k)+O(k),
\qquad m+1\ll d^2/k .
\tag{2}
\]
Here \(d\ge k\), so replacing \(d+k-1\) by \(d\) in the upper estimate changes the bound by \(O(k)\).

The later block is prime-free, since a prime in it exceeds all the earlier terms. Baker–Harman–Pintz implies \(m\gg k^{40/21}\), hence \(m\ge k^{19/10}\) for large \(k\). The earlier gap theorem gives \(d\ge k^{149/100}\) for large \(k\). [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) · [Danesh–Bianchetti, Theorem 23](https://ijmttjournal.org/public/assets/volume-72/issue-9/IJMTT-V72I9P101.pdf)

## Primes in a band dividing the central LCM

Put \(D=\log d/\log k\), and suppose \(149/100\le D\le112/73-\eta\). If this interval is empty, the earlier gap bound already gives the assertion. Choose a sufficiently small fixed \(\delta>0\) in terms of \(\eta\), and put
\[
a=\frac{30}{13}(D-1)+\delta,\qquad b=\frac{1+D}{2}-\delta.
\]
In particular, \(b-a>D-3/2\) by a fixed positive margin, and \(b>a\) by a fixed positive margin. Consider primes in \([k^a,k^b]\). For each integer \(q\) between
\[
\left\lceil\frac{d+k-1}{k^b}\right\rceil
\quad\text{and}\quad
\left\lfloor\frac{d-k}{k^a}\right\rfloor,
\]
include the primes in \(((d-k)/q,(d+k-1)/q]\). They divide \(K\). A prime cannot appear for two different \(q\), since it is larger than \(2k\) and the multiples would then be farther apart than the difference window.

The left endpoint is \(x=(d-k)/q\ge k^a\), and the length \(y=(2k-1)/q\) satisfies \(y\asymp x k^{1-D}\). There is a fixed \(\theta>17/30\) for which \(a(1-\theta)>D-1\) by a positive margin throughout the parameter range. This follows from the \(\delta\) in the definition of \(a\). Therefore \(y\ge x^\theta\) for large \(k\). The Guth–Maynard prime number theorem in short intervals, followed by partial summation, gives logarithmic prime weight \((1+o(1))y\) uniformly on these intervals. Consequently the total weight of the included primes is
\[
(2k-1)(1+o(1))\sum_q\frac1q
=\bigl(2(b-a)+o(1)\bigr)k\log k.
\tag{3}
\]
The harmonic sum evaluation uses that the endpoint ratio is \(k^{b-a}(1+o(1))\) and the lower endpoint tends to infinity by a fixed power. [Guth–Maynard, Corollary 1.3](https://annals.math.princeton.edu/2026/203-2/p06)

## Few band primes can actually occur in both blocks

Write \(\|x\|\) for the distance to the nearest integer. If an integer \(s\in[Y,2Y]\) with \(Y\ge k^a\) divides some term in the later block and some integer in the difference window, then
\[
\|m/s\|\le k/Y,qquad \|d/s\|\le k/Y.
\tag{4}
\]
We show that there are \(o(k/\log k)\) such integers in each dyadic interval with \(k^a\le Y\le k^b\). A final truncated interval uses the same estimate.

Take \(\epsilon=k/Y\). Choose a fixed nonnegative smooth function on the real line, supported in \([-2,2]\) and at least one on \([-1,1]\), scale it by \(\epsilon\), and periodize it. The resulting majorant \(g_\epsilon\) of \(\|x\|\le\epsilon\) has mean \(O(\epsilon)\), sum of absolute Fourier coefficients \(O(1)\), and coefficients bounded by \(O_J(\epsilon(1+\epsilon|h|)^{-J})\) for every fixed \(J\). These follow by integration by parts in the Fourier transform of the original smooth function.

Use the product of two such majorants in (4). Truncate both Fourier series at \(H=\lfloor k^{b-1+\delta/2}\rfloor\). Since \(H\epsilon\gg k^{\delta/2}\), the total truncation error on an interval of length \(Y\le k^b\) is \(O(k^{1-c})\) for a fixed \(c>0\), by choosing \(J\) large enough. The zero-frequency contribution is \(O(Y\epsilon^2)=O(k^2/Y)=O(k^{1-c})\), with \(c\) decreased if necessary.

A nonzero frequency has phase \(T/s\), with \(T=h_1m+h_2d\), \(|h_1|,|h_2|\le H\). If \(h_1=0\), then \(|T|\ge d\). Otherwise \(|T|\ge m-Hd\ge m/2\ge d\), since \(m\ge k^{19/10}\) and \(D+b-1+\delta/2<19/10\) by a fixed margin. Also
\[
|T|/Y^2\ll k^{2D+b-2+\delta/2-2a}=o(1),
\]
using (2). The exponent is negative uniformly in the stated range of \(D\). Thus the phase derivative is monotone and has magnitude between \(|T|/(4Y^2)\) and \(1/2\) for large \(k\). Kusmin–Landau gives an exponential-sum bound \(O(Y^2/|T|)\), which is
\[
O(k^{2b-D})=O(k^{1-2\delta}).
\]
The sum of the absolute product coefficients is bounded, so (4) has \(O(k^{1-c})\) solutions per dyadic block, with a uniform \(c>0\). Summing over the band gives \(o(k)\) integers. In particular the primes counted by (3) that can occur in \(L\) have total logarithmic weight \(o(k\log k)\). [Kusmin–Landau estimate](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=7)

## Contradiction

By divisibility \(L\mid K\), we can subtract from \(\log K\) the weight of every prime counted in (3) that is absent from \(L\). Combining (2) and (3) gives
\[
\log(m+1)\le\bigl(2D-1-2(b-a)+o(1)\bigr)\log k.
\]
The exponent is below two by a fixed positive margin, since
\[
b-a-(D-3/2)=\frac{112-73D}{26}-2\delta>0.
\]
Thus \(m+1\le k^{2-c'}\) for some fixed \(c'>0\). Merikoski's theorem supplies an integer in \([m+1,m+1+\sqrt{m+1}(\log(m+1))^{1.39}]\) with a prime factor greater than \((m+1)^{18/19}\). The entire interval is inside the later block for large \(k\). This prime exceeds \(k^{(19/10)(18/19)}=k^{9/5}>d+k-1\), contradicting \(L\mid K\). [Merikoski, *Large prime factors on short intervals*](https://arxiv.org/abs/1805.05123)
