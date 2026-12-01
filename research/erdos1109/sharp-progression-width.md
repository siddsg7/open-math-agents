# Sharp widths for dense squarefree-sumset progressions

Let \(A\subseteq[1,N]\cap\mathbb Z\) have every element of \(A+A\) squarefree, including diagonal sums. If \(A\) occupies at least a fixed proportion \(\delta>0\) of an arithmetic progression of length \(L\), then
\[
L\ll_\delta (\log(2N))^2.
\]
Thus a proper rank-\(r\) generalized arithmetic progression occupied at density at least \(\delta\) has volume \(O_{r,\delta}((\log(2N))^{2r})\). This removes the extra power of the logarithm in the [earlier structured bound](structured-witnesses.md). More precisely, for fixed \(D,\rho>0\) and sufficiently large \(N\), the line bound is \(L\ll_{D,\rho}\delta^{-4-\rho}(\log(2N))^2\) whenever \(\delta\ge(\log\log(3N))^{-D}\). The exponent two in rank one is sharp in order of magnitude, by Konyagin's construction of squarefree arithmetic progressions and the resulting progressions with squarefree sums. [Erdős Problem 1109](https://www.erdosproblems.com/1109) · [Konyagin, Theorem 4 and its consequence for sumsets](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=486&wshow=paper)

## Reduced fractions with prime-square denominators

We first show the following uniform bound. Fix \(D,\rho>0\). For \((\log X)^{-D}\le\eta\le1/10\), let \(\epsilon=c_\rho\eta^{4+\rho}\), with \(c_\rho>0\) sufficiently small. Then for sufficiently large \(X\), any arc of length \(\epsilon/X^2\) on \(\mathbb R/\mathbb Z\) contains at most \(\eta X/\log X\) reduced fractions \(a/p^2\) with \(X/2<p\le X\) prime.

