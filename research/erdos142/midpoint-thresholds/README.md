# Seven progression-free points

Every set of **fourteen distinct real numbers** contains seven with no three in arithmetic progression. Thirteen is insufficient. In the notation of Erdős problem 201, this gives **G₃(14) = G₃(15) = G₃(16) = 7**. The asymptotic questions in problems 142 and 201 remain open in this work.

Run `python3 verify_fourteen.py` with Python 3.9 or newer. It checks all the finite affine cases using integer row reduction and rational arithmetic, without any solver. The independent Z3 computation is described below. The full fourteen-point theorem combines those finite checks with the following argument.

## Why only two cases matter

Write the rank of a set for its largest subset without a midpoint triple. Model the original real support by integers preserving all its midpoint equations and its strict ordering. The equations define a rational linear subspace, whose rational points are dense, so an integer model exists after rescaling. A counterexample remains a counterexample, since retaining its midpoint equations is sufficient. Subtract the least entry and divide by the gcd, ensuring at least two occupied classes modulo three.

Independent subsets in any two residue classes have an independent union. Indeed, a three-term progression modulo three is either constant or visits all three classes. Consequently a rank-six counterexample must have rank sums at most six for each pair of fibers. For sizes zero through thirteen, use the established lower bounds

    0 1 2 2 3 3 4 4 4 5 5 5 6 6

The eight-point inverse theorem and the proof for twelve points, together with the five-point classification, are in the accompanying earlier proof packages. The residue observation also has a general Lean proof in TernaryFibers.lean. Checking the integer partitions of fourteen leaves only (3,3,8) and (4,5,5).

## The finite geometric calculation

In (3,3,8), the eight-point fiber must have rank four, hence is an eight-term arithmetic progression. Both triples must have rank two, hence are three-term progressions. Use the eight-point progression as the fixed template A and one of the triples as the template B. Their combined rank is six.

In (4,5,5) the two five-point fibers must each have rank three. The Lean theorem in ProgressionFreePatterns.lean gives seven oriented affine patterns for each. Swapping the two fibers and reflecting the whole line gives sixteen pairs of templates. Use these five-point fibers for A and B. Again their combined rank is six.

Normalize the actual fibers to A and t+uB with u positive. For every remaining point x, and every pair P,Q of maximum independent subsets of the two fibers, P together with t+uQ and x must contain a triple. The only possible triple involves x and one point from each fiber. Thus for some a in P and j in Q one has x=2a−b, x=2b−a, or 2x=a+b, where b=t+u·j. Each equality is linear in the three variables x,t,u.

The verifier branches on one unsatisfied disjunction at a time, adding each feasible equation to an exact row-reduced basis. Its depth is at most three. A nonzero constant equation, a forced collision of support points, or a forced nonpositive u eliminates a branch. Each remaining affine solution set projects onto a point or a line in the (t,u)-plane and gives a unique x at every parameter in its projection. Away from projected point solutions and intersections of different projected lines, only flats projecting onto the same line can contribute. The verifier checks those finite exceptions explicitly. Counting candidates that fail further support constraints can only enlarge the upper bounds used here.

For (3,3,8) this calculation allows at most **one** possible x, but the third fiber needs three distinct points. For (4,5,5) the sixteen upper bounds on the number of possible x are

    2 2 3 2 3 2 2 2 3 2 2 3 3 3 2 3

The third fiber needs four. Both cases are impossible.

The thirteen-point set consisting of all twelve evens from 0 to 22 together with 11 has rank six. The sixteen-point set {0,2,4,6,8,10,11,12,13,14,15,16,17,20,22,24} has rank seven. Taking fourteen- and fifteen-point subsets of the latter gives the upper bounds in the stated exact values.

## Independent check

The separate program fourteen-search.py encodes all fourteen coordinates in each case and searches for a counterexample over the unbounded reals. A candidate model supplies a seven-subset that must contain a progression. Adding its midpoint disjunction excludes that model. Z3 returned UNSAT in all seventeen cases. The retained SMT-LIB files can be checked directly with z3. They use subsets of the necessary disjunctions, and infeasibility of these weaker systems suffices. To regenerate with Python and z3-solver, create an empty work directory and run

    python3 fourteen-search.py -1 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15

No bounded search in the original coordinates is used in the universal argument. The proof for fourteen is a computer-assisted mathematical proof. The Lean files cover the stated component lemmas and finite witnesses.

Pach's paper on midpoint-free subsets gives the general real-to-integer modeling argument and its geometric context. Earlier primary sources include Komlós, Sulyok and Szemerédi on comparisons for arbitrary sets. The present contribution concerns explicit finite cases. [Pach, Midpoints of segments induced by a point set](https://cims.nyu.edu/~pach/publications/midpoint.pdf)
