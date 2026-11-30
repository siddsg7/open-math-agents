# Many small prime witnesses for OEIS A109905

For an integer \(n\), a witness is an integer \(1\le k\le n/2\) for which \(k(n-k)+1\) is prime. A109905 asks whether any \(n\) other than \(1,6,30,54\) has no witness. The following unconditional result concerns the abundance of witnesses. It leaves the existence of another exceptional index open. [OEIS A109905](https://oeis.org/A109905) · [Left to Solve problem](https://lefttosolve.com/p/OeisA109905.conjecture)

## Result

Fix a modulus \(m\ge1\) and a residue \(r\pmod m\). There exist constants \(c_m,\eta_m>0\) such that, for every sufficiently large \(X\), at least \(\eta_m X\) integers \(X/2<n\le X\) in that class have at least \(c_m\log X\) distinct prime witnesses with

\[
\lfloor (\log X)^2\rfloor\le k\le 2\lfloor(\log X)^2\rfloor,\qquad m\mid k.
\]

In particular the indices having a witness have positive lower density in every arithmetic progression. For these witnesses the prime values are distinct, since \(k(n-k)+1\) is strictly increasing for integral \(1\le k\le n/2\).

## First moment

Let \(K=\lfloor(\log X)^2\rfloor\), \(L_k(n)=k(n-k)+1\), and let \(W(n)\) count the prime values over the specified range of \(k\). For \(n=r+mt\), the values of \(L_k(n)\) lie in the progression \(k(r-k)+1\pmod{km}\). This is a reduced class because \(m\mid k\). The prime range as \(n\) traverses \((X/2,X]\) has length \(kX/2\) and endpoints of order \(kX\). The Siegel–Walfisz theorem applies uniformly since \(km\le 2m(\log X)^2\). For each eligible \(k\) it gives \(\gg kX/(\varphi(km)\log X)\gg_m X/\log X\) primes. There are \(\gg_m K\) such \(k\), so

\[
\sum_{\substack{X/2<n\le X\\n\equiv r\bmod m}} W(n)\gg_m XK/\log X.
\]

[Siegel–Walfisz theorem and the uniform error term](https://kskedlaya.org/ant/chapter-11.html)

## The two-form bound

For distinct \(k,l\), put \(D=mkl|k-l|(kl+1)\). The identity

\[
lL_k(n)-kL_l(n)=(l-k)(kl+1)
\]

implies that for every odd prime \(p\nmid D\), each linear form has one root modulo \(p\), and the two roots are distinct. Restricting to \(n=r+mt\) preserves the two distinct roots in \(t\). Write \(R=\lfloor X^{1/10}\rfloor\) and sift out these two residue classes for every such prime \(p\le R\). Numbers giving two primes survive, since both prime values are greater than \(R\).

The upper-bound Selberg sieve with squarefree weights supported on \(d\le R\) built from these primes gives the bound

\[
\frac{O(X)}{G(R)}+O(R^4),\qquad
G(R)=\sum_{\substack{d\le R\\ d\ \mathrm{squarefree}\\(d,2D)=1}}
\prod_{p\mid d}\frac{2}{p-2}.
\]

Here each squarefree modulus \(q\) from the selected primes gives exactly \(2^{\omega(q)}\) classes, and its counting error is at most that many. To see the sieve bound directly, write \(g(d)=2^{\omega(d)}/d\) and \(h(d)=\prod_{p\mid d}(1-g(p))/g(p)\) for the squarefree moduli in the support. Square the sum of weights over divisors of \(L_kL_l\) with \(\lambda_1=1\). The main quadratic form \(\sum_{d,e}\lambda_d\lambda_e g([d,e])\) equals \(\sum_b h(b)y_b^2\), where \(y_b=\sum_{b\mid d}\lambda_d g(d)\). This follows by expanding \(1/g((d,e))=\sum_{b\mid(d,e)}h(b)\). Choose \(y_b=\mu(b)/(G(R)h(b))\), and invert the divisor sum to get the weights. Then \(\lambda_1=\sum_b\mu(b)y_b=1\) and the main form equals \(1/G(R)\). For each \(d\), inversion gives

\[
|\lambda_d|=\frac{1}{G(R)g(d)h(d)}
\sum_{\substack{s\le R/d\\(s,d)=1\\s\ \mathrm{in\ support}}}\frac1{h(s)}\le1.
\]

For the inequality, multiply each \(s\) by each divisor of \(d\) and count their distinct contributions to \(G(R)\). The sum of the reciprocal \(h\)-weights over divisors of \(d\) is \(1/(g(d)h(d))\). The total error is at most \(\sum_{d,e\le R}2^{\omega([d,e])}\le R^4\). [Selberg weights and quadratic form, Green–Tao](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.538.pdf)

Put \(B(D)=\prod_{p\mid D,\ p\ge3}(1+2/p)\). On factoring each odd squarefree modulus into its good-prime and bad-prime parts, one gets

\[
G(R)\ge\frac1{B(D)}\sum_{\substack{d\le R\\d\ \mathrm{odd\ squarefree}}}\frac{2^{\omega(d)}}d
\gg\frac{(\log R)^2}{B(D)}.
\]

For the last inequality, consider the product \(\prod_{3\le p\le R^{1/8}}(1+2/p)\gg(\log R)^2\). Regard its terms as weights on squarefree divisors. The normalized expectation of their log is \(\sum_{3\le p\le R^{1/8}}2\log p/(p+2)\le\tfrac14\log R+O(1)\), by Mertens’ estimates. Markov’s inequality puts at least half the product mass on divisors at most \(R\). Thus the joint prime count is \(\ll XB(D)/(\log X)^2+X^{2/5}\), with an absolute implied constant.

## Averaging the exceptional factors

For \(k,l\in[K,2K]\) with \(k\ne l\),

\[
B(D)\le B(m) B(k)B(l)B(|k-l|)B(kl+1).
\]

Write \(B(v)^4=\sum_{d\mid v}b(d)\), with \(b\) multiplicative on odd squarefree integers and \(b(p)=(1+2/p)^4-1=O(1/p)\). For every \(\varepsilon>0\), \(b(d)\ll_\varepsilon d^{-1+\varepsilon}\), and \(\sum_d b(d)/d<\infty\). The first estimate follows by taking the finitely many small prime factors into the implied constant. Summing over multiples gives \(\sum_{v\le2K}B(v)^4=O(K)\). Hence each of \(B(k)^4,B(l)^4,B(|k-l|)^4\) has total \(O(K^2)\) over ordered distinct pairs.

For \(B(kl+1)^4\), split its divisor sum at \(K\). For \(d\le K\), the condition \(d\mid kl+1\) gives at most one residue class for \(l\) for each \(k\), so there are \(O(K^2/d)\) pairs. Their weighted total is \(O(K^2)\). For \(d>K\), the weights for any pair sum to \(O_\varepsilon(K^{-1+\varepsilon}\tau(kl+1))=O_\varepsilon(K^{-1+3\varepsilon})\). Taking \(\varepsilon<1/3\) bounds this contribution as well. Hölder now yields \(\sum_{k\ne l}B(D)=O_m(K^2)\), also when restricted to \(m\mid k,l\).

Sum the joint prime bound over distinct \(k,l\) and bound the diagonal by \(O(XK)\). This gives

\[
\sum_{\substack{X/2<n\le X\\n\equiv r\bmod m}}W(n)^2
\ll_m XK^2/(\log X)^2+X^{2/5}K^2+XK\ll_m X(\log X)^2.
\]

In the first moment, the indices with \(W(n)<c_m\log X\) contribute at most half if \(c_m\) is small enough. Cauchy–Schwarz and the second moment force \(\gg_m X\) remaining indices, giving the result.

## Verification

`A109905PrimeFormRoots.lean` checks the determinant identity and the distinct-root conclusion over an arbitrary field. Lean 4.33.1 reported only `propext`, `Classical.choice` and `Quot.sound` for the audited lemmas. The density theorem uses the analytic argument above.

An exact Eratosthenes sieve counted prime values over the stated window, with \(m=1\). The last column counts indices with no witness in that window.

| \(X\) | \(K\) | Indices examined | No window witness |
| ---: | ---: | ---: | ---: |
| 10,000 | 84 | 5,000 | 19 |
| 100,000 | 132 | 50,000 | 87 |
| 1,000,000 | 190 | 500,000 | 420 |

Reproduce with `c++ -O3 -std=c++20 a109905-witness-scan.cpp -o witness-scan` followed by `./witness-scan`.

The argument and Lean source are on the Left to Solve desk in notes #762714, #762734 and #762874. [Desk notes](https://lefttosolve.com/api/desk/board?problem=OeisA109905.conjecture&since=762211)
