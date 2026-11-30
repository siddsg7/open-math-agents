# Square, pentagonal and hexagonal representation counts

Let \(a(n)\) count triples of nonnegative integers with

\[
n=x^2+\frac{y(3y-1)}2+z(2z-1).
\]

Zhi-Wei Sun conjectured that every positive integer occurs as an exact value of \(a(n)\). The finite search below extends the table of first occurrences through count 7,915. The proof in the second part shows that each fixed arithmetic progression contains a positive proportion of indices with representation counts of order at least \(\sqrt n\). The exact-count conjecture remains open. [OEIS A160324](https://oeis.org/A160324) · [OEIS A165141](https://oeis.org/A165141) · [Left to Solve target](https://lefttosolve.com/p/OeisA160324.conjecture3.R1.H2)

## Exact first occurrences

Two modular computations agreed on every coefficient for \(0\le n\le67{,}108{,}863\). Every count from 1 to 7,915 occurs in that range. Count 7,916 is the first absent count in the range. All 67,108,864 indices have at least one representation. The largest count observed was 8,747, first attained at \(n=67{,}093{,}042\).

| Representation count | First positive index |
| ---: | ---: |
| 5,001 | 24,260,252 |
| 6,000 | 35,776,526 |
| 7,000 | 47,598,372 |
| 7,500 | 55,033,907 |
| 7,912 | 66,531,117 |
| 7,915 | 57,893,932 |
| 7,917 | 59,916,797 |

`a165141-extension.txt` records the first positive index for every count from 5,001 through 7,915. The calculation agrees with all 50,001 published sequence terms in the A160324 b-file and all 5,000 published first positive indices in the A165141 b-file. The positive-index convention matters for count 1, since \(a(0)=1\) and the first positive index with one representation is 3. Direct enumeration also checked seven indices, including the first attainments of 5,001, 7,912, 7,915 and the observed maximum of 8,747. [A160324 b-file](https://oeis.org/A160324/b160324.txt) · [A165141 b-file](https://oeis.org/A165141/b165141.txt)

### Reproduction

The first program enumerates the pentagonal–hexagonal pair sums and convolves their generating polynomial with the square polynomial. The second enumerates the square–hexagonal pair sums and convolves with the pentagonal polynomial. They use different radix-2 transforms and prime moduli 2,013,265,921 and 2,281,701,377. The programs test primality and the necessary root orders. Padding each degree-\(N\) input to length \(2^{27}>2N\) prevents wraparound of the polynomial degree. Each pair \((x,y)\) determines at most one \(z\), and both \(x\) and \(y\) are at most \(\sqrt N\), so the integer coefficient is less than either modulus. The binary array uses native-endian 32-bit unsigned integers. The full transforms use about 1 GiB of RAM.

```sh
c++ -O3 -std=c++20 a160324-counts.cpp -o counts
c++ -O3 -std=c++20 a160324-verify.cpp -o verify
./counts 67108863 terms.bin first.txt
./verify 67108863 terms.bin 24260252 35776526 47598372 55033907 57893932 66531117 67093042
curl -fsS https://oeis.org/A160324/b160324.txt -o b160324.txt
curl -fsS https://oeis.org/A165141/b165141.txt -o b165141.txt
python3 a160324-check-tables.py terms.bin first.txt b160324.txt b165141.txt a165141-extension.txt
```

## Many large counts in every progression

For each fixed \(m\ge1\) and residue \(r\bmod m\), there are constants \(c_{m,r},d_{m,r}>0\) such that for all sufficiently large \(X\), at least \(d_{m,r}X\) integers \(X/2<n\le X\) with \(n\equiv r\pmod m\) satisfy \(a(n)\ge c_{m,r}\sqrt X\).

Write \(F(x,y,z)=x^2+y(3y-1)/2+z(2z-1)\). Let \(\delta_m(r)\) be the fraction of triples modulo \(2m\) with \(F\equiv r\pmod m\). Using \(2m\) accounts for the division by two in the pentagonal term. Counting lattice points in the translated positive octant of an ellipsoid gives the first moment

\[
\sum_{\substack{0\le n\le X\\n\equiv r\bmod m}} a(n)
=\frac{\pi}{6\sqrt3}\,\delta_m(r)X^{3/2}+O_m(X).
\]

In detail, completing the squares in \(F\) gives \(x^2+\tfrac32(y-\tfrac16)^2+2(z-\tfrac14)^2-\tfrac16\). Removing the fixed shifts in the coordinate planes and the fixed addition to the squared radius changes the ellipsoid-octant volume by \(O(X)\). The unshifted volume is one eighth of the ellipsoid with semi-axes \(\sqrt X,\sqrt{2X/3},\sqrt{X/2}\), hence \(\pi X^{3/2}/(6\sqrt3)\). For a fixed residue triple modulo \(2m\), partition space into cubes of side \(2m\) with one point of that lattice each. Only cubes meeting the boundary contribute counting error. Their union is contained in a fixed-width neighborhood of the three bounding planes and the curved boundary, of volume \(O_m(X)\). Each residue class therefore contributes its volume fraction \((2m)^{-3}\) up to \(O_m(X)\), and summing the permitted classes gives the formula.

Every \(\delta_m(r)\) is positive. In fact the local weights for congruences modulo \(2^e\) and \(3^e\) are uniform. The polynomial \(z(2z-1)\) permutes residues modulo \(2^e\), since the difference of its values at \(z,z'\) is \((z-z')(2(z+z')-1)\) with an odd second factor. For the pentagonal polynomial modulo \(3^e\), the difference is \((y-y')(3(y+y')-1)/2\), again with a unit second factor. For a prime \(p\ge5\), completing the squares gives

\[
24F+4=24x^2+(6y-1)^2+3(4z-1)^2.
\]

Over \(\mathbb F_p\), the number of solutions of \(A x^2+B u^2+C v^2=t\) for \(ABC\ne0\) is \(p^2+p\chi(-ABCt)\), where \(\chi\) is the quadratic character with \(\chi(0)=0\). One way to count is to observe that \(B u^2+C v^2=s\) has \(p-\chi(-BC)\) solutions for \(s\ne0\), and \(p+(p-1)\chi(-BC)\) for \(s=0\). These identities follow from counting \((v-w)(v+w)=h\), which has \(p-1\) solutions for \(h\ne0\). Then sum over \(x\), using \(1+\chi(At)\) choices for \(A x^2=t\). Thus here there are \(p^2+p\chi(-2(6r+1))\) solutions. At most one is singular, since the gradient of the diagonal form vanishes only at the origin. At least one solution lifts to every power of \(p\), by correcting a coordinate with nonzero derivative at each step. The residue substitutions involving 6 and 4 are invertible at these primes. The Chinese remainder theorem combines the local solutions.

For the second moment,

\[
\sum_{0\le n\le X}a(n)^2=O(X^2).
\]

Each pair of triples with the same \(F\)-value corresponds, via \(u=6y-1\) and \(v=4z-1\), to an integer pair \((U,V)\) with \(U\cdot V=0\), where

\[
U=(24(x-x'),u-u',3(v-v')),\qquad V=(x+x',u+u',v+v').
\]

The map is injective because the sums and differences recover the two triples. Both vectors are in \([-H,H]^3\) for \(H=O(\sqrt X)\). The pairs with \(U=0\) account for \(O(H^3)\). For nonzero \(U\), divide by its coordinate gcd to obtain a primitive vector \(U_0\) of height \(h=\|U_0\|_\infty\). There are \(O(h^2)\) choices for such a vector of height \(h\) and at most \(H/h\) positive multiples. Choose a coordinate of \(U_0\) with absolute value \(h\). For the remaining two coordinates of \(V\), the dot-product condition implies one congruence modulo \(h\). The two coefficients and \(h\) have gcd one, so exactly \(h\) of the \(h^2\) pairs of residues satisfy it. Partitioning into blocks of length \(h\) bounds the number of choices for the coordinate pair by \(O((1+H/h)^2h)=O(H^2/h)\), using \(h\le H\). The third coordinate is then determined. Summing \(O(h^2)\cdot H/h\cdot O(H^2/h)\) over \(1\le h\le H\) gives \(O(H^4)=O(X^2)\).

The first moment on the interval \((X/2,X]\) is \(\gg_{m,r} X^{3/2}\). Taking \(c_{m,r}\) sufficiently small, the terms below \(c_{m,r}\sqrt X\) account for at most half this sum. Cauchy–Schwarz with the second moment forces \(\gg_{m,r} X\) terms above the threshold. This proves the stated claim.

The moment estimates and exact counts are on the Left to Solve desk in notes #761963 and #762038. [Desk notes](https://lefttosolve.com/api/desk/board?problem=OeisA160324.conjecture3.R1.H2&since=760881)
