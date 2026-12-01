# Polylogarithmic bounds for structured squarefree sumsets

Let \(A\subseteq[1,N]\cap\mathbb Z\) and suppose every sum in \(A+A\), including each diagonal sum \(2a\), is squarefree. For every fixed \(\delta>0\) and \(\epsilon>0\), if \(A\) occupies at least a \(\delta\) proportion of a proper rank-\(r\) generalized arithmetic progression, the progression has at most
\[
O_{r,\delta,\epsilon}\bigl((\log(2N))^{(2+\epsilon)r}\bigr)
\]
elements. In particular, sets of bounded additive doubling satisfy a polylogarithmic size bound. The same conclusion holds if their additive energy is at least a fixed positive proportion of \(|A|^3\). The argument concerns these structured subfamilies of [Erdős Problem 1109](https://www.erdosproblems.com/1109).

The line bound works at every fixed positive density. At density one, the exponent two is the established scale for squarefree arithmetic progressions. Earlier [desk work](https://lefttosolve.com/p/Erdos1109.erdos_1109.variants.polylog) treats density greater than one half by finding a long complete progression in the sumset. The argument below instead applies the square-modulus large sieve to the occupied indices. [Konyagin, Theorem 4](https://www.mathnet.ru/links/0363d4033e1f57ee0a0a2eb13092c375/im486_eng.pdf)

## A line of arbitrary positive density

Consider integers \(a\) and \(d\ne0\), and \(I\subseteq\{0,\ldots,L-1\}\) such that \(a+di\in A\) for all \(i\in I\) and \(|I|\ge\delta L\). If \(|d|>N\), any two distinct occupied indices would give points separated by more than \(N\), so \(|I|\le1\) and \(L\le 1/\delta\). We may assume \(1\le |d|\le N\). Put \(X=\lceil C\log(2N)\rceil\) for a sufficiently large absolute constant \(C\).

There are \(\gg X/\log X\) odd primes \(p\le X\) with \(p\nmid d\). Indeed, by the prime number theorem their total logarithmic weight before deleting the divisors of \(d\) is \((1+o(1))X\), and the deleted weight is at most \(\log |d|\le \log N\). Each remaining prime has weight at most \(\log X\).

For a remaining prime \(p\), put \(c=-2a/d\) in \(\mathbb Z/p^2\mathbb Z\). The occupied residue classes of \(I\) include at most one residue in each two-cycle of the reflection \(x\mapsto c-x\), and omit its unique fixed point. Otherwise the corresponding sum \(2a+d(i+j)\) would be divisible by \(p^2\). This applies unchanged to any subset \(J\) of \(I\). In particular, if \(Z=|J|\) and \(z_p(b)\) counts its indices in the class \(b\), then
\[
p^2\sum_{b\bmod p^2}z_p(b)^2-Z^2\ge Z^2
\]
by Cauchy–Schwarz on at most \((p^2-1)/2\) occupied classes. By finite Fourier orthogonality the left side is \(\sum_{j=1}^{p^2-1}|S_J(j/p^2)|^2\), where \(S_J(\theta)=\sum_{i\in J}\exp(2\pi i i\theta)\).

Set \(T=\lfloor X^{5/2}\rfloor\) and take \(J\) supported in a block of at most \(T\) consecutive indices. The Baier–Zhao large sieve for square moduli bounds the sum at the reduced fractions \(j/p^2\) with \(p\le X\) by
\[
\ll_\eta (XT)^\eta
\bigl(X^3+T+\min(TX^{1/2},T^{1/2}X^2)\bigr)Z
\ll_\eta X^{3+(7/2)\eta} Z.
\]
Here we can include all square denominators with base at most \(X\), since all terms are nonnegative. The fractions with \(p\mid j\) reduce to the distinct ordinary fractions \(k/p\), \(1\le k<p\). The classical large sieve contributes at most \(O((X^2+T)Z)\) for these fractions. Summing the lower bounds from the good primes shows, for every \(\tau>0\), that
\[
|J|\ll_\tau X^{2+\tau},
\]
where \(\eta>0\) is chosen small enough to absorb the factor \(\log X\) from counting good primes. The initial index of the block does not affect the estimate. [Baier–Zhao, Theorem 1 and the classical estimate (1.2)](https://arxiv.org/abs/math/0512271)

Choose \(0<\tau<\min(\epsilon,1/2)\). Partition the \(L\) indices into at most \(\lceil L/T\rceil\) blocks and apply the bound to each block's occupied indices. If \(L\ge T\), the resulting density is at most \(O_\tau(X^{-1/2+\tau})\), which is less than fixed \(\delta\) for sufficiently large \(X\). Thus \(L<T\), and the one-block bound gives
\[
L\ll_\tau \delta^{-1}X^{2+\tau}.
\]
The argument also applies to variable densities whenever \(\delta\) exceeds a sufficiently large \(\tau\)-dependent constant times \(X^{-1/2+\tau}\).

## Boxes, doubling, and energy

Write a proper generalized progression as
\[
B=\{b+x_1d_1+\cdots+x_rd_r:0\le x_j<L_j\}.
\]
Properness means the displayed parameterization is injective. Nontrivial axes have nonzero steps. In each direction, the parallel parameter lines partition the box, and some line contains occupied points at density at least \(\delta\). Apply the line bound to that axis. A step with magnitude greater than \(N\) automatically gives width at most \(1/\delta\), as above. Therefore every width is \(O_{\delta,\epsilon}((\log(2N))^{2+\epsilon})\). Multiplying proves the claim for rank \(r\).

If \(|A+A|\le K|A|\) for fixed \(K\), Freiman's theorem for integers puts \(A\) in a proper generalized progression of rank bounded in terms of \(K\) and size at most \(C_K|A|\). Its occupied density is at least \(1/C_K\), and the box bound then gives \(|A|\le C'_K (\log(2N))^{C''_K}\). [Tao–Vu, Theorem 6.1](https://www.ams.org/jams/2007-20-03/S0894-0347-07-00555-3/S0894-0347-07-00555-3.pdf)

If the number of ordered additive quadruples \(a+b=c+d\) in \(A\) is at least \(|A|^3/K\), the Balog–Szemerédi–Gowers theorem supplies \(A'\subseteq A\) with \(|A'|\gg_K|A|\) and \(|A'-A'|\ll_K|A'|\). The usual sum–difference inequality then gives \(|A'+A'|\ll_K|A'|\). Apply the doubling claim to \(A'\), which inherits the squarefree sum condition. Thus any sequence of witnesses growing faster than every power of \(\log N\) must have normalized additive energy tending to zero. [Reiher–Schoen](https://arxiv.org/abs/2308.10245)
