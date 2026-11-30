# The longest strictly increasing totient subsequences through \(2^{32}-1\)

For every \(2\le N\le4,294,967,295\), the longest strictly increasing subsequence of \(\varphi(1),\ldots,\varphi(N)\) has length \(\pi(N)\). At the endpoint the common value is **203,280,221**. For every \(121\le N\) in that range, there are exactly **56** optimal subsequences of indices, and each contains every prime from 127 through \(N\). The exact claim for unrestricted \(N\) remains open. Tao proved asymptotic equality, including for the weakly increasing variant. [Left to Solve exact problem](https://lefttosolve.com/p/Erdos49.erdos_49.variants.primes_maximal) [Tao's asymptotic result](https://arxiv.org/abs/2309.02325)

## Which optimal subsequences occur

The only composite integers in the checked range that can end an optimal subsequence of their own prefix are 4, 9, 25 and 121. To deduce the forced prime tail, consider an optimum of the prefix through \(N\ge121\). If its final term is \(m\), the checked equality at \(m\) and \(N\) forces \(\pi(m)=\pi(N)\). When the last prime through \(N\) exceeds 121, this makes \(m\) that prime. Otherwise \(m\) would be a composite above 121 ending an optimum of its own prefix. Deleting the final prime gives an optimum through one less than that prime. There is no prime or optimal composite endpoint from 122 through 126. Iterating therefore leaves an optimum through 121, where \(\pi(121)=30\).

Every optimum through 121 consists of the following choices, taken in increasing order of index.

- One of the 14 strictly increasing length-four subsequences of totients at indices 1 through 9.
- Every prime from 11 through 109, with either 23 or 25 in the slot between 19 and 29.
- Either 113 or 121 as the final index.

The first nine totients are \(1,1,2,2,4,2,6,4,6\). For the length-four choices, select index 1 or 2 for totient 1. If the totient 4 is taken from index 5, there are two choices each for its preceding totient 2 and its following totient 6. If it is taken from index 8, there are three choices for its preceding totient 2 and one for the following totient 6. This gives \(2(4+3)=14\). Direct gcd counts and a quadratic dynamic program verify the four composite endpoints and the full list of optima through 121. The two independent choices later in the sequence give \(14\cdot2\cdot2=56\).

## Exact verification

Let \(b_j\) be the smallest possible final totient of an increasing subsequence of length \(j\) in the processed prefix. The entries are strictly increasing: dropping the last term of an optimum for \(j+1\) gives a feasible smaller totient for length \(j\). To process a new value \(x\), find the first \(b_j\ge x\), and replace it by \(x\). If no such term exists, append \(x\). The longest subsequence ending at the new position has length \(j\), since precisely the earlier lengths with \(b_i<x\) can be extended with it. In particular, a composite can end an optimum of its own prefix exactly when its totient equals the last entry after this update.

The primary scan maintains the set of tails in a hierarchy of bitmaps. Each summary level marks the nonempty words in the level below it, allowing a successor query without scanning empty words. Totients are even for \(n>2\), and \(\varphi(1)=\varphi(2)=1\), so storing \(\lfloor\varphi(n)/2\rfloor\) preserves the order on all actual totient values. The primary segmented totient sieve uses \(\varphi(n)=n\prod_{p\mid n}(1-1/p)\). After all small prime factors have been removed, any remainder above one is prime and contributes its final factor. It counts primes by \(\varphi(n)=n-1\) for \(n\ge2\).

The independent scan uses segmented least prime factors and the recurrence \(\varphi(pu)=p\varphi(u)\) when \(p\mid u\), and \(\varphi(pu)=(p-1)\varphi(u)\) otherwise. It stores an ordered array of tails, uses binary search with checked brackets, and counts primes directly from the least-factor sieve. Both check every prefix beginning at \(N=2\). Their checkpoint logs agree on the subsequence lengths and prime counts, the composite endpoint statistics, the sum of all totients, and a rolling checksum of the totient stream. The previous Left to Solve checks went through \(10^8\). [Prior computations and discussion](https://lefttosolve.com/p/Erdos49.erdos_49.variants.primes_maximal)

```sh
c++ -std=c++20 -O3 erdos49-scan.cpp -o erdos49-scan
c++ -std=c++20 -O3 erdos49-verify.cpp -o erdos49-verify
./erdos49-scan 4294967295 100000000
./erdos49-verify 4294967295 100000000
python3 erdos49-prefix.py
```
