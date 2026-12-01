# Line-size profiles from general line arrangements

Let \(F(n)\) count the line-size profiles of \(n\) distinct real plane points, recording each line containing at least two of them. Call a line rich if it contains at least three. Let \(F_2(n)\) count the profiles that have a realization in which every point is on at most two rich lines.

Then
\[
\log F_2(n)=\frac{2\pi}{\sqrt3}\sqrt n+O(n^{1/4}),
\qquad
\liminf_{n\to\infty}\frac{\log F(n)}{\sqrt n}\ge\frac{2\pi}{\sqrt3}.
\]
The constant \(2\pi/\sqrt3=3.627598\ldots\) improves the previous two-direction lower bound \(\pi\sqrt{10}/3\). The unrestricted limit remains open. [Erdős Problem 733](https://www.erdosproblems.com/733) · [Previous grid proof](README.md)

## Exact criterion for the restricted profiles

Let \(d_1\ge\cdots\ge d_m\ge3\) be the desired rich-line sizes, and \(W=\sum_i d_i\). Set
\[
D=\max\left(\{0\}\cup
\left\{\sum_{i\le k}d_i-k(k-1)-\sum_{i>k}\min(k,d_i):1\le k\le m\right\}\right).
\]
Let \(L\) be the smallest integer at least \(D\) with \(L\equiv W\pmod2\). The list occurs in the restricted class on \(n\) points exactly when \(W+L\le 2n\).

To see this, a point on two rich lines makes an edge between the vertices assigned to those lines. A point on just one rich line makes an edge from its vertex to a separate degree-one vertex. A pair of lines meets in at most one point, so the graph is simple. Points on no rich lines can be omitted at this stage. Thus a realization with \(l\) points on exactly one rich line gives a simple graph with degree sequence \((d_1,\ldots,d_m,1^l)\), and there are \((W+l)/2\le n\) edges.

Conversely, any simple graph can be represented by selected pairwise intersections of lines so that its vertices of degree at least three give exactly the rich lines. In fact, take lines \(y=i x+b_i\) with distinct integer slopes. The intercepts can be chosen rationally to avoid any three lines being concurrent and any triple of pairwise disjoint index-pairs having collinear intersections. Each concurrency condition is a nontrivial linear equation in the intercepts. For three disjoint pairs, one can assign their three intersections to any three noncollinear points by choosing the two intercepts of each pair independently. Hence the collinearity determinant for those pairs is a nonzero polynomial in the intercepts, after clearing fixed denominators. There are finitely many conditions and the complement of their zero sets is open and dense.

For any other triple of edges, two share a vertex \(i\). Their two intersections lie on the \(i\)th line. Unless the third edge also uses \(i\), its intersection is outside that line by the absence of three-line concurrence. Thus the selected points have no unintended rich lines. To pad the graph to \(n\) edges, add disjoint isolated edges before carrying out the construction. Each point lies on at most two of the rich lines. This proves the geometric equivalence with graph realizability.

The Erdős–Gallai inequalities for the degree list with \(l\) ones and \(1\le k\le m\) are precisely \(l\ge D\), together with the parity requirement for the sum of degrees. If \(m\ge1\) and \(k=m+j\), the right-minus-left slack in the inequality increases from the slack at \(k=m\) by \(j(2m+j-3)\ge0\). If \(m=0\), an even number of degree-one vertices is realized by a matching. This proves the criterion. At fixed \(n\) the profile is determined by its rich-line list, because each pair of points is on exactly one line and the number of two-point lines is \(\binom n2-\sum_i\binom{d_i}{2}\). [Choudum's proof of the Erdős–Gallai theorem](https://doi.org/10.1017/S0004972700002872)

The [checker](verify-arrangements.py) verifies finite counts by an independent Havel–Hakimi enumeration and constructs selected examples using exact rational intersections.

## How many partitions satisfy the criterion

Put \(R=\sqrt n\). Independently for each integer \(j\ge3\), choose its multiplicity \(M_j\) with the geometric distribution
\[
\Pr(M_j=a)=(1-e^{-\beta j/R})e^{-a\beta j/R}.
\]
The list is finite almost surely, and a specific partition of weight \(W\) has probability \(Z_R^{-1}e^{-\beta W/R}\), where
\[
Z_R=\prod_{j\ge3}(1-e^{-\beta j/R})^{-1}.
\]
The estimates below hold uniformly when \(\beta\) is in a fixed compact subinterval of \((0,\infty)\). With \(G_R(x)=R^{-1}\sum_{j\ge3,\ j\ge Rx}M_j\), put
\[
f(x)=(e^{\beta x}-1)^{-1},
\qquad
g(x)=\int_x^\infty f(y)\,dy=-\beta^{-1}\log(1-e^{-\beta x}).
\]
Then
\[
\log Z_R=\frac{\pi^2R}{6\beta}+O(\log R),
\qquad
\mathbb E\|G_R-g\|_1=O(R^{-1/2}).
\]
For the partition function, compare the decreasing summand \(-\log(1-e^{-\beta x})\) to its integral. The omitted interval of length \(3/R\) gives \(O(\log R)\) after scaling, and termwise integration of the positive power series gives \(\pi^2/(6\beta)\).

For the second estimate, if \(x\ge3/R\), the integral comparison bounds the difference between \(\mathbb E G_R(x)\) and \(g(x)\) by \(f(x)/R\). Its integral there is \(O(\log R/R)\). The same integral bound holds on \((0,3/R)\) by the logarithmic behavior of \(g(x)\) and the constant value of \(\mathbb E G_R(x)\) on that interval. Put \(J=\max(3,\lceil Rx\rceil)\). The sum of variances satisfies
\[
\operatorname{Var}(G_R(x))\le\frac{f(J/R)(1+f(J/R))}{R^2}
                                      +\frac{f(J/R)}{\beta R}.
\]
This follows by comparison with the integral of \(f(1+f)=-f'/\beta\). Since \(f(J/R)\le R/(\beta J)\), the variance is \(O(f(x)/R)\) for \(x\ge3/R\) and \(O(1)\) below. The integral of its square root is \(O(R^{-1/2})\) because \(\sqrt f\) is integrable. Combining the expectation and variance bounds gives the estimate.

The function \(g\) is decreasing and self-inverse, and its integral is \(\rho=\pi^2/(6\beta^2)\). Indeed \(e^{-\beta g(x)}=1-e^{-\beta x}\), and integrating \(x/(e^{\beta x}-1)\) gives the integral. For \(t=k/R\),
\[
\frac{1}{n}\sum_{i\le k}d_i=\int_0^\infty\min(t,G_R(x))\,dx,
\qquad
\frac{1}{n}\sum_i\min(k,d_i)=\int_0^t G_R(x)\,dx.
\]
The integrals with \(G_R\) replaced by \(g\) agree by symmetry under exchange of the two coordinates in the region below \(g\). Their difference with \(G_R\) is therefore bounded by \(2\|G_R-g\|_1\). Each term in the maximum defining \(D\) is at most
\[
\sum_{i\le k}d_i-\sum_i\min(k,d_i)+k
\]
since \(\sum_{i\le k}\min(k,d_i)\le k^2\). Terms with \(k(k-1)\ge W\) are nonpositive. Writing \(E=\|G_R-g\|_1\) gives \(D\le2nE+\sqrt W+2\), and \(|W/n-\rho|\le E\).

Take \(C\) large enough that \(E\le C R^{-1/2}\) has probability at least \(1/2\) by Markov's inequality uniformly near \(\beta_0=\pi/\sqrt{12}\). Choose \(\beta=\beta_R\) so that \(\rho=2-4C R^{-1/2}\). For all sufficiently large \(n\), on that event \(W+L\le2n\) and \(W\ge (2-5C R^{-1/2})n\). The maximum probability of a partition in the event is at most \(Z_R^{-1}\exp(-\beta(2-5C R^{-1/2})R)\). The count is consequently at least
\[
\tfrac12 Z_R\exp\!\bigl(\beta(2-5C R^{-1/2})R\bigr).
\]
Using \(\beta_R=\beta_0+O(R^{-1/2})\), its logarithm is at least \(2\pi R/\sqrt3-O(\sqrt R)\). Distinct partitions give distinct profiles by the criterion.

For the upper bound every restricted profile has \(W\le2n\) by counting rich-line incidences point by point. The total number of all partitions into parts at least three of weight at most \(2n\) is at most \(Z_R\exp(2\beta_0R)\) with the partition function at \(\beta_0\). Its logarithm is \(2\pi R/\sqrt3+O(\log R)\). This proves the asymptotic in the restricted class.
