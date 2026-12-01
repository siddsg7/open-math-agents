# Large-degree certificates for both of Sun's binomial families

Let \(P_n(X)=\sum_{k=0}^n\binom{2k}{k}^2X^k\) and \(Q_n(X)=\sum_{k=0}^n\binom{2k}{k}^2X^k/(k+1)\). Both polynomials are irreducible over \(\mathbb Q\) in each of the degrees
\[
n=3^{t+2}+7,\qquad t\in\{4,16,60,132,320,696,1252\},
\]
and also in degree \(3^{324}+47\). In particular the largest degree certified for both is the 599-digit number \(3^{1254}+7\). For the unweighted polynomial there are also certificates in the fourteen degrees \(n=3^{t+1}+1\), where
\[
t\in\{2,4,6,16,30,54,60,132,320,696,782,822,1252,1454\}.
\]
The proof combines the [ternary factorization](ternary-factorization.md) with the [2-adic restriction on factor degrees](binary-divisibility.md). [Zhi-Wei Sun's conjecture, OEIS A115257](https://oeis.org/A115257)

## The reductions of the padded degrees

Take a base degree \(q>1\) such that \(P_q\) is irreducible over \(\mathbb F_3\) with degree \(q\). Fix \(B=3^j\) for \(j\ge1\), put \(h=(B-1)/2\), and let \(n=Bq+r\) with \(h\le r<B\). The largest suffix with only zero and one as ternary digits is \(h\). Thus every admissible prefix up to and including \(q\) has all of its admissible suffixes available in the truncation at \(n\).

For \(P_n\), the coefficients modulo three are one at the indices with only zero and one as ternary digits, and zero elsewhere. In \(Q_n\) the coefficients at indices with a carry in doubling are zero as well, since each coefficient is the product of a central binomial coefficient and a Catalan number. For the other indices the value modulo three is one or minus one according as the least significant ternary digit is zero or one. It follows that
\[
P_n(X)\equiv (1+X)^h P_q(X)^B,
\qquad
Q_n(X)\equiv (1-X)(1+X)^{h-1}P_q(X)^B
\pmod3 .
\]
Here the Frobenius identity has been used to write \(P_q(X^B)=P_q(X)^B\). The monic reciprocals have full degree in the reduction and acquire a factor \(X^{r-h}\) if \(r>h\). In either family, every monic rational factor of the reciprocal must therefore have degree
\[
a q+b,\qquad 0\le a\le B,\quad 0\le b\le r .
\tag{1}
\]
The degree-\(q\) factor coming from \(P_q\) stays irreducible on taking reciprocals, and the remaining factors have total degree \(r\).

## Excluding every proper degree

Suppose \(B+r=2^e\) and \(q\equiv1\pmod{2^e}\). Then \(2^e\mid n\). If \(e\ge2\) for \(P_n\), or \(e\ge3\) for \(Q_n\), the binary divisibility theorem forces the degree in (1) to be a multiple of \(2^e\). But it is congruent to \(a+b\) modulo \(2^e\), with \(0\le a+b\le B+r=2^e\). The only possibilities are the zero degree and the whole degree \(n\).

For \((B,r,e)=(3,1,2)\), every even ternary exponent \(t\) on the list has \(q=3^t\equiv1\pmod4\), giving the unweighted cases. For \((B,r,e)=(9,7,4)\), the seven listed exponents are divisible by four, hence \(q\equiv1\pmod{16}\), giving both families. Finally \((B,r,e)=(81,47,7)\) and \(t=320\) satisfy \(q\equiv1\pmod{128}\), giving the last case. The [integer checker](verify-ternary-certificates.py) verifies the base and padding conditions without constructing any coefficient list.
