# A near-quadratic gap for equal interval LCMs

Write \(M(n,k)=\operatorname{lcm}(n+1,\dots,n+k)\). For every fixed \(\eta>0\), all sufficiently large \(k\), and \(m\ge n+k\),
\[
M(n,k)=M(m,k)\quad\Longrightarrow\quad m-n>k^{2-\eta}.
\]
This improves the [\(40/21\) exponent](common-divisor-gap.md). The proof first shows that a hypothetical collision at distance at most \(k^{2-\eta}\) must have \(m\asymp_\eta m-n\). It then forces almost all large primes shared by the two blocks to have their later multiples in one residue class. The remaining terms have too much prime-factor weight for a collision. [Erdős Problem 677](https://www.erdosproblems.com/677)

The [quadratic-over-logarithm bound](quadratic-over-log-gap.md) sharpens the gap and gives a separate lower bound for the position of the later block.

## Reducing to comparable positions and differences

Suppose there is a collision with \(d=m-n\le k^{2-\eta}\), for some fixed \(\eta>0\). Put \(L=M(m,k)=M(n,k)\). The [factorial bounds](polynomial-gap.md) and the [Baker–Harman–Pintz theorem](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) give
\[
\log L\ge k\log((m+1)/k)-O(k),\qquad
m\ll d^2/k,\qquad m\gg k^{40/21}.
\tag{1}
\]
In particular \(d/k\) tends to infinity by a fixed power. We need only consider \(\eta\) for which these inequalities are compatible. Put \(Y_0=k\sqrt{\log k}\) and \(Y_1=\max(Y_0,\sqrt m\,k^\delta)\), where \(0<\delta<\eta/8\) is fixed. Use the [smaller-divisor estimate](common-divisor-gap.md#smaller-shared-divisors) in \([Y_0,Y_1)\). Its proof uses \(d\le k^{2-\eta}\), \(m\ge d\), and \(m\ll d^2/k\), and yields \(o(k)\) shared divisors throughout this range. It applies to every prime factor of \(L\), since that prime divides both a later term and a positive difference of terms.

We count the primes \(p\ge Y_1\) of \(L\) using their quotients. Each such \(p\) has a positive multiple \(jp\) in the later block and a positive multiple \((j-q)p\) in the earlier block. Hence \(j>q\ge1\) and
\[
pq=d+u,\quad |u|<k,\qquad pj=m+v,\quad 1\le v\le k.
\tag{2}
\]
Set \(Q=(d+k)/Y_1\). As in the [larger-divisor count](common-divisor-gap.md#larger-shared-divisors), for each \(q\le Q\) there are \(O(1+mkq/d^2)\) candidate integers \(j\), and for each \((q,j)\) the later block restricts \(p\) to an interval of length \(k/j\ll kd/(mq)\). If \(Q<1\) there are no such primes. Otherwise the number of pairs is
\[
O(Q+mkQ^2/d^2)=O\left(k^{1-\eta/2}+k^{1-2\delta}\right),
\]
since \(m\ge d\) and \(Y_1\ge\sqrt m\,k^\delta\). Intervals of length at most \(k^\delta\) account for \(o(k)\) primes by counting all integers. In the longer intervals the Brun–Titchmarsh inequality with modulus one bounds the number of primes by \(O_\eta((k/j)/\log k)\). Summing the lengths and dividing by \(\log k\) gives
\[
\#\{p\ge Y_1:p\mid L\}
\ll_\eta \frac{kd}{m}+o(k).
\tag{3}
\]
Indeed, the sum of lengths is \(O((kd/m)\log(2d)+k^2/Y_1)\). [Montgomery–Vaughan, *The large sieve*, Theorem 2](https://doi.org/10.1112/S0025579300004708)

At most \(\pi(Y_0)=o(k)\) primes of \(L\) are below \(Y_0\), and each maximal prime power is at most \(m+k\), which is polynomial in \(k\) by (1). The lower bound on \(\log L\) in (1) therefore requires at least \(c_0 k\) prime factors greater than \(Y_0\), for some absolute \(c_0>0\). Combining this with (3) shows \(1\le r=m/d\ll_\eta1\). In particular \(m=O_\eta(k^{2-\eta})\).

## A rational constraint on the quotients

Set \(A=k/d\). For every prime \(p>Y_0\) in \(L\), use the pair from (2). Then
\[
q\le (d+k)/Y_0,qquad |j-rq|\le C_\eta A q,qquad j\asymp_\eta q .
\tag{4}
\]
Each pair accounts for \(O_\eta(k/(q\log k))\) primes by Brun–Titchmarsh, because the length \(k/j\gg_\eta k/q\gg_\eta k^\eta\) in this range. For each \(q\) there are at most \(O_\eta(1+A q)\) candidate integers \(j\).

Choose a sufficiently small fixed \(\epsilon>0\) depending only on \(\eta\), and put \(q_* = A^{-1}k^{-\epsilon}\). The bounds in (4) give
\[
\#\{p>Y_0:q>q_*\}\le C_1(\eta)\epsilon k+o(k).
\tag{5}
\]
To see this, sum \(O_\eta(k(1/q+A)/\log k)\) over these \(q\). The sum of the \(1/q\) terms is at most \(\epsilon\log k+O(1)\), and the sum of the \(A\) terms is \(O(k/Y_0)\). The same bound, after increasing \(C_1(\eta)\), applies to \(q<k^\epsilon\). In that range the harmonic sum is at most \(\epsilon\log k+O(1)\), and \(Ak^\epsilon=o(1)\) by (1), taking \(\epsilon\) small enough. These constants can be fixed independently of \(\epsilon\).

Since there are at least \(c_0 k\) primes to account for, we may choose \(\epsilon\) so the middle range \(k^\epsilon\le q\le q_*\) accounts for at least \(c_0 k/2\). Cover it by dyadic blocks starting at \(k^\epsilon\), truncating the last block. In each block starting at \(R\), each candidate \(q\) contributes \(O_\eta(k/(R\log k))\) primes, since \(Aq\le k^{-\epsilon}\) and there is at most one candidate \(j\) for sufficiently large \(k\). As there are \(O(\log k)\) blocks, in one block the count of integers satisfying \(\|rq\|\le C_\eta A q\) is at least \(c_2(\eta)R\). Here \(R\ge k^\epsilon\) and \(AR\le k^{-\epsilon}\).

Two consecutive members of this dense set differ by an integer \(b=O_\eta(1)\). Subtracting their near-integer relations gives an integer \(a\) such that \(r=a/b+\Delta\) with \(|\Delta|\ll_\eta AR=o(1)\). We claim the stronger \(|\Delta|\ll_\eta A\). This is automatic if \(\Delta=0\). Otherwise, on any residue class modulo \(b\), the values of \(rq\) modulo integers in the block can be lifted to an arithmetic progression of step \(b\Delta\) and total range \(O(|\Delta|R)\). This lift is obtained by replacing \(aq/b\) with its fixed fractional part. The progression meets \(O(1+|\Delta|R)\) intervals of radius \(2C_\eta AR\) around integers, with \(O(1+AR/(b|\Delta|))\) terms per interval. Summing over the bounded number of residue classes and dividing by \(R\) bounds the density by
\[
O_\eta\left(R^{-1}+|\Delta|+AR+A/|\Delta|\right).
\]
The first three terms tend to zero, proving the claim from the positive density.

Reduce \(a/b\) to lowest terms. The integers \(a,b\) remain bounded in terms of \(\eta\), since \(r\) is bounded. By (4), for all the primes with \(q\le q_*\),
\[
|j-aq/b|\ll_\eta A q\le O_\eta(k^{-\epsilon})<1/b.
\]
Thus \(j=aq/b\). The middle range is nonempty and \(j>q\), so \(a>b\ge1\) and \(a\ge2\). Coprimality gives \(a\mid j\), hence \(a\mid jp\) for all these later multiples.

## Prime-factor weight outside the forced residue class

Let \(P\) be the product of the later terms \(m+v\) with \(a\nmid m+v\). Its logarithm is at least
\[
(1-1/a)k\log(m+1)-O(\log k).
\tag{6}
\]
Each prime \(p>Y_0>k\) divides at most one later term. If such a prime divides \(P\), its unique later multiple is not divisible by \(a\), so it is among the exceptions counted in (5). Its prime-power contribution to \(\log P\) is at most \(\log(m+k)\). These primes together contribute at most \(C_3(\eta)\epsilon k\log k+o(k\log k)\).

For \(p\le Y_0\) with \(p\nmid a\), the Chinese remainder theorem gives
\[
\#\{1\le v\le k:p^e\mid m+v,\ a\nmid m+v\}
=(1-1/a)\frac{k}{p^e}+O(1).
\]
For the bounded number of primes dividing \(a\), the upper bound \(k/p^e+O(1)\) contributes \(O_\eta(k)\) to the main terms. Summing the errors over prime powers at most \(m+k\) gives \(O(\pi(Y_0)\log(m+k))=o(k\log k)\). The other main terms are at most \((1-1/a)k(\log Y_0+O(1))\), by \(\sum_{p\le x}\log p/(p-1)\le\log x+O(1)\). This last bound follows from the factorial identity \(\log N!=\sum_{t\le N}\Lambda(t)\lfloor N/t\rfloor\), Chebyshev's bound for \(\sum_{t\le N}\Lambda(t)\), and the convergence of \(\sum_p\sum_{e\ge2}(\log p)/p^e\).

Together these bounds give
\[
\log P\le (1-1/a)k\log k + C_3(\eta)\epsilon k\log k+o(k\log k).
\]
But (1) and (6) give a lower bound larger than \((1-1/a)k\log k\) by at least \((9/20-o(1))k\log k\), since \(m\ge k^{19/10}\) for large \(k\) and \(a\ge2\). Choosing \(\epsilon\) sufficiently small at the outset produces the contradiction.
