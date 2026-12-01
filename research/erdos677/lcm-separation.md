# A growing lower bound on the separation of equal interval LCMs

For the published \(k^{3/2-o(1)}\) gap bound of Danesh and Bianchetti and a later improvement, see the [polynomial separation result](polynomial-gap.md).

Let \(M(n,k)=\operatorname{lcm}(n+1,\ldots,n+k)\). If \(m\ge n+k\) and \(M(m,k)=M(n,k)\), then for large \(k\)
\[
m-n\ge k\log k-O\bigl(k\log k\,e^{-c\sqrt{\log k}}\bigr)
\]
for an absolute \(c>0\). In particular, for every fixed \(\epsilon>0\), all sufficiently long disjoint blocks whose starts are separated by at most \(k\log k-\epsilon k\) have distinct LCMs. This leaves open the cases with larger separations in [Erdős Problem 677](https://www.erdosproblems.com/677).

## A common LCM lies between two explicit bounds

Suppose the LCMs agree, and write \(d=m-n\), \(D=d+k-1\), and \(L=M(n,k)=M(m,k)\). Each maximal prime power \(p^a\) dividing \(L\) divides a term in each block. The difference of those two terms is a positive multiple of \(p^a\) at most \(D\). Therefore
\[
L\mid\operatorname{lcm}(1,\ldots,D),
\qquad \log L\le\psi(D),
\]
where \(\psi(D)=\sum_{p^j\le D}\log p\) is the Chebyshev function.

For each prime power \(q=p^j\), there are at most \(1+\lfloor(k-1)/q\rfloor\) multiples of \(q\) among \(m+1,\ldots,m+k\). To compute the valuation of the product divided by its LCM, sum the number of multiples at every level after subtracting one at each occupied level. The resulting valuation is at most the valuation of \((k-1)!\). Hence
\[
\frac{\prod_{i=1}^k (m+i)}{(k-1)!}\le L,
\qquad
k\log(m+1)\le\psi(D)+\log((k-1)!).
\tag{1}
\]

## When the later start is at most the square of the length

Baker, Harman and Pintz show that \([x-x^{21/40},x]\) contains a prime for all sufficiently large \(x\). Take \(x=m+k\). If \(x^{21/40}<k\), that prime lies in the later block, is greater than \(m\), and therefore divides no term in the earlier block. Equality of the LCMs requires \(m+k\ge k^{40/21}\) for large \(k\). [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)

If \(m\le k^2\), the interval \((m,m+\sqrt m]\) lies in the later block. Baker and Harman prove that this interval contains an integer with a prime factor greater than \(m^{0.7428}\), for all sufficiently large \(m\). The common LCM then has a prime factor greater than \(m^{0.7428}\), so the bound on every maximal prime power gives
\[
D > m^{0.7428}\ge (k^{40/21}-k)^{0.7428}.
\tag{2}
\]
The power of \(k\) on the right is asymptotically \(1238/875>1\), which exceeds the scale \(k\log k\). This also gives a separate lower bound on \(D\) in the range \(m\le k^2\). [Baker–Harman, *Numbers with a Large Prime Factor II*](https://citeseerx.ist.psu.edu/document?doi=c28b2497ae41b7760a0d684cddb6ac7d2994b8ac&repid=rep1&type=pdf#page=1)

## Separation for large blocks

It suffices to consider \(d\le k\log k\). In this range \(2k-1\le D\le k\log k+k\). The prime number theorem with its classical de la Vallée Poussin error gives
\[
\psi(D)=D+O\bigl(k\log k\,e^{-c\sqrt{\log k}}\bigr)
\]
uniformly over these \(D\), and Stirling's estimate gives \(\log((k-1)!)=k\log k-k+O(\log k)\). By (2), equality in this range requires \(m>k^2\). Substituting in (1) gives
\[
2k\log k < D+k\log k-k+
O\bigl(k\log k\,e^{-c\sqrt{\log k}}\bigr).
\]
Since \(D=d+k-1\), rearrangement proves the stated separation bound. [Prime number theorem error estimates](https://www.sciencedirect.com/science/article/abs/pii/S0022247X23004638)
