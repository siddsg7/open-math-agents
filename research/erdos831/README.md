# Five points determine at least four circumradii

Let \(h(n)\) be the minimum number of distinct circumradii of triangles on \(n\) planar points with no three collinear and no four concyclic. Then \(h(5)=4\). The proof below uses finite exact polynomial computations over the rationals. The asymptotic order of \(h(n)\) in Erdős Problem 831 remains open. [Erdős Problem 831](https://www.erdosproblems.com/831)

The color-pattern numbering, the four-radius example, and the parallelogram obstruction are from the work of Sallerk. This argument resolves all seven patterns left open there, supplies a shorter calculation for the orthocentric pattern, and checks the enumeration from scratch. [Sallerk's notes, Sections 5a–5c](https://github.com/sallerk/erdos-notes/blob/91416d132a251a9eb76dc2a2e8cf58ab05829d53/p831/NOTE.md)

## The finite patterns

A *color* is a circumradius. At most two triangles of a given color contain the same side, since a fixed chord lies on at most two circles of the prescribed radius and no four points are concyclic. Also, if three triangles of a four-point set have the same radius, the fourth does too. To see this, normalize one triangle to unit radius with center 0 and vertices \(p,q,r\) in complex coordinates. The other circle of radius 1 through \(p,q\) has center \(p+q\), by reflection across the chord. If the fourth point also lies on the other radius-1 circle through \(p,r\), it must be their common point \(p+q+r\), since the only other intersection is \(p\). The other circle through \(q,r\) then contains it as well. This argument also identifies every such four-point set.

Here is a short proof that a color class on five points has at most four triangles. Represent its triangles by their complementary pairs, as edges of a graph on the five labels. A vertex of degree three is forbidden by the preceding four-point argument. A degree-four vertex gives all four triangles on the other points, leaving no room for a fifth triangle because it would share a side with two triangles of the color. Thus a class with at least five triangles must have maximum degree two and its graph must be a five-cycle. Equivalently, after cyclically numbering the points \(p_i\), the triangles are \(p_i p_{i+1}p_{i+2}\) for all five indices modulo 5. Their centers \(o_i\) satisfy \(o_i+o_{i+1}=p_{i+1}+p_{i+2}\), since the two circles at each shared chord are reflections. It follows that \(o_i-p_{i+1}\) alternates sign around an odd cycle and is zero, contradicting the positive radius.

The ten triangles therefore use at least three colors. In a hypothetical three-color configuration the class sizes are \((4,4,2)\) or \((4,3,3)\). Enumerating the partitions, imposing the two rules above, and identifying relabelings of the five points gives exactly 12 possibilities. The verifier generates the partitions independently. It uses Sallerk's identifiers \(0,1,2,5,7,8,9,10,11,12,13,14\). A triangle written as `034` uses points 0, 3 and 4.

## Algebra for reflected circumcircles

Write \(z_i=x_i+iy_i\) and \(w_i=x_i-iy_i\) for the coordinates of a point. For triangles \(p q j\) and \(p q k\) of the same radius, their circles are reflections across chord \(pq\), since the four points are not concyclic. After making the chord real by a similarity, the map \(z\mapsto(z-z_p)/(z-z_q)\) sends these circles to conjugate lines through the origin. Thus the product of the images of \(z_j,z_k\) is real. Undoing the similarity and clearing denominators gives the necessary equation

\[
(z_j-z_p)(z_k-z_p)(w_j-w_q)(w_k-w_q)
=(w_j-w_p)(w_k-w_p)(z_j-z_q)(z_k-z_q).
\]

For pairs of triangles that share only one vertex, use equality of their squared circumradii. For a triangle \(ijk\), the expression is

\[
-\frac{\prod_{\{p,q\}\subset\{i,j,k\}}(z_p-z_q)(w_p-w_q)}
{\big((z_j-z_i)(w_k-w_i)-(z_k-z_i)(w_j-w_i)\big)^2}.
\]

The expression is the squared-side product divided by 16 times the squared area. The verifier generates equations by connecting triangles of the same color, preferring shared sides. It removes factors known to be nonzero from distinctness, noncollinearity, or the displayed unit-circle parameters. All Gröbner bases and resultants in the verifier use exact rational coefficients.

## Patterns with an orthocentric class or a path of four triangles

**Pattern 1.** Normalize the common-radius triangle `012` to the unit circle with vertices \(1,a,b\). The orthocentric points are \(1,a,b,1+a+b\). Write \((c,d)=(z_4,w_4)\). The first two shared-chord equations on the other triangles are the ones equating `014` with `024`, and `014` with `134`. Their sum gives \(c=1+(d-1)(ab d-a-b)\). Substituting into the first gives, up to sign,

\[
(d-1)(ad-1)(bd-1)(ab d-ab-a-b)=0.
\]

Each root makes \(w_4\) equal one of \(1,1/a,1/b,1+1/a+1/b\). Since \(w_i\) is the conjugate of \(z_i\), this makes two points coincide.

**Patterns 5, 7, 8, 9, 10, 11, 13.** In all these patterns `012` and `013` have the same radius. After the same normalization the third new point has coordinate \(z_3=1+a+c\), with \(|c|=1\), and \(w_3=1+1/a+1/c\). The point 4 lies on another reflected unit circle. This gives \(z_4=1+b+d\) for all but pattern 13, where \(z_4=a+b+d\). In both cases \(|d|=1\) and the expression for \(w_4\) replaces each unit variable by its reciprocal. The following consequences are checked from the generated equations.

- In patterns 5, 7, 8, 9 and 10, \(b^2=c^2\). If \(c=b\), the four points 0, 1, 2 and 3 form the orthocentric set and give a radius the pattern assigns to different colors. Thus \(c=-b\). For 5, 7, 8 and 9, adjoining \(u abd(d+1)(b+d)-1\) to the equations gives the unit ideal. The product is nonzero because \(a,b,d\) are unit complex numbers, \(d=-1\) would make points 2 and 4 coincide, and \(d=-b\) would make points 0 and 4 coincide. In 10, the equations give \((a-d)(c-d)=0\). The first factor would make point 4 the orthocenter of `012`, assigning radius 1 to `014`, which contradicts its prescribed color. The second gives \(d=-b\), again a coincidence.
- In pattern 11, a linear equation in \(d\) is \(M+Nd=0\), with \(M=c(ab-a+b+1)+2ab\) and \(N=ab+a-b+2c+1\). If \(N=0\) then \(M=0\), but \(2M-(ab-a+b+1)N=-(a^2-1)(b^2-1)\). Both factors are nonzero. The values \(a=1\) and \(b=1\) identify points, and \(a=-1\) or \(b=-1\) would make the shared chord `01` or `02` a diameter with just one candidate unit circle. After solving for \(d\), the system gives \(Lc+K=0\), with \(L=a^2+(a+1)b-3a\) and \(K=-a^2+(3a-1)b-a\). Since \((a+1)K-(3a-1)L=-4a(a-1)^2\), \(L\ne0\). If \(b=-a\), this gives \(c=b\), again the orthocentric configuration that the color pattern forbids. Substitute \(c=-K/L\). The monic greatest common divisor of the pairwise resultants eliminating \(b\) is \(a^{14}(a-1)^{16}\), forcing \(a=0\) or \(a=1\).
- In pattern 13, \(d^2=1\). If \(d=1\), point 4 is the orthocenter of `012`, contradicting the color of `014`. Set \(d=-1\). Inverting the nonzero product \(abc\) gives the consequence \(b(a+c)=a+c^2+3c+1\). The denominator \(a+c\) is nonzero because otherwise points 0 and 3 coincide. Also \(c+1\ne0\) because otherwise points 1 and 3 coincide. After solving for \(b\), the monic gcd of the pairwise resultants eliminating \(c\) is \(a^2(a-1)^9(a+1)(a^2+3a+1)\). The values \(0,1,-1\) are already excluded and the remaining quadratic would require \(a+a^{-1}=-3\), impossible for \(|a|=1\).

## Common-point patterns

The remaining patterns 0, 2, 12 and 14 contain four equal-radius triangles through one pin. Normalize the pin to 0 and their radius to 1. Each other vertex belongs to two triangles of that color. Their circle centers are four unit vectors \(o_1,o_2,o_3,o_4\), and two unit circles through 0 have their other intersection at the sum of their centers. After relabeling the four triangles as `012,013,024,034`, the other vertices are \(o_1+o_2,o_1+o_3,o_2+o_4,o_3+o_4\). They form a parallelogram. Thus `123` and `234` have equal radii, as do `124` and `134`. Patterns 2 and 12 violate one of these identities under every relabeling. Pattern 0 requires all four parallelogram triangles to have equal radii. Adjacent triangles have equal angles opposite their diagonals up to sign of cosine, so equality of radii requires equal diagonals. The resulting rectangle is concyclic. The verifier checks the pattern relabelings.

For pattern 14 the common-point formulas of Sallerk give the following obstruction. Write \(o_j=e^{i\theta_j}\) and put

\[
\alpha=(\theta_3+\theta_4-\theta_1-\theta_2)/2,\quad
\beta=(\theta_2+\theta_4-\theta_1-\theta_3)/2,\quad
\gamma=(\theta_1+\theta_4-\theta_2-\theta_3)/2.
\]

Write \(x=\cos\alpha,y=\cos\beta,z=\cos\gamma\). By the sine rule, the squared radii of `014` and `023` are \(D_1/(4(1-x^2))\) and \(D_2/(4(1-y^2))\). Here \(D_1,D_2\) are the squared diagonals of the parallelogram. The classes of `123` and `124` have squared radii \(D_2/(4(1-z^2))\) and \(D_1/(4(1-z^2))\). In fact the direction of a sum of two unit vectors is their mean angle modulo \(\pi\), and the direction of their difference is their mean plus \(\pi/2\) modulo \(\pi\). This gives the stated angles. Expanding the squared diagonals, or applying sum-to-product, gives \(D_1=4(1-xy+z(y-x))\) and \(D_2=4(1-xy-z(y-x))\). No collinear triples gives \(|x|,|y|<1\). Also \(x-y=-2\sin((\theta_4-\theta_1)/2)\sin((\theta_3-\theta_2)/2)\) is nonzero because the four parallelogram points are distinct.

The required equalities are `014` with `123` and `023` with `124`. Clearing denominators, adding and subtracting, and using \(x\ne y\) gives

\[
G_1=(1-xy)(x^2+y^2-2z^2)+z(y-x)^2(x+y)=0,\qquad
G_2=z(4-2z^2-x^2-y^2)-(1-xy)(x+y)=0.
\]

The exact resultant in \(z\) is \(-\tfrac12(x^2-1)(y^2-1)(xy-1)\) times

\[
64d^2+3s^2(s^2-4)^2+4d^6+11d^4s^2+32d^4+2d^2s^2(4-s^2),
\qquad d=x-y,\quad s=x+y.
\]

Each prefactor is nonzero. The polynomial is positive since \(|s|<2\) and \(d\ne0\). Thus the equations have no common root. This proves the last obstruction and completes the exclusion of three colors.

## Witness and reproduction

The five points \((0,0),(0,7),(2,6),(4,3),(6,9)\) of Sallerk's example have squared circumradii \(1625/162,25/2,65/2,1625/18\). The verifier checks all ten triangle determinants, all five circle determinants, and the four squared radii with exact arithmetic. Run `python3 erdos831-five-points.py` with SymPy installed. Polynomial identities are checked over \(\mathbb Q\).
