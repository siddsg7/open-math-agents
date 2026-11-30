# An explicit lower bound for Erdős Problem 733

Let \(F(n)\) be the number of sequences of line sizes determined by \(n\) distinct points in the real plane. A line enters the sequence when it contains at least two of the points. Then

\[
\liminf_{n\to\infty}\frac{\log F(n)}{\sqrt n}\ \ge\ \frac{\pi\sqrt{10}}{3}=3.311529\ldots.
\]

The upper bound \(\log F(n)=O(\sqrt n)\) is due to Szemerédi and Trotter. The estimate here gives an explicit lower constant by sharing points between horizontal and vertical lines. Erdős's question about the existence and value of the limit remains open in this argument. [Erdős Problem 733](https://www.erdosproblems.com/733) · [Szemerédi and Trotter's paper](https://trotter.math.gatech.edu/papers/38.pdf)

## Realizing a partition by lines in two directions

Start with a multiset of degrees at least three. Divide it into a left list \(r_1\ge\cdots\ge r_M\) and a right list \((c_j)_j\). Put \(W_L=\sum_i r_i\), \(W_R=\sum_j c_j\), and

\[
D=\max_{0\le k\le M}\left(\sum_{i=1}^k r_i-\sum_j\min(k,c_j)\right).
\]

The maximum number of edges between these two lists, with the given degrees as upper bounds and at most one edge per pair, is \(W_L-D\). To see this, use source-to-left capacities \(r_i\), left-to-right capacities 1, and right-to-sink capacities \(c_j\). If a cut keeps \(k\) left vertices on the source side, its minimum contribution at right vertex \(j\) is \(\min(k,c_j)\). At fixed \(k\), the smallest cut takes the \(k\) largest left capacities on the source side. The integral max-flow min-cut theorem gives the stated edge count.

After taking a maximum set of shared edges, attach every missing degree to a distinct new leaf on the opposite side. The total number of edges is \(W_R+D\). If this number is at most \(n\), pad to \(n\) with isolated edges. Label the used vertices on each side by consecutive nonnegative integers. Map edge \((i,j)\) to the point \((i,(n+1)^j)\). A triple on a line in any other direction would have distinct \(i\)-coordinates and distinct \(j\)-indices. Its collinearity determinant is a sum of three distinct powers of \(n+1\) with coefficients given by signed differences of \(i\)-coordinates. There are at most \(n\) used left vertices. After factoring out the smallest power, the constant term is nonzero modulo \(n+1\), because its absolute value lies between 1 and \(n-1\). Thus only horizontal and vertical lines can contribute sizes at least three. Deleting the twos from the resulting line-size sequence recovers the original multiset, so distinct multisets give distinct sequences.

## Typical partition profiles

Write \(R=\sqrt n\) and fix \(\beta>0\). For each integer \(j\ge3\), draw its multiplicity independently with

\[
\Pr(m_j=a)=(1-e^{-\beta j/R})e^{-a\beta j/R}\quad(a=0,1,\dots).
\]

There are almost surely finitely many parts, since \(\sum_{j\ge3}\Pr(m_j>0)<\infty\) for a fixed \(n\). A partition of weight \(W\) has probability \(Z_n^{-1}e^{-\beta W/R}\), where

\[
Z_n=\prod_{j\ge3}(1-e^{-\beta j/R})^{-1},\qquad
\frac{\log Z_n}{R}\longrightarrow \frac{\pi^2}{6\beta}.
\]

The limit is the Riemann integral of \(-\log(1-e^{-\beta x})\) on \((0,\infty)\). For this and the following Riemann sums, the endpoints are controlled by the respective integrable logarithmic or bounded behavior near zero and exponential tails. Expanding the integrand into its nonnegative power series gives the value of the integral. The same calculation for the mean weight gives

\[
\frac{\mathbb E W}{n}\longrightarrow \rho=\int_0^\infty\frac{x\,dx}{e^{\beta x}-1}=\frac{\pi^2}{6\beta^2}.
\]

For \(x>0\) let \(G_n(x)=R^{-1}\#\{\text{parts}\ge xR\}\). The expectation tends to

\[
g(x)=\int_x^\infty\frac{dy}{e^{\beta y}-1}=-\frac1\beta\log(1-e^{-\beta x}).
\]

For fixed \(x>0\), the geometric variances sum to \(O_{\beta,x}(R)\) over \(j\ge xR\), so \(G_n(x)\to g(x)\) in probability. Also \(\int_0^\infty G_n=W/n\) and \(\int_0^\infty g=\rho\). The bounded random variables \(\min(G_n(x),g(x))\) have expectations tending to \(g(x)\), with integrable majorant \(g\). Integrating and using the identity \(|u-v|=u+v-2\min(u,v)\) gives

\[
\mathbb E\big\|G_n-g\big\|_1\longrightarrow0.
\]

In particular \(W/n\to\rho\) in probability.

Write the full partition in decreasing order \((\lambda_i)_i\) and extend it by zeros. For \(t=k/R\), the sum of the \(k\) largest parts divided by \(n\) is \(\int_0^\infty\min(t,G_n(x))\,dx\), whereas \(n^{-1}\sum_i\min(k,\lambda_i)=\int_0^t G_n(x)\,dx\). The decreasing function \(g\) is an involution on \((0,\infty)\). Integrating the region under its graph in the two coordinate directions gives \(\int_0^\infty\min(t,g(x))\,dx=\int_0^t g(x)\,dx\). Thus uniformly over every \(k\),

\[
\left|\sum_{i\le k}\lambda_i-\sum_i\min(k,\lambda_i)\right|\le 2n\|G_n-g\|_1.
\]

## Choosing which degrees go on each side

Put the parts at least \(hR\) on the left, for a fixed \(h>0\), and put the smaller parts on the right. Then \(M/R\to g(h)\) in probability, and

\[
\frac{W_L}{n}=hG_n(h)+\int_h^\infty G_n(x)\,dx\ \longrightarrow\ h g(h)+\int_h^\infty g(x)\,dx
=\frac{1}{\beta^2}\int_{\beta h}^\infty\frac{y\,dy}{e^y-1}.
\]

For \(k\le M\), the largest \(k\) parts lie on the left. Removing the left parts from the sum of all capped degrees costs at most \(kM\le M^2\). Hence \(D/n\le 2\|G_n-g\|_1+(M/R)^2\). In probability the resulting upper bound on the required fraction of points tends to

\[
\rho-\frac{1}{\beta^2}\int_{u}^\infty\frac{y\,dy}{e^y-1}+\frac{v^2}{\beta^2},\qquad u=\beta h,\quad v=-\log(1-e^{-u}).
\]

At \(u=2\log\varphi\) for \(\varphi=(1+\sqrt5)/2\), one has \(v=\log\varphi\) and \(\int_u^\infty y/(e^y-1)\,dy=\pi^2/15+v^2\). Indeed, integration by parts gives the tail as \(uv+\operatorname{Li}_2(e^{-u})\), where \(\operatorname{Li}_2(z)=\sum_{j\ge1}z^j/j^2\). To evaluate it, let \(x=\varphi^{-1}\), so \(x^2=1-x=x/(1+x)\). Write \(A=\operatorname{Li}_2(x)\) and \(B=\operatorname{Li}_2(x^2)\). The reflection identity gives \(A+B=\pi^2/6-2v^2\). The even terms give \(A+\operatorname{Li}_2(-x)=B/2\). Finally \(B=-\operatorname{Li}_2(-x)-v^2/2\). The reflection and last identities follow by differentiating \(\operatorname{Li}_2(t)+\operatorname{Li}_2(1-t)+\log t\log(1-t)\) and \(\operatorname{Li}_2(t/(1+t))+\operatorname{Li}_2(-t)+\tfrac12\log^2(1+t)\), respectively, and taking \(t\downarrow0\). Solving gives \(B=\pi^2/15-v^2\). The upper bound on the required fraction of points therefore tends to \(3\rho/5\).

## Counting the resulting sequences

Fix any \(0<\rho<5/3\), choose \(\beta=\pi/\sqrt{6\rho}\), and fix \(\varepsilon>0\). The event \(W\ge(\rho-\varepsilon)n\) and \(W_R+D\le n\) has probability tending to one. Each of its partitions has probability at most \(Z_n^{-1}e^{-\beta(\rho-\varepsilon)R}\), so their number is at least \((1-o(1))Z_n e^{\beta(\rho-\varepsilon)R}\). Each produces a distinct line-size sequence. Consequently

\[
\liminf_{n\to\infty}\frac{\log F(n)}{\sqrt n}
\ge \frac{\pi^2}{6\beta}+\beta(\rho-\varepsilon).
\]

First let \(\varepsilon\downarrow0\), then let \(\rho\uparrow5/3\). The right side tends to \(\pi\sqrt{10}/3\).