Write \(e(x)=e^{2\pi i x}\). We use the standard prime quadratic sum estimate in the following form. If
\[
\left|\sum_{X/2<p\le X}(\log p)e(\theta p^2)\right|\ge \kappa X
\tag{1}
\]
for \(\kappa\ge c(\log X)^{-D}\) and sufficiently large \(X\), then \(\theta=b/q+\beta\pmod1\), where \(q\ll_\rho\kappa^{-2-\rho/2}\) and \(|\beta|X^2\ll\kappa^{-1}\). Here is the deduction from the classical major and minor arc estimates. Dirichlet approximation with denominator bound \(X^2/(\log X)^B\) gives \(\theta=b/q+\beta\) with \((b,q)=1\). If \(q>(\log X)^B\), the rational quadratic sum over primes has an arbitrarily large logarithmic saving for sufficiently large fixed \(B\), by Hua's estimate. The bound is uniform for endpoints in \([X/2,X]\), and \(|\beta|X^2=O(1)\), so partial summation gives \(O_D(X(\log X)^{-D-2})\) for the weighted sum. [Hua's estimate, as stated in Zhao, Lemma 4.5](https://arxiv.org/html/2502.20322v1#S4)

For \(q\le(\log X)^B\), Siegel–Walfisz in the reduced residue classes, followed by partial summation, gives
\[
\sum_{X/2<p\le X}(\log p)e(\theta p^2)
=\frac{1}{\varphi(q)}
\sum_{(a,q)=1}e(ba^2/q)
\int_{X/2}^X e(\beta t^2)\,dt+O_D(X(\log X)^{-D-2}).
\tag{2}
\]
The sum in (2) runs over a full reduced residue system. The error is uniform because \(|\beta|X^2\ll(\log X)^B\) and Siegel–Walfisz gives an arbitrary fixed power of logarithmic saving. The normalized complete sum is \(O_\tau(q^{-1/2+\tau})\) for any \(\tau>0\), and at most one in absolute value. In fact, Möbius inversion followed by the quadratic Gauss sum bound gives \(O(\tau(q)\sqrt q)\) before dividing by \(\varphi(q)\). For each divisor \(d\mid q\), the all-residue sum after restricting to multiples of \(d\) is at most \(\sqrt{2q(q,d^2)}/d\le\sqrt{2q}\). The integral is \(O(X\min(1,(|\beta|X^2)^{-1}))\) by integration by parts. Taking \(\tau>0\) small enough that \(1/(1/2-\tau)\le2+\rho/2\) gives (1)'s claimed consequence. [Major-arc calculation for prime squares, Zhao, Proposition 4.1](https://arxiv.org/html/2502.20322v1#S4)

Suppose more than \(\eta X/\log X\) reduced fractions lie in such an arc with endpoint \(\alpha\). Each prime contributes at most one fraction, and for these primes \(\|\alpha p^2\|\le\epsilon\). Take the Fejér kernel \(F_H(x)=H^{-1}|\sum_{j=0}^{H-1}e(jx)|^2\) with \(H=\lceil100/\eta\rceil\). The polynomial \(2F_H/H\) is at least one on \(\|x\|\le\epsilon\) for small enough \(c_\rho\), has mean \(2/H\), and its Fourier coefficients have absolute sum two. The counted primes contribute at least \((1-o(1))\eta X\) to the weighted sum with this majorant, whereas the mean term contributes \(O(X/H)\). There is therefore some \(1\le h_1<H\) for which
\[
\left|\sum_{X/2<p\le X}(\log p)e(h_1\alpha p^2)\right|\gg\eta X.
\]
Apply (1) and divide by \(h_1\). We obtain
\[
\alpha=a/q+\lambda/X^2\pmod1,qquad
q\ll_\rho\eta^{-3-\rho/2},\quad |\lambda|\ll\eta^{-1},
\]
with \(a/q\) reduced. If \(q=1\) and \(|\lambda|\le1/4\), any nearby numerator is a multiple of \(p^2\), so the fraction is not reduced. If \(q>1\) and \(|\lambda|\le1/(2q)\), then for any \((p,q)=1\) the distance to an integer is at least \(1/(2q)>\epsilon\). The primes dividing \(q\) do not occur in \([X/2,X]\) for large \(X\).

In the remaining case, for each reduced residue class \(b\) modulo \(q\), the set of \(t\in[1/2,1]\) with \(\|ab^2/q+\lambda t^2\|\le\epsilon\) consists of \(O(1+|\lambda|)\) intervals of total length \(O(\epsilon(1+|\lambda|^{-1}))=O(\epsilon q)\). This follows from monotonicity and the derivative bound \(|2\lambda t|\ge|\lambda|\). The prime number theorem in these classes gives total weighted count \(O(\epsilon q X)+o(\eta X)\). The error follows from Siegel–Walfisz with a sufficiently large logarithmic saving, since both the number of classes and the number of intervals per class are bounded by fixed powers of \(\log X\). But \(\epsilon q\ll_\rho c_\rho\eta^{1+\rho/2}\), so taking \(c_\rho\) small contradicts the count of primes. This proves the uniform bound.

## Applying the bound to an occupied progression

Write the progression as \(a+di\), \(0\le i<L\), with \(d\ne0\). If \(|d|>N\), at most one position is occupied and the result is immediate. Otherwise put \(X=10\log(2N)\). Among primes \(X/2<p\le X\), at least \(cX/\log X\) do not divide \(d\) for some absolute \(c>0\). Their logarithmic weight before removing the divisors of \(d\) is \((1/2+o(1))X\), and the removed weight is at most \(\log |d|\).

For any such prime, the occupied indices omit the fixed point of the reflection \(i\mapsto -2a/d-i\) modulo \(p^2\) and contain at most one residue per two-cycle. For any set \(J\) of occupied indices in a block of at most \(T\) consecutive positions, let \(Z=|J|\) and \(S_J(x)=\sum_{i\in J}e(ix)\). By orthogonality and Cauchy–Schwarz, the at most \((p^2-1)/2\) occupied residues imply
\[
\sum_{j=1}^{p^2-1}|S_J(j/p^2)|^2\ge Z^2 .
\]

Take \(\eta\) to be a small absolute multiple of \(\delta\), use the fraction bound with its parameter \(D\) increased by one, and let \(T=\lceil X^2/\epsilon\rceil\). The set of reduced prime-square fractions has at most \(\eta X/\log X\) members per arc of length \(1/T\). Its graph joining pairs at circular distance less than \(1/T\) has maximum degree at most \(2\eta X/\log X\). Greedy coloring therefore partitions it into \(O(\eta X/\log X+1)\) classes with spacing at least \(1/T\). Applying the [classical large sieve](https://arxiv.org/html/2611.38704v1#S1.SS1) to each class bounds the sum over reduced fractions by \(O((\eta X/\log X+1)TZ)\). The fractions with \(p\mid j\) reduce to distinct ordinary prime denominators. They have spacing at least \(1/X^2\), so their contribution is at most \((T+X^2)Z\).

Summing the lower bounds over the good primes and combining with the upper bounds gives \(Z\le C\eta T+O(T\log X/X)\), with an absolute \(C\). Choose \(\eta\) so this is at most \(\delta T/4\) for all large \(N\). If \(L\ge T\), partition the full index interval into \(\lceil L/T\rceil\) blocks. They contain at most \((\delta T/4)\lceil L/T\rceil\le\delta L/2\) occupied positions, a contradiction. Thus \(L<T=O_{D,\rho}(\delta^{-4-\rho}(\log(2N))^2)\).

In a proper rank-\(r\) parameter box, the lines parallel to each axis partition the box. At least one line in each direction has occupied density at least \(\delta\). Apply the width bound in each direction and multiply.
