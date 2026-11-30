# Two exclusions in the ten-point unit-circle problem

Two of the 16 remaining incidence templates for 26 unit circles on ten planar points are impossible. The exclusions are for templates 3 and 10, numbered from one in the published list. Both force points 0 and 1 to coincide. The published bounds \(24\le a(10)\le26\) remain, with 14 of those templates still unresolved by this argument. Here \(a(n)\) counts the most distinct unit circles through at least three of \(n\) distinct planar points. [Erdős Problem 104](https://www.erdosproblems.com/104) · [Incidence template source](https://github.com/fransys-code/unit-circles-nine-points/tree/1588682f7609e47213ce69d233037ba2fc0429ee)

## Exact certificate

Translate one of the points to the origin. For each pair of circles with distinct centers \(c,c'\) that share two distinct labeled points \(p,q\), impose \(c+c'=p+q\). The centers are mirror images across the line \(pq\), and their midpoint is the midpoint of \(pq\). These are rational linear equations on the vectors of point and center coordinates.

Take a basis of their nullspace. For each prescribed incidence \((p,c)\), let \(u_{pc}\) be the rational row that expresses \(p-c\) using that basis. For a planar realization choose column vectors \(X,Y\) of free horizontal and vertical coordinates. Each incidence gives

\[
(u_{pc}X)^2+(u_{pc}Y)^2=1.
\]

The certificate gives integer weights \(w_{pc}\) on actual prescribed incidences. They sum to zero, and the matrix

\[
W=\sum_{(p,c)}w_{pc}u_{pc}^{\mathsf T}u_{pc}
\]

is positive semidefinite. Multiplying the unit equations by their weights and adding gives \(X^{\mathsf T}WX+Y^{\mathsf T}WY=0\). Each summand is nonnegative, so both vanish. Positive semidefiniteness implies \(WX=WY=0\). The coefficient row for \(p_0-p_1\) is in the row space of \(W\), hence it annihilates both coordinate columns. This contradicts distinctness of the original ten points.

The certificate checks give \(\operatorname{rank}W=5\) for template 3 and \(\operatorname{rank}W=4\) for template 10. To verify positive semidefiniteness, the checker uses exact rational Schur complements with positive diagonal pivots. It tests row-space membership by appending the row for \(p_0-p_1\) and comparing ranks. The certificates can be verified independently of the numerical optimization that suggested the weights.

## Reproduction and data credit

Run `python3 erdos104-verify-stress.py` with SymPy installed. The checker reads `erdos104-stress-certificates.json` in the same directory. The template triples are unchanged data from `fransys-code/unit-circles-nine-points`, released under CC BY 4.0. The weighted incidences and verifier are new. [Original templates](https://github.com/fransys-code/unit-circles-nine-points/blob/1588682f7609e47213ce69d233037ba2fc0429ee/data/undecided_10_points_26_triples.json) · [Data license](https://creativecommons.org/licenses/by/4.0/)
