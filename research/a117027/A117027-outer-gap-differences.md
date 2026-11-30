# Outer gaps of four consecutive primes

OEIS A117027 takes non-overlapping blocks of four consecutive primes and records the determinant \(p_1p_4-p_2p_3\). The Left to Solve conjecture asks whether the ratio of positive to negative determinants converges to a number between 0.8 and 0.9. I proved a bound on the proportion of outer-gap differences falling in any short interval. Exact windows up to \(10^{18}\) also extend the numerical evidence for a larger ratio. The global limit remains open. [OEIS A117027](https://oeis.org/A117027) · [Left to Solve problem](https://lefttosolve.com/p/OeisA117027.conjecture) · [Earlier numerical study and sign identity](https://github.com/google-deepmind/formal-conjectures/issues/8198)

## Bounds for short bands of differences

Let \(g_1,g_2,g_3\) be the successive gaps within a block. Take any interval of integers of length \(Y\) and consider all four-prime blocks wholly contained in it, including overlapping ones. For any real interval \(J\) of length \(0\le L\le\log Y\), the number of those blocks with \(g_3-g_1\in J\) is

\[
O\!\left(\frac{Y(1+L)^{1/3}}{(\log Y)^{4/3}}\right).
\]

The implied constant is absolute and the starting position of either interval is arbitrary. The same bound holds for any set of \(s\) integer differences, with \(1+L\) replaced by \(s\) for \(1\le s\le\log Y\). For primes at most \(X\), equal outer gaps account for at most \(O((\log X)^{-1/3})\) of the blocks in each of the four non-overlapping phases, by the prime number theorem. More generally, for each phase any weak limit of the distributions of \((g_3-g_1)/\log X\) has no point mass, since an interval of width \(\epsilon\le1\) has limiting mass at most \(O(\epsilon^{1/3})\).

To prove the bound, discard blocks with some gap greater than \(H\). Each consecutive gap occurs in at most three blocks, and the sum of all gaps inside the original interval is at most \(Y\). The discarded count is at most \(3Y/H\).

Fix an integer \(\delta\in J\) and write the remaining gaps as \(a,b,c=a+\delta\), all between 1 and \(H\). For each pair \((a,b)\), count four primes at the offsets \(0,a,a+b,a+b+c\). This upper bounds the number of consecutive blocks at these offsets. Put

\[
E=abc(a+b)(b+c)(a+b+c),\qquad B(E)=\prod_{p\mid E,\ p\ge5}(1+4/p).
\]

For every prime \(p\ge5\) with \(p\nmid E\), the four translates have four distinct roots modulo \(p\). Use the Selberg upper-bound sieve with level \(R=\lfloor Y^{1/10}\rfloor\) and only these primes. Aside from at most \(R\) blocks in the entire problem with first prime at most \(R\), four-prime starts survive the sieve. The bound for a fixed pattern of offsets is

\[
O\!\left(\frac{YB(E)}{(\log Y)^4}+Y^{2/5}\right).
\]

Indeed, the main term is at most the interval length divided by the Selberg denominator \(\sum_{d\le R} \prod_{p\mid d}4/(p-4)\), over squarefree \(d\) made from the selected primes. The ordinary optimizing weights have absolute value at most one. The count error summed over their pairs is at most \(\sum_{d,e\le R}4^{\omega([d,e])}\le R^4\). The denominator is at least

\[
\frac1{B(E)}\sum_{\substack{d\le R,\ d\text{ squarefree}\\(d,6)=1}}\frac{4^{\omega(d)}}d
\gg\frac{(\log R)^4}{B(E)}.
\]

For the last estimate, expand \(\prod_{5\le p\le R^{1/16}}(1+4/p)\), which is \(\gg(\log R)^4\) by Mertens’ estimates. Under the normalized divisor weights in that product, the expectation of the log of a divisor is at most \(4\sum_{p\le R^{1/16}}\log(p)/p\le\tfrac14\log R+O(1)\). At least half the mass is therefore at divisors up to \(R\). Separating factors at primes dividing \(E\) loses at most \(B(E)\). [Selberg upper-bound sieve weights](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.538.pdf)

The factor \(B(E)\) averages to \(O(1)\) over the \(a,b\) box uniformly in \(\delta\). For each of its six arguments \(f=a,b,c,a+b,b+c,a+b+c\), a fixed value has at most \(H\) preimages among the eligible pairs. For \(a,b,c\) this follows by fixing one coordinate, and for each of the three sums one can solve for \(b\) after choosing \(a\). The values of all six arguments lie in \([1,3H]\). Also \(\sum_{v\le3H}B(v)^6=O(H)\), by expanding \(B(v)^6=\sum_{d\mid v}b(d)\), with squarefree multiplicative weights \(b(p)=(1+4/p)^6-1=O(1/p)\) at \(p\ge5\) and \(\sum_d b(d)/d<\infty\). Hölder now gives \(\sum_{a,b}B(E)=O(H^2)\). This is the averaging step that sharpens the equal-gap estimate in Left to Solve note #581074 and makes it uniform in the difference interval.

There are at most \(1+L\) integer shifts \(\delta\) to consider. The total is therefore

\[
O\!\left(\frac{Y}{H}+\frac{Y(1+L)H^2}{(\log Y)^4}+(1+L)H^2Y^{2/5}+R\right).
\]

Set \(H=\lfloor(\log Y)^{4/3}/(1+L)^{1/3}\rfloor\) to get the claimed bound.

The argument for an arbitrary set of differences only uses the number of shifts, so one can use \(s\) instead of \(1+L\) throughout. Consequently each fixed phase realizes \(\gg\log X\) distinct absolute outer-gap differences using primes up to \(X\). Indeed, if there are \(A\) such absolute differences, there are at most \(2A\) signed differences in the entire phase. The phase has \(\asymp X/\log X\) blocks, so the bound with \(s\le2A\) forces \(A\gg\log X\) when \(2A\le\log X\). The same argument applies to the odd and even starting-index classes, including the odd-indexed starting primes in [OEIS A110854](https://oeis.org/A110854).

### A consequence for signs pooled by parity

For each parity of the starting prime's index, a positive fraction of all blocks with that parity have \(g_3>g_1\), and a positive fraction have \(g_3<g_1\). This pools two of the four phases in each case.

To see this, let \(M=\pi(X)\) and write \(G_j=p_{j+1}-p_j\). Across the \(M/2+O(1)\) starts of the chosen parity, at most \(2X/(C\log X)\) have either outer gap above \(C\log X\). At most \(O(\epsilon^{1/3}M)\) have \(|G_{j+2}-G_j|\le\epsilon\log X\), by the band estimate and the prime number theorem. Choose \(C\) large and then \(\epsilon\) small so each of these counts is at most \(M/16\) for large \(X\). At least \(3M/8-O(1)\) starts then have a difference of magnitude at least \(\epsilon\log X\) with both gaps at most \(C\log X\). Define \(U_j=\min(G_j,C\log X)\). The sum of \(U_{j+2}-U_j\) over that parity telescopes and has magnitude at most \(C\log X\). If fewer than \(M/8\) differences are negative, at least \(M/4-O(1)\) of the retained differences are positive and each contributes at least \(\epsilon\log X\). The sum of negative contributions in magnitude can be at most their count times \(C\log X\). This forces \(\gg M\) negative differences. The same argument interchanging positive and negative gives the other sign. Clipping preserves the weak direction of each inequality.

These statements transfer to determinant signs in each parity pool. If the first prime is \(p\), the determinant is \(p(g_3-g_1)-g_1(g_1+g_2)\). The sign agrees with the strict outer-gap comparison except for ties, blocks starting at \(p\le2H^2\), or blocks containing a gap greater than \(H\). With \(H=(\log X)^{4/3}\), all three exceptions have density zero. The claim for an individual phase remains open.

## Exact windows in all four phases

In each interval \([B,B+10^8-1]\), enumerate all primes in order and count only blocks wholly contained in the interval. Phase 0 starts at its first prime and phases 1–3 at the next three. Every possible global alignment is represented by one of these phases. In every scanned block the determinant was positive exactly when \(g_3>g_1\).

| Window start \(B\) | Primes in window | Min–max positive/negative ratio | Min–max tie rate |
| ---: | ---: | ---: | ---: |
| \(10^9\) | 4,814,936 | 0.896373–0.900434 | 5.3258%–5.3636% |
| \(10^{12}\) | 3,618,282 | 0.921094–0.924410 | 3.9564%–4.0228% |
| \(10^{15}\) | 2,893,937 | 0.936969–0.939420 | 3.1777%–3.2219% |
| \(10^{16}\) | 2,714,904 | 0.938946–0.944832 | 2.9821%–3.0289% |
| \(10^{17}\) | 2,555,873 | 0.942580–0.947527 | 2.8102%–2.8646% |
| \(10^{18}\) | 2,414,886 | 0.945648–0.950898 | 2.6368%–2.7026% |

The program uses an exact segmented Eratosthenes sieve and evaluates the determinants with 128-bit products. It compares the prime indicators at the beginning, middle and end of each window against deterministic 64-bit Miller–Rabin. A separate run compared every integer in the largest window and reproduced the same four phase rows. `a117027-windows.csv` contains the phase-level counts. Reproduce with `c++ -O3 -std=c++20 a117027-windows.cpp -o windows` and `./windows`. The full primality comparison runs with `./windows --verify-largest-window`. [Miller–Rabin bases](https://miller-rabin.appspot.com/)
