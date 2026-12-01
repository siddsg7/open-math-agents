# Nearly linear windows of prime witnesses for A109905

For an integer \(n\), call \(k\) a witness if \(1\le k\le n/2\) and \(L_k(n)=k(n-k)+1\) is prime. [OEIS A109905](https://oeis.org/A109905)

Fix \(A\ge0\) and a positive integer \(m\). There is \(B=B(A)\) such that the following holds uniformly for residue classes \(r\bmod m\) and integers \(X,H,K\) satisfying
\[
\frac{X}{(\log X)^A}\le H\le X,\qquad
\log X\le K\le \frac{X}{(\log X)^B}.
\]
Write \(W(n)\) for the number of witnesses in \([K,2K]\) with \(m\mid k\). As \(X\to\infty\),
\[
\sum_{\substack{X<n\le X+H\\n\equiv r \pmod m}}W(n)
=(1+o(1))\,\frac{HK}{m\varphi(m)\log(XK)}
                \prod_{p\nmid m}\left(1+\frac{1}{p(p-1)}\right).
\]
Moreover, at least \(\eta H/m\) indices in this interval and residue class have \(W(n)\ge cK/\log X\), with positive constants \(c,\eta\) for fixed \(m,A\). For example, one may take \(K=\lfloor X/(\log X)^B\rfloor\), which gives \(\gg X/(\log X)^{B+1}\) distinct witnesses per qualifying index. The existence of a further index with no witness remains open.

## First moment with varying endpoints

For \(k\in[K,2K]\) divisible by \(m\), the primes counted for \(k\) lie exactly in the reduced class
\[
p\equiv k(r-k)+1\pmod{km},\qquad L_k(X)<p\le L_k(X+H).
\]
The class is reduced because every prime divisor of \(km\) divides \(k\). The endpoints lie between two positive constant multiples of \(XK\) once \(X\) is large, and both are at most \(Y=5XK\).

Use the maximal Bombieri–Vinogradov theorem for \(\vartheta(y;q,a)\), with error exponent \(C>A+1\) and modulus cutoff \(\sqrt{Y}/(\log Y)^{B_0(C)}\). Taking \(B>2B_0(C)\) ensures \(2mK\) is below that cutoff for all admissible \(K\) once \(X\) is large. The moduli \(km\) are distinct. The sum of the errors at the two endpoints is then \(O_C(Y/(\log Y)^C)=o(HK)\). The resulting log-weighted first moment is
\[
H\sum_{\substack{K\le k\le2K\\m\mid k}}\frac{k}{\varphi(km)}+o(HK).
\]
Each prime weight is \(\log(XK)+O(1)\) uniformly, so the ordinary first moment is obtained by division by \(\log(XK)\) with relative error \(o(1)\). [Bombieri, *On the large sieve*](https://doi.org/10.1112/S0025579300005313) · [Maximal theorem and prime-weight version](https://openmaths.org/courses/NT-DIRL/NT-DIRL-15.html)

To evaluate the sum, use
\[
\frac{k}{\varphi(km)}
=\frac{1}{\varphi(m)}
        \sum_{\substack{d\mid k\\(d,m)=1}}\frac{\mu(d)^2}{\varphi(d)}.
\]
For each such \(d\), the count of \(k\in[K,2K]\) with \(md\mid k\) is \(K/(md)+O(1)\). The elementary estimate \(\varphi(d)^{-1}\ll_\epsilon d^{-1+\epsilon}\) follows by writing the Euler factors of \(d/\varphi(d)\) and absorbing the finitely many small primes into the constant. It gives an \(O_{m,\epsilon}(K^\epsilon)\) bound for the summed \(O(1)\) errors, and the same size for the error from extending the main divisor sum to infinity. Therefore the sum is \(K/(m\varphi(m))\) times the stated Euler product, plus \(o(K)\). This proves the first-moment asymptotic.

## Second moment

The [earlier two-form sieve argument](README.md) applies to any interval of length \(H\) in the fixed progression. For clarity, the key bounds are recorded here. For distinct \(k,l\), put
\[
D=mkl|k-l|(kl+1),\qquad B(D)=\prod_{\substack{p\mid D\\p\ge3}}(1+2/p).
\]
The determinant identity \(l L_k(n)-k L_l(n)=(l-k)(kl+1)\) gives two distinct forbidden classes for every odd \(p\nmid D\). The same is true after \(n=r+mt\). With Selberg weights supported on squarefree \(d\le R=\lfloor H^{1/10}\rfloor\), the joint prime count is
\[
\ll \frac{HB(D)}{(\log H)^2}+H^{2/5}.
\]
Indeed, the main sieve denominator is the sum over good squarefree \(d\le R\) of \(\prod_{p\mid d}2/(p-2)\). Removing bad-prime factors loses at most \(B(D)\) in the comparison with the full odd squarefree sum of weights \(2^{\omega(d)}/d\), which is \(\gg(\log R)^2\). The squared-weight error is at most \(R^4\), and all prime values counted exceed \(R\).

The average of \(B(D)\) over the pair window is \(O_m(K^2)\). In detail, factor it boundedly by \(B(m)B(k)B(l)B(|k-l|)B(kl+1)\) and apply Hölder. Write \(B(v)^4=\sum_{d\mid v} b(d)\), where \(b(p)=(1+2/p)^4-1\) on odd primes and \(b\) is multiplicative and supported on odd squarefree integers. We have \(\sum_d b(d)/d<\infty\) and \(b(d)\ll_\epsilon d^{-1+\epsilon}\). Counting multiples proves the required fourth-moment bounds for the first three variable factors. For \(B(kl+1)^4\), divisors \(d\le K\) contribute \(O(K^2)\) because \(kl\equiv-1\bmod d\) allows \(O(K^2/d)\) pairs. For \(d>K\), each pair contributes \(\ll_\epsilon K^{-1+\epsilon}\tau(kl+1)=O_\epsilon(K^{-1+3\epsilon})\). This proves the average bound over all distinct pairs and hence over the restricted ones.

Summing the pair bounds, using \(\log H\asymp\log X\), and taking the diagonal from the first moment gives
\[
\sum_{\substack{X<n\le X+H\\n\equiv r\bmod m}}W(n)^2
\ll_{m,A}\frac{HK^2}{(\log X)^2}+\frac{HK}{\log X}
\ll_{m,A}\frac{HK^2}{(\log X)^2}.
\]
The final inequality uses \(K\ge\log X\). The total first moment below a sufficiently small constant times \(K/\log X\) is at most half the full first moment. Cauchy–Schwarz then forces a positive proportion of the indices in the progression to meet that threshold. The corresponding prime values are distinct because \(2K<n/2\) for large \(X\) and \(L_k(n)\) is strictly increasing for integral \(k\le n/2\).
