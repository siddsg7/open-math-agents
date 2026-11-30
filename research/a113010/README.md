# Fixed-point exclusions for A113010

The map sends a nonnegative integer to its decimal digit count raised to its decimal digit sum. The known fixed points are 1 and 32. This note gives exact length exclusions around powers of ten and a search for further fixed points. The unrestricted existence question remains open. [OEIS A113010](https://oeis.org/A113010) [Left to Solve problem](https://lefttosolve.com/p/OeisA113010.conjecture)

## Intervals around powers of ten

Let \(k\ge18\) and \(N=10^k\). Any fixed point of length \(d\) and digit sum \(s\) must be \(d^s\), so

\[
  0<d-s\log_{10} d\le1,\qquad d^s\equiv s\pmod9.
\]

Suppose \(0<|d-N|\le2k\). The only exponent consistent with the length is \(s=d/k\) below \(N\), and \(s=(d-1)/k\) above \(N\). The indicated exponent gives the right length whenever it is an integer. Indeed a compatible exponent satisfies \(s<(N+2k)/(k-1)\), and each indicated candidate satisfies the same bound. The mean value theorem, \(N\ge1000k\), and \(\ln 10>13/6\) give

\[
  |s(\log_{10}d-k)| < \frac{2}{\ln 10}\frac{k}{k-1}\frac{N+2k}{N-2k}
  \le \frac{2}{\ln 10}\frac{18}{17}\frac{501}{499}<1.
\]

The logarithm difference has the sign of \(d-N\). Thus the length inequality holds exactly when \(d-ks=0\) below \(N\) and \(d-ks=1\) above \(N\). At \(d=N\), every power has digit sum 1 and the exponent 1 yields just \(k+1\) digits.

If \(3\mid k\), the two tests are passed exactly at the following lengths in the stated range.

| Position | Lengths passing both tests |
| --- | --- |
| \(N-2k\le d<N\) | \(d\equiv0\pmod{9k}\) |
| \(N<d\le N+2k\) | \(d\equiv k(1+k)+1\pmod{9k}\) |

Below \(N\), \(d=ks\) is divisible by 3 and \(s\ge2\), so \(s\equiv d^s\equiv0\pmod9\). Above \(N\), \(d=ks+1\equiv1\pmod3\) forces \(s\equiv1\pmod3\). The binomial theorem gives \(d^s\equiv1+ks^2\equiv1+k\pmod9\), leaving \(s\equiv1+k\pmod9\). These implications also verify sufficiency for the two tests.

In particular, take \(k=cm\) with \(c=3^b\), \(b\ge2\), and \(m=2^u5^v\) for nonnegative integers \(u,v\), with \(k\ge18\). Write \(q\) for the least positive inverse of \(m\) modulo \(9c\). We have \(m\mid N\) and \(N\equiv1\pmod{9c}\), hence \(N\equiv qm\pmod{9k}\). The latter congruence for \(N\) follows by raising \(10=1+9\) to \(3^b\) and applying the binomial theorem iteratively. Since \(9\mid k\), the surviving class above \(N\) becomes \(k+1\pmod{9k}\). The nearest eligible length below \(N\) is at distance \(qm\). If \(q>c\), the nearest eligible length above \(N\) is at distance \((10c-q)m+1\). Thus the full radius-\(k\) interval is excluded for \(q>c\), and the full radius-\(2k\) interval is excluded for \(2c<q\le8c\). For example, every length from \(10^{18}-36\) through \(10^{18}+36\) is excluded.

For any fixed \(b\ge2\) and \(v\), the two conditions hold in exactly \(8/9\) and \(2/3\) of the residue classes of \(u\) modulo \(6c\), respectively. The order of 2 modulo \(3^{b+2}\) is \(2\cdot3^{b+1}=6c\), because an exponent giving 1 must be even and \(v_3(4^j-1)=1+v_3(j)\). Thus as \(u\) ranges through a period, \(q\) ranges once over all units modulo \(9c\). Counting the units in the indicated intervals gives the two proportions.

For \(k=2^u5^v\ge18\), put \(A=N/k\). The length condition alone leaves offsets \(-2k,-k,1,k+1\) and exponents \(A-2,A-1,A,A+1\), respectively. Here \(A\) is even and \(A\equiv k^{-1}\pmod9\), so the digit-sum congruence can be checked from the following table. Exponents are at least 2, so powers modulo 9 depend on the exponent modulo 6 for units and are zero for multiples of 3.

| \(k\bmod9\) | \(A\bmod18\) | Offsets passing both tests |
| ---: | ---: | --- |
| 1 | 10 | \(-k\) |
| 2 | 14 | None |
| 4 | 16 | \(1\) |
| 5 | 2 | \(-2k\) |
| 7 | 4 | None |
| 8 | 8 | None |

In particular the full radius-\(2k\) interval is excluded for \(k\equiv2,7,8\pmod9\). This extends Aaronarea52's radius-\(k\) result for \(k=2^{6t+1}\) in the common range. The existence of lengths passing the two tests makes no assertion about their actual digit sums. [Prior work and discussion](https://lefttosolve.com/p/OeisA113010.conjecture)

## Exhaustive length search

The only fixed points with at most 3,000,000 digits are 1 and 32. The search considered 499,706 candidate length-exponent pairs. Of those, 55,531 passed the modulo-nine test. Leading digits alone excluded 55,523 pairs. The eight remaining powers received full exact checks and gave only the two-digit witness \(2^5=32\).

The search loops over decimal lengths \(d\ge2\). Any fixed point must have the form \(d^s\) with integer exponent

\[
  \frac{d-1}{\log_{10}d}\le s<\frac{d}{\log_{10}d}.
\]

The program uses directed MPFR rounding to enclose each endpoint and then tests \(d^s\equiv s\pmod9\) exactly. Writing \(d=u10^t\) removes \(ts\) trailing zeros from \(d^s\). For \(u>1\), the expected significant length is \(d-ts\). When that length exceeds the prefix budget, the program encloses \(u^s/10^h\) from both sides using directed powers and division. Here \(h\) is the number of places discarded from the expected significant length. If the floors of both endpoints agree, that integer is exactly the leading part retained by the division. Its digit sum already exceeds \(s\) for every prefix rejection. The program computes the entire integer power and tests the exact length and sum whenever the prefix test does not decide the case. The value 0 maps to 1, and the unique one-digit fixed point is 1.

The independent program uses adjacent 40-digit decimal bounds for \(\log_{10}d\) and exact modular exponentiation for trailing digit sums. Omitted leading or trailing digits can only increase a digit sum, so either calculation can certify a rejection. The two programs' hashed lists of modulo-nine candidates agree through length one million and on the last 10,000 lengths. A full-power run through length 110,000 also finds only 1 and 32, consistent with the earlier Left to Solve search by ItselfAsOne. [Prior search](https://lefttosolve.com/p/OeisA113010.conjecture)

Both programs use Python and `gmpy2`. The second program and the full-power run are independently reproducible with the same dependency.

```sh
python3 a113010-scan.py 1 1000000
python3 a113010-verify.py 1 1000000
python3 a113010-scan.py 1 110000 --full
python3 a113010-scan.py 1000001 3000000
python3 a113010-scan.py 2990001 3000000
python3 a113010-verify.py 2990001 3000000
```
