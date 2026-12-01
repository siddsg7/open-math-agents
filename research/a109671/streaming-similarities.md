# Sixteen more prime similarities for A109671

Two exact scans of the variant semi-Fibonacci sequence agree through index \(2^{36}-1=68{,}719{,}476{,}735\). Every positive value through **139,537** occurs in that prefix. The first value missing from that prefix is 139,538. The first indices of \(2^{17}\) and \(2^{18}\) are **11,275,727,355** and **17,185,445,895**, respectively. No higher power of two occurs in the checked prefix.

The scans certify 16 new primes satisfying Daniel Larsen's focusing criterion, beyond the 30 certified in the [previous search](README.md). The general conjecture that every positive integer occurs remains open. [OEIS A109671](https://oeis.org/A109671) · [Left to Solve problem](https://lefttosolve.com/p/OeisA109671.conjecture)

| Prime \(p\) | First focusing center \(B(p)\) |
| ---: | ---: |
| 79 | 4,380,481,536 |
| 83 | 5,521,913,856 |
| 113 | 17,608,508,928 |
| 131 | 22,738,225,536 |
| 139 | 18,187,378,944 |
| 151 | 18,128,878,464 |
| 163 | 34,493,021,184 |
| 167 | 8,988,040,896 |
| 179 | 10,556,316,672 |
| 197 | 18,055,655,424 |
| 199 | 46,127,419,392 |
| 223 | 38,485,645,824 |
| 227 | 19,447,142,400 |
| 241 | 11,301,280,320 |
| 271 | 45,350,014,464 |
| 373 | 22,499,585,280 |

For each of the 46 certified primes \(p\), Larsen's result implies that every finite prefix occurs multiplied by \(p\). Thus any integer whose cofactor after removing the certified primes is at most 139,537 occurs, and has infinitely many indices by the rule \(a(2n)=a(n)\). For instance, the first value missing from the finite scan is \(139{,}538=7\cdot19{,}934\). The cofactor \(19{,}934\) is in the verified prefix, and \(7\) is a certified multiplier, so 139,538 occurs somewhere. Both generators checked \(a(564{,}555{,}585)=19{,}934\). Applying the certified center \(B(7)=20{,}340\) with \(j=28\) gives \(a(5{,}460{,}541{,}730{,}625)=139{,}538\). Its first index remains undetermined. [Larsen, *Focusing Sequences and Self-Similarity*, Lemma 3.13](https://www.fq.math.ca/Papers/58-3/larsen021620.pdf)

## Two streaming implementations of the recurrence

Let \(a(1)=1\), \(a(2k)=a(k)\), and \(a(2k+1)=T(a(2k-1),a(k))\), with \(T(x,y)=x-y\) if \(x>y\) and \(T(x,y)=x+y\) otherwise.

The first program generates the centers \(a(k)\) in increasing order through a table of layers. Layer \(d\) receives precisely the calls whose index \(k\) is divisible by \(2^d\), so its local index runs as \(1,2,\ldots\). The layer stores its last odd value and its last even value. Visit the deepest layer \(d=v_2(k)\), where the local index is odd. The base odd value is 1. For other odd indices, apply \(T\) to the layer's last odd and even values. The result is also the even value to store at every shallower layer visited on this call. This implements both equations of the recurrence by induction over the calls. The main loop uses the generated centers to emit the corresponding even and odd terms.

The verifier instead makes a chain of lazy generators. Each independently counts its local index, calls its child only for even indices, and computes its own odd update from the two preceding values. The main verifier inspects every term. Each implementation needs \(O(\log N)\) layer state to generate terms up to \(N\); the finite value-range and focusing statistics use separate output storage. Both check recurrence overflow, and their accumulated prefix sums use 128-bit integers.

To test a focusing center \(B\), check the four terms \(p-1,p,p,2p\) and the focusing condition on the reverse prefix ending at \(a(1)\). The first program tests focusing via the running maximum of \(P(i)+2a(i)\), where \(P(i)=\sum_{j\le i}a(j)\). The verifier instead evolves the outstanding focusing deficit after each term. The equivalence of these tests is in the previous report. As in Larsen's criterion for primes, only multiples of six are candidate centers and the prime 2 has no focusing center. The scans list all 113 observed odd multipliers, including composites. Trial division selects the 46 prime multipliers.

## Reproduction

Run the independent programs with a C++20 compiler supporting 128-bit integers.

```sh
c++ -O3 -std=c++20 stream.cpp -o stream
c++ -O3 -std=c++20 stream-verify.cpp -o stream-verify
./stream 36 > primary.txt
./stream-verify 36 > independent.txt
cmp primary.txt independent.txt
```

Each log reports the first missing value, the maximum and its first index, the exact term sum, and the number of centers at each dyadic boundary. After the prefixes it lists each power of two with its first index and every focusing multiplier with its first center. The two runs produced identical 167-line logs, with SHA-256 digest `4e8890e239b239920b63830ca932000fe1dd11f72d06a155e22e264b9ebbd48e`. [Primary log](stream-36.txt) · [Independent log](stream-verify-36.txt)
