# Eight new prime similarities for A109671

The variant semi-Fibonacci sequence contains copies of every finite prefix scaled by each of the eight primes in the table. The search through index \(2^{32}-1\) also finds the first occurrences of \(2^{15}\) and \(2^{16}\) at 536,878,785 and 2,818,618,431 respectively. Every positive integer through 35,203 occurs in that prefix. The conjecture that every positive integer occurs remains open. [Left to Solve problem](https://lefttosolve.com/p/OeisA109671.conjecture)

Let \(a(1)=1\), \(a(2k)=a(k)\), and \(a(2k+1)=T(a(2k-1),a(k))\), where \(T(x,y)=x-y\) for \(x>y\) and \(T(x,y)=x+y\) otherwise. Larsen's criterion for prime \(p\) asks for a center \(B\) such that the four terms at \(B,\ldots,B+3\) are \((p-1,p,p,2p)\) and the segment \(a(B-1),\ldots,a(1)\) is focusing. Lemma 3.13 then gives \(a(2^jB+k)=p a(k)\) for integers \(j\ge -1\) and \(0<k<2^{j+2}\). Larsen's search through one billion found 22 such primes. [Larsen, *Focusing Sequences and Self-Similarity*, Definition 3.7 and Lemma 3.13](https://www.fq.math.ca/Papers/58-3/larsen021620.pdf)

| Additional prime \(p\) | First focusing center \(B(p)\) |
| ---: | ---: |
| 67 | 1,099,669,248 |
| 73 | 1,446,901,248 |
| 103 | 1,234,120,704 |
| 107 | 1,445,036,352 |
| 109 | 1,299,140,736 |
| 127 | 2,625,225,216 |
| 149 | 2,823,707,520 |
| 157 | 1,368,764,160 |

Consequently, every integer whose cofactor after removing the 30 certified primes is at most 35,203 occurs, and each has infinitely many witnesses. To construct a witness, start with an index for the cofactor. For each removed prime \(p\), replace the current index \(k\) by \(2^j B(p)+k\) with \(2^{j+2}>k\). Once the target value is reached, doubling its index preserves the value.

## Exact focusing test

Write \(P(t)=\sum_{i=1}^t a(i)\). The reverse-prefix focusing inequalities are

\[
  2a(i)-2\le P(B-1)-P(i)\qquad(1\le i<B).
\]

Thus the full reverse condition is equivalent to \(\max_{1\le i<B}(P(i)+2a(i)) \le P(B-1)+2\). The scan updates the maximum and prefix sum as each term arrives. For a second check, let \(D_t=\max_{1\le i\le t}(2a(i)-2-\sum_{i<j\le t}a(j))\). Its update is \(D_t=\max(D_{t-1}-a(t),2a(t)-2)\), with \(D_1=0\). The reverse prefix focuses precisely when \(D_{B-1}=0\).

The scan tests every multiple of six as a candidate center. Larsen's Remark 3.9 gives this condition for odd primes, and Remark 3.8 excludes \(p=2\). Each reported center is accepted after processing its fourth term. Every first occurrence of a positive value is at an odd index, since even indices inherit a smaller index's value. To generate the recurrence, only odd-indexed values below half the search limit must be kept, since these suffice to recover every \(a(k)\) used as an even-indexed term.

## Reproduction

Build the two C++20 programs and run them with the search exponent 32. The first uses compressed 16-bit storage with exact overflow entries. The second visits every index and uses a 32-bit table of odd values. The programs agree on all 64 reported odd-multiplier centers, all 17 first witnesses for powers of two, the first missing value, the maximum, and the prefix sum. The second uses about 4 GiB of memory at exponent 32. The first uses about 2 GiB plus its overflow table. Both reject any recurrence term that would exceed 32 bits.

```sh
c++ -std=c++20 -O3 a109671-focused-scan.cpp -o a109671-scan
c++ -std=c++20 -O3 a109671-focused-verify.cpp -o a109671-verify
./a109671-scan 32
./a109671-verify 32
```

The primary output lists each power's exponent, first occurrence, first occurrence with the preceding odd value equal to one, first occurrence with the intervening even value equal to one, and first occurrence with equal inputs to \(T\). A zero means the indicated event was absent through index \(2^{32}-1\). The independent output lists the power itself and its first occurrence. In particular, both ordered unit-input mechanisms have no witness in this prefix for \(2^{12}\) through \(2^{16}\), even though all five values occur. The two complete logs are [primary scan](a109671-scan-32.txt) and [independent check](a109671-verify-32.txt).
