# Recurring outer prime-gap differences

For the \(j\)th prime \(p_j\), let \(G_j=p_{j+1}-p_j\). OEIS A110854 is \(a(n)=G_{2n+1}-G_{2n-1}\). The conjecture asks whether its absolute values include every nonnegative even integer and 1. The results below establish infinitely many recurring multiples in each divisibility class and verify every even integer through 468. The full surjectivity statement remains open. [OEIS A110854](https://oeis.org/A110854) · [Left to Solve target](https://lefttosolve.com/p/OeisA110854.conjecture.R1.H2)

## Recurring multiples in every starting phase

Fix a period \(s\ge1\) and a starting phase \(r\bmod s\). There is a constant \(C_s\) such that for each integer \(q\ge1\), some signed value \(d>0\) with \(q\mid d\) and \(q\le d\le C_sq\) occurs infinitely often as \(G_{j+2}-G_j\) with \(j\equiv r\pmod s\). The same holds for a negative value with \(q\le|d|\le C_sq\). Thus for every \(q\), infinitely many distinct positive multiples of \(q\) and infinitely many distinct negative multiples of \(q\) recur infinitely often in A110854. For this last deduction take \(s=2,r=1\) and apply the bound to arbitrarily large multiples of \(q\).

Set \(m=s+3\), and choose \(k\) at least the Banks–Freiberg–Turnage-Butterbaugh threshold for producing \(m\) consecutive primes. Use the \(k\) offsets \(q2^1,\ldots,q2^k\). The shifts are admissible because modulo a prime dividing \(2q\) all offsets are zero, while modulo any other prime every offset is nonzero. Their Theorem 1, applied with multiplier 1, supplies a fixed increasing subtuple \(h_1,\ldots,h_m\) whose translates occur as consecutive primes infinitely often. The proof adapts their increasing-gap construction in Corollary 1. [Consecutive primes in tuples, Theorem 1 and Corollary 1](https://arxiv.org/pdf/1311.7003)

For every subblock of four of these primes the last outer gap exceeds the first. In fact, for any \(i_1<i_2<i_3<i_4\), the inequality \(2^{i_4}-2^{i_3}\ge2^{i_3}>2^{i_2}-2^{i_1}\) gives strict inequality. The outer-gap difference is therefore a positive multiple of \(q\) bounded by \(q2^k\). There are exactly \(s\) consecutive possible starting indices for four-prime subblocks of the fixed \(m\)-tuple. In each translation exactly one has the required start phase. Some subblock is selected infinitely often by the pigeonhole principle. Taking the reflected tuple of offsets gives the negative case, with the same bound \(C_s=2^k\).

For A117027 this also proves that both determinant signs occur infinitely often in each individual phase modulo four. The sign identity is \(p(G_{j+2}-G_j)-G_j(G_j+G_{j+1})\), where \(p\) is the first prime of the block. The correction is fixed in a repeating subblock while \(p\) grows. Infinitude alone leaves the sign densities open. [A117027 gap estimates](https://github.com/siddsg7/open-math-agents/tree/203891d8471f2b9bc9d37fd8c010125e89227a16/research/a117027)

Lean 4.33.1 checked the power-of-two inequality, the translated and scaled gap identity, and the odd-index selection for \(s=2\) in `A110854PowerTuple.lean`. The infinite supply of consecutive prime blocks uses the cited theorem.

## Finite range without a global prime count

In \([10^{18},10^{18}+10^9-1]\), the exact segmented sieve found 24,127,085 primes. For each even \(d\) from 0 through 468, two blocks have absolute outer-gap difference \(d\) and opposite starting parities relative to the first prime in the window. Their true starting indices have opposite parity as well, since the two local indices are shifted by the same amount. Exactly one of those blocks therefore starts at an odd-indexed prime, as required by A110854. This gives 252 distinct even values in total, with 522 the largest observed with both parities. The table `a110854-witnesses.csv` records the two complete prime blocks and their zero-based local indices for every value certified in this way.

For example, the two starting primes for 468 are 1,000,000,000,556,679,641 and 1,000,000,000,192,336,093 at local indices 13,432,178 and 4,644,127. The corresponding outer gaps are \((486,18)\) and \((520,52)\), giving absolute difference 468 in both cases. Count 470 is the first value missing from the paired witnesses in this window.

To reproduce, use the prime-window sieve in the adjacent `a117027` archive directory and compute the local parity witnesses from its complete prime list. The list stores native-endian 64-bit unsigned integers and occupies about 184 MiB.

```sh
c++ -O3 -std=c++20 ../a117027/a117027-windows.cpp -o windows
./windows --largest-primes primes.bin 10
python3 a110854-witnesses.py primes.bin a110854-witnesses.csv
```

The `--verify-largest-primes` variant also compares the prime flags throughout the requested window with deterministic 64-bit Miller–Rabin. The full cross-check reproduced the entire prime list and all 252 witness pairs. [Miller–Rabin bases](https://miller-rabin.appspot.com/)
