# A seventeen-tenths gap exponent for equal least common multiples

Let \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). For every fixed \(\eta>0\) and all sufficiently large \(k\), equality \(M(n,k)=M(m,k)\) with \(m\ge n+k\) implies
\[
m-n>k^{17/10-\eta}.
\]
This improves the [exponent \(112/73\)](polynomial-gap.md) and the published \(3/2-o(1)\) bound. The improvement comes from counting primes dividing a difference in a band where the individual quotient intervals can be too short for a uniform prime number theorem. [Erdős Problem 677](https://www.erdosproblems.com/677) · [Danesh–Bianchetti, Theorem 23](https://ijmttjournal.org/public/assets/volume-72/issue-9/IJMTT-V72I9P101.pdf)

The [common-divisor argument](common-divisor-gap.md) gives the stronger exponent \(40/21\).

## A reciprocal sum over primes

Write \(e(x)=\exp(2\pi i x)\). Let \(I\subset[Y,2Y]\) be an interval, let \(W\ne0\), and put \(F=|W|/Y\). For \(1\le F\le Y/10\) one has
\[
\left|\sum_{s\in I}\Lambda(s)e(W/s)\right|
\ll_\varepsilon Y^\varepsilon
\left(Y^{5/6}+Y^{1/3}\sqrt F+\frac{Y}{\sqrt F}+\sqrt{YF}\right)
\tag{1}
\]
for every fixed \(\varepsilon>0\). We give the details with uniformity in \(I\).

Use Vaughan's identity with parameters \(U=V=Y^{1/3}\), where subscripts restrict the factor to the indicated range and \(*\) denotes Dirichlet convolution:
\[
\Lambda=\Lambda_{\le U}+\mu_{\le V}*\log
-\mu_{\le V}*1*\Lambda_{\le U}
+\mu_{>V}*1*\Lambda_{>U}.
\]
It follows by splitting \(\Lambda=\mu*\log\) and using \(\log=1*\Lambda\). The first term has no support in \(I\) for large \(Y\). The second term and the part of the third with outer variable \(l\le U\) give Type I sums. In the third term the outer coefficient is the convolution \(\mu_{\le V}*\Lambda_{\le U}\). The remaining part of the third term has \(U<l\le UV\), so both factors in a product belonging to \(I\) are \(\gg Y^{1/3}\). It is included in the Type II estimate below. For each \(l\), the inner phase is \(W/(l x)\) on an interval with \(x\asymp Y/l\). Its second derivative has magnitude \(\asymp F l^2/Y^2\), so the second-derivative bound gives
\[
O\left(\sqrt{F}+\frac{Y}{l\sqrt F}\right).
\]
The log weight is handled by partial summation, and the outer coefficients by \(\tau(l)\log Y\ll_\varepsilon Y^\varepsilon\). Summation gives the two Type I terms in (1).

The remaining terms give dyadic Type II sums
\[
S=\sum_{m\asymp M}\sum_{n\asymp N}a_m b_n\,1_I(mn)e(W/(mn)),
\]
where \(MN\asymp Y\), both lengths are \(\gg Y^{1/3}\), and the coefficients are \(O_\varepsilon(Y^\varepsilon)\). For the last term, group the two convolution factors \(\mu_{>V}*1\) and \(\Lambda_{>U}\), whose supports start at \(V\) and \(U\). Apply Cauchy–Schwarz over \(m\) and van der Corput differencing over \(n\), with \(J\asymp\min(N,Y/F)\) and a sufficiently small absolute constant in the upper bound \(J\le cY/F\). If \(Y/F\) is bounded, the term \(\sqrt{YF}\) already gives the result by the trivial bound. The diagonal contributes \(O_\varepsilon(Y^\varepsilon/J)\) to \(|S|^2/Y^2\).

For a shift \(1\le h<J\), the phase of the inner sum over \(m\) is
\[
m\longmapsto\frac{W}{m}\left(\frac1{n+h}-\frac1n\right).
\]
The product conditions \(mn,m(n+h)\in I\) restrict \(m\) to a single interval. The derivative is monotone of magnitude \(\asymp Fh/Y\), with upper bound \(1/2\) by the choice of \(J\). Kusmin–Landau bounds the inner sum by \(O(Y/(Fh))\). The correlation bound is therefore
\[
\frac{|S|^2}{Y^2}\ll_\varepsilon
Y^\varepsilon\left(\frac1J+\frac{N\log(2J)}{FJ}\right).
\]
If \(J\asymp N\), this is at most \(Y^\varepsilon(1/N+1/F)\), after absorbing a logarithm. If \(J\asymp Y/F\), it is at most \(Y^\varepsilon(F/Y+1/M)\). Taking square roots, using \(M,N\gg Y^{1/3}\), and summing over the dyadic ranges proves (1). [First and second derivative estimates](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

## Prime weight in the difference window

Suppose the blocks collide, put \(d=m-n\), \(D=\log d/\log k\), and assume \(D\le17/10-\eta\). The [preceding gap bound](polynomial-gap.md) permits us to assume \(D\ge153/100\), so we need only consider \(\eta\) for which this range is nonempty. As in that proof, write \(L\) for the common LCM and \(K\) for the LCM of \(d-k+1,\ldots,d+k-1\). We have
\[
L\mid K,\quad
\log L\ge k\log((m+1)/k)-O(k),\quad
\log K\le2k\log(d/k)+O(k),\quad
k^{19/10}\le m\ll d^2/k .
\tag{2}
\]

Choose small positive \(\sigma,\xi\) depending on \(\eta\), and set
\[
a=1+\sigma,\qquad b=\min(6/5,(D+2)/3)-\sigma,qquad
c_\xi=\frac{\xi(1-\xi)}{(1+\xi)\log(1+\xi)}.
\]
We will use the band \([k^a,k^b]\). Choose the constants so that \(c_\xi(b-a)>D-3/2\) by a fixed positive margin uniformly in \(D\). At \(\sigma=\xi=0\), with \(c_0=1\) by continuity, that margin is \(\min(17/10-D,(7-4D)/6)\ge\min(\eta,1/30)\). For a block \(Y<p\le(1+\xi)Y\) inside the band, take \(\epsilon_0=(k-1)/((1+\xi)Y)\). If \(\|d/p\|\le\epsilon_0\), some multiple of \(p\) lies in the difference window. Use a nonnegative smooth minorant of this orbit condition by scaling and periodizing a fixed smooth function supported on \([-1,1]\), bounded by one, with integral at least \(2(1-\xi)\). Its Fourier coefficients satisfy
\[
\widehat g_{\epsilon_0}(0)\ge2(1-\xi)\epsilon_0,\qquad
|\widehat g_{\epsilon_0}(h)|\ll_J\epsilon_0(1+\epsilon_0|h|)^{-J}
\]
for every fixed \(J\). In particular their absolute sum is bounded.

Truncate the frequencies at \(H=\lfloor(Y/k)k^\tau\rfloor\), with \(0<\tau<\eta/4\) sufficiently small. The tail is negligible by the arbitrarily high decay. For \(1\le |h|\le H\), the reciprocal sum at \(W=hd\) in (1) has
\[
d/Y\le F\le k^{D-1+\tau}.
\]
All four terms in (1) save a fixed power of \(k\) relative to \(k\). If \(v=\log Y/\log k\), their upper exponents are respectively
\[
\frac{5v}{6},\quad
\frac{v}{3}+\frac{D-1+\tau}{2},\quad
\frac{3v-D}{2},\quad
\frac{v+D-1+\tau}{2}.
\]
Each is below one by a fixed margin for \(v\le b\), \(153/100\le D\le17/10-\eta\). Prime powers other than primes have total weight \(O(\sqrt Y\log^2Y)\), so (1) also applies with prime weights to the precision needed here.

The zero Fourier term and the ordinary prime number theorem now give weight at least
\[
\left(\frac{2\xi(1-\xi)}{1+\xi}-o(1)\right)k
\]
among primes in the block that divide \(K\). Sum over full successive \((1+\xi)\)-ratio blocks in the band. The total weight of these primes is at least
\[
\bigl(2c_\xi(b-a)-o(1)\bigr)k\log k.
\tag{3}
\]

## Removing almost all that weight from the common LCM

As in the [preceding proof](polynomial-gap.md), a band prime in \(L\) must satisfy both \(\|m/p\|\le k/Y\) and \(\|d/p\|\le k/Y\) on a dyadic block \([Y,2Y]\). Majorize both conditions by smooth periodized bumps at scale \(k/Y\), and truncate at the same \(H\) as above. We count all integer denominators, which suffices for an upper bound. The zero mode contributes \(O(k^2/Y)=O(k^{1-\sigma})\). For nonzero frequencies the numerator is \(W=h_1m+h_2d\). If \(h_1=0\), then \(|W|\ge d\). If \(h_1\ne0\), then \(|W|\ge m-Hd\ge m/2\ge d\), using \(Hd\ll k^{b-1+\tau+D}=o(m)\). The second derivative bound on the integer-denominator interval gives
\[
O\left(\sqrt{|W|/Y}+Y^{3/2}/\sqrt{|W|}\right)
\ll k^{D-1+\tau/2}+k^{(3b-D)/2}.
\]
Both terms save a fixed power relative to \(k\). Fourier tails save a power as well. Since the sum of the absolute product coefficients is bounded, the total number of common band primes is \(o(k)\), with logarithmic weight \(o(k\log k)\).

Thus (3) can be subtracted from \(\log K\) in (2). We obtain
\[
\log(m+1)\le
\bigl(2D-1-2c_\xi(b-a)+o(1)\bigr)\log k
\le (2-c+o(1))\log k
\]
for some fixed \(c>0\). By Merikoski's theorem, the later block then contains an integer with a prime factor greater than \((m+1)^{18/19}\). Indeed, \(\sqrt{m+1}(\log(m+1))^{1.39}=o(k)\). This prime exceeds \(k^{9/5}\), since \(m\ge k^{19/10}\). It is larger than \(d+k-1\), contradicting \(L\mid K\). [Merikoski, *Large prime factors on short intervals*](https://arxiv.org/abs/1805.05123)
