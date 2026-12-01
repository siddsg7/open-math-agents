# Six points with exactly five distinct circumradii

For Erdős Problem 831 the threshold satisfies \(4\le h(6)le5\). The upper bound uses six points on a rectangular hyperbola in general position. The lower bound follows from [\(h(5)=4\)](README.md). [Erdős Problem 831](https://www.erdosproblems.com/831)

## The coordinates and their radii

For a real \(u\ne0\), put
\[
P(u)=\frac1{\sqrt2}(u,u^{-1}).
\]
A line meets this hyperbola in at most two points. If four distinct parameter values give points on a circle, their product is one. Indeed, substituting \(P(u)\) into a circle equation and multiplying by \(2u^2\) gives a monic quartic with constant term one.

For any three distinct nonzero parameters \(u_1,u_2,u_3\), write \(t_i=\log|u_i|\). The triangle has squared circumradius
\[
\prod_{1\le i<j\le3}\cosh(t_i+t_j).
\tag{1}
\]
To check this, the squared distance for a pair is \((u_i-u_j)^2(1+1/(u_i^2u_j^2))/2\). The absolute determinant of the two side vectors from the first point is \(\bigl|\prod_{i<j}(u_i-u_j)/(2u_1u_2u_3)\bigr|\). Substitute into the side-product formula for squared circumradius, then use \((1+e^{-2y})/2=e^{-y}\cosh y\).

Take the six parameters
\[
\{1,-1,e^{-A},-e^{-A},e^B,-e^B\}
\]
with \(B<A<2B\), chosen below. Their three logarithmic magnitudes are \(0,-A,B\). No four parameter values have product one. Two complete sign pairs give a product of magnitude \(e^{2(t_i+t_j)}\), whose exponent is nonzero. One complete pair and a representative from each other pair give magnitude \(e^{2t_i+t_j+t_k}\), whose exponent is one of \(B-A,B-2A,2B-A\), all nonzero. Every four-subset is of one of these types. This establishes general position.

Write \(U=\cosh^2 A\), \(V=\cosh^2 B\), and \(W=\cosh^2(A-B)\). By (1), the eight triangles choosing one point from each pair have squared circumradius \(\sqrt{UVW}\). The other squared circumradii belong to the list
\[
U,\quad V,\quad (2U-1)U,\quad (2U-1)W,\quad (2V-1)V,\quad (2V-1)W.
\tag{2}
\]
We choose parameters so that
\[
U=(2V-1)W,\qquad (2U-1)W=(2V-1)V.
\tag{3}
\]

## A real root giving the two equalities

Let \(s\) be a real root in \((33/10,17/5)\) of
\[
g(s)=s^5-s^4-6s^3-6s^2-s-1.
\]
Such a root exists because \(g(33/10)=-1250017/100000\) and \(g(17/5)=34802/3125\). Set
\[
x=\frac{s^4+s^3-s+1}{2s^2+s-1},\qquad
V=\frac{s+1}{2},\qquad U=\frac{x+1}{2},\qquad W_0=\frac{x+1}{2s}.
\]
The identities
\[
x(x+1)=s^2(s+1),\qquad (U+V+W_0-1)^2=4UVW_0
\tag{4}
\]
follow by substitution. For the first, \(x(x+1)-s^2(s+1)=s^2(s-1)g(s)/((s+1)^2(2s-1)^2)\). For the second, clearing denominators gives
\[
(s(x+s)+x+1)^2-2s(x+1)^2(s+1)=0.
\]
Its remainder modulo \(x(x+1)-s^2(s+1)\), as a polynomial in \(x\), is \((s-1)(-s^4-s^3+(2s^2+s-1)x+s-1)\), which vanishes at the stated \(x\).

Here \(s<x<2s^2-1\), by comparing their values under the strictly increasing map \(y\mapsto y(y+1)\) for positive \(y\). Thus \(A=\tfrac12\operatorname{arcosh}x\) and \(B=\tfrac12\operatorname{arcosh}s\) satisfy \(B<A<2B\), with the prescribed \(U,V\). The two possible roots for \(W_0\) in the second equation of (4) are \((\sqrt{UV}\pm\sqrt{(U-1)(V-1)})^2\). Their midpoint is \((xs+1)/2\), and \(W_0=(x+1)/(2s)\) is below it. Hence \(W_0=\cosh^2(A-B)=W\). The definitions and the first equation of (4) now give (3).

Using (3), the entries in (2) are the four numbers \(V,U,sV,xU\). In fact
\[
V<\sqrt{UVW}<U<sV<xU.
\]
The first inequality uses \(U>V\) and \(W\ge1\). The second uses \(V<s\) and \(U=sW\). The third uses \(sV=xW\ge x>U\), and the last uses \(U=sW>W\). Thus the six points determine exactly five circumradii.
