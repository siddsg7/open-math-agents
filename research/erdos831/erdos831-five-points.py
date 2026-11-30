#!/usr/bin/env python3
"""Characteristic-zero verification of the five-point case of Erdős 831.

Run with Python 3 and SymPy. Every polynomial calculation uses QQ.
"""

from fractions import Fraction
from itertools import combinations, permutations

import sympy as sp


A, B, C, D, U = sp.symbols('a b c d u')
PARAMETERS = A, B, C, D
POINTS = range(5)
TRIANGLES = tuple(combinations(POINTS, 3))
PAIRS = tuple(combinations(POINTS, 2))
QUADS = tuple(combinations(POINTS, 4))
PATTERNS = {
    0: '0010120211', 1: '0010120212', 2: '0011001122',
    5: '0011011202', 7: '0011021202', 8: '0011021210',
    9: '0011021212', 10: '0011021220', 11: '0011022201',
    12: '0011122002', 13: '0011122010', 14: '0011221220',
}


def relabel(colors, permutation):
    relabeled = [colors[TRIANGLES.index(tuple(sorted(permutation[i] for i in tri)))]
                 for tri in TRIANGLES]
    ordered_colors = list(dict.fromkeys(relabeled))
    return ''.join(str(ordered_colors.index(color)) for color in relabeled)


def classify():
    sizes = range(2, 5)
    classes = set()
    for size in sizes:
        for triangles in combinations(TRIANGLES, size):
            if any(sum(set(pair) <= set(triangle) for triangle in triangles) > 2
                   for pair in PAIRS):
                continue
            if any(sum(set(triangle) <= set(quad) for triangle in triangles) == 3
                   for quad in QUADS):
                continue
            classes.add(frozenset(triangles))
    canonical = set()
    for first in classes:
        if TRIANGLES[0] not in first:
            continue
        rest = set(TRIANGLES) - first
        anchor = min(rest)
        for second in classes:
            if anchor in second and second <= rest and frozenset(rest-second) in classes:
                colors = [0 if tri in first else 1 if tri in second else 2 for tri in TRIANGLES]
                canonical.add(min(relabel(colors, p) for p in permutations(POINTS)))
    assert canonical == set(PATTERNS.values())
    print('Twelve admissible color patterns up to relabeling.')


def numerator(expression, variables):
    return sp.Poly(sp.cancel(expression).as_numer_denom()[0], *variables, domain=sp.QQ).monic()


def factors(polynomial):
    return {factor.monic() for factor, _ in polynomial.factor_list()[1]}


def strip(polynomial, nonzero):
    if polynomial.is_zero:
        return None
    return sp.prod(
        factor.monic().as_expr()**power for factor, power in polynomial.factor_list()[1]
        if factor.monic() not in nonzero)


def coordinates(case):
    if case == 1:
        return (1, A, B, 1+A+B, C), (1, 1/A, 1/B, 1+1/A+1/B, D)
    offset = (A+B, 1/A+1/B) if case == 13 else (1+B, 1+1/B)
    return (1, A, B, 1+A+C, offset[0]+D), (1, 1/A, 1/B, 1+1/A+1/C, offset[1]+1/D)


def determinant(triangle, z, w):
    i, j, k = triangle
    return (z[j]-z[i])*(w[k]-w[i]) - (z[k]-z[i])*(w[j]-w[i])


def squared_radius(triangle, z, w):
    squared_sides = [(z[j]-z[i])*(w[j]-w[i]) for i,j in combinations(triangle, 2)]
    return -sp.prod(squared_sides) / determinant(triangle,z,w)**2


def equal_radius(first, second, z, w):
    common = set(first) & set(second)
    if len(common) != 2:
        return squared_radius(first,z,w) - squared_radius(second,z,w)
    p, q = sorted(common)
    j, = set(first)-common
    k, = set(second)-common
    return ((z[j]-z[p])*(z[k]-z[p])*(w[j]-w[q])*(w[k]-w[q])
            - (w[j]-w[p])*(w[k]-w[p])*(z[j]-z[q])*(z[k]-z[q]))


def nondegeneracy(z, w, variables, unit_parameters):
    nonzero = {numerator(v,variables) for v in unit_parameters}
    geometry = [(v[i]-v[j]) for i,j in PAIRS for v in (z,w)]
    geometry.extend(determinant(tri,z,w) for tri in TRIANGLES)
    for expression in geometry:
        value = numerator(expression,variables)
        if value.is_zero:
            return None
        nonzero.update(factors(value))
    return nonzero


def geometric_equations(case):
    z,w = coordinates(case)
    units = (A,B) if case == 1 else PARAMETERS
    nonzero = nondegeneracy(z,w,PARAMETERS,units)
    assert nonzero is not None
    equations = []
    for color in '012':
        triangles = [tri for tri, label in zip(TRIANGLES,PATTERNS[case]) if label == color]
        components = {tri:{tri} for tri in triangles}
        edges = sorted(combinations(triangles,2), key=lambda pair:-len(set(pair[0])&set(pair[1])))
        for first,second in edges:
            if components[first] == components[second]:
                continue
            value = numerator(equal_radius(first,second,z,w),PARAMETERS)
            equation = strip(value,nonzero)
            if equation is not None:
                equations.append(equation)
            union = components[first] | components[second]
            for tri in union:
                components[tri] = union
    return equations


def after_substitution(equations, case, substitution):
    z,w = coordinates(case)
    z,w = [tuple(sp.sympify(x).subs(substitution, simultaneous=True) for x in coord)
           for coord in (z,w)]
    variables = tuple(v for v in PARAMETERS if v not in substitution)
    nonzero = nondegeneracy(z,w,variables,variables)
    if nonzero is None:
        return variables,None
    required_nonzero = (A-1, A+1, B-1, A-B) if case == 13 else (A-1, A+1, B-1, B+1, A-B)
    for v in required_nonzero:
        nonzero.update(factors(numerator(v.subs(substitution, simultaneous=True),variables)))
    for expression in substitution.values():
        num,den = sp.sympify(expression).as_numer_denom()
        for factor in (num,den):
            nonzero.update(factors(numerator(factor,variables)))
    reduced = [strip(numerator(eq.subs(substitution, simultaneous=True),variables),nonzero)
               for eq in equations]
    return variables,[eq for eq in reduced if eq is not None]


def proves(equations, variables, consequence):
    target = numerator(consequence,variables).as_expr()
    if target in [numerator(eq,variables).as_expr() for eq in equations]:
        return True
    basis = sp.groebner(equations,*variables,domain=sp.QQ,order='grevlex')
    return basis.reduce(consequence)[1] == 0


def eliminate(variables, equations, substitution, known_nonzero, eliminated):
    remaining = tuple(v for v in variables if v not in substitution)
    nonzero = factors(numerator(known_nonzero,remaining))
    polynomials = [strip(numerator(eq.subs(substitution, simultaneous=True),remaining),nonzero)
                   for eq in equations]
    polynomials = [eq for eq in polynomials if eq is not None]
    surviving, = set(remaining)-{eliminated}
    resultants = [sp.resultant(f,g,eliminated) for f,g in combinations(polynomials,2)]
    return sp.Poly(sp.gcd_list(resultants,surviving),surviving,domain=sp.QQ).monic().as_expr()


def verify_orthocentric():
    f,g,*_ = geometric_equations(1)
    c_value = 1+(D-1)*(A*B*D-A-B)
    assert sp.expand(f+g-2*(c_value-C)) == 0
    collision = (D-1)*(A*D-1)*(B*D-1)*(A*B*D-A*B-A-B)
    assert sp.expand(f.subs(C,c_value)+collision) == 0
    print('Pattern 1 forces two points to coincide.')


def verify_path_cases():
    for case in (5,7,8,9,10):
        equations = geometric_equations(case)
        assert proves(equations,PARAMETERS,B**2-C**2)
        substitution = {C:-B}
        if case == 10:
            assert proves(equations,PARAMETERS,(A-D)*(C-D))
            substitution[D] = -B
        variables,reduced = after_substitution(equations,case,substitution)
        if case == 10:
            assert reduced is None
        else:
            # d=-1 makes z4=z2; d=-b makes z4=z0.
            one = sp.groebner(reduced+[U*A*B*D*(D+1)*(B+D)-1],U,*variables,
                              order='grevlex',domain=sp.QQ)
            assert list(one) == [1]
        print(f'Pattern {case} is excluded over characteristic zero.')


def verify_case_11():
    equations = geometric_equations(11)
    m = C*(A*B-A+B+1)+2*A*B
    n = A*B+A-B+2*C+1
    assert proves(equations,PARAMETERS,m+n*D)
    assert sp.expand(2*m-(A*B-A+B+1)*n+(A**2-1)*(B**2-1)) == 0
    variables,reduced = after_substitution(equations,11,{D:-m/n})
    coefficient = A**2+(A+1)*B-3*A
    constant = -A**2+(3*A-1)*B-A
    assert proves(reduced,variables,coefficient*C+constant)
    assert sp.expand((A+1)*constant-(3*A-1)*coefficient+4*A*(A-1)**2) == 0
    c_value = -constant/coefficient
    assert sp.cancel(c_value.subs(B,-A)+A) == 0
    gcd = eliminate(variables,reduced,{C:c_value},(A-1)*(A+1)*(A-B)*(A+B)*(B-1),B)
    assert sp.expand(gcd-A**14*(A-1)**16) == 0
    print('Pattern 11 forces a=0 or a=1.')


def verify_case_13():
    equations = geometric_equations(13)
    assert proves(equations,PARAMETERS,D**2-1)
    variables,reduced = after_substitution(equations,13,{D:-1})
    assert proves(reduced+[U*A*B*C-1],(U,)+variables,B*(A+C)-A-C**2-3*C-1)
    gcd = eliminate(variables,reduced,{B:(A+C**2+3*C+1)/(A+C)},C+1,C)
    assert sp.expand(gcd-A**2*(A-1)**9*(A+1)*(A**2+3*A+1)) == 0
    print('Pattern 13 forces a forbidden unit-circle value.')


def verify_common_point():
    # In this normalized labeling, the common-point class is color 0.
    # Congruent triangle pairs from the parallelogram must retain their colors.
    cycle = {TRIANGLES.index(tri) for tri in ((0,1,2),(0,1,3),(0,2,4),(0,3,4))}
    paired = tuple(tuple(TRIANGLES.index(t) for t in pair) for pair in
                   (((1,2,3),(2,3,4)),((1,2,4),(1,3,4))))
    for case in (0,2,12,14):
        normalized = {relabel(PATTERNS[case],p) for p in permutations(POINTS)}
        compatible = [coloring for coloring in normalized
                      if len({coloring[i] for i in cycle}) == 1
                      and all(coloring[i] == coloring[j] for i,j in paired)]
        if case in (2,12):
            assert not compatible
        if case == 0:
            assert compatible and all(coloring[paired[0][0]] == coloring[paired[1][0]]
                                      for coloring in compatible)
        if case == 14:
            assert compatible and all(coloring[TRIANGLES.index((0,1,4))] == coloring[paired[0][0]]
                                      and coloring[TRIANGLES.index((0,2,3))] == coloring[paired[1][0]]
                                      for coloring in compatible)
    x,y,z = sp.symbols('x y z')
    g1 = (1-x*y)*(x*x+y*y-2*z*z)+z*(y-x)**2*(x+y)
    g2 = z*(4-2*z*z-x*x-y*y)-(1-x*y)*(x+y)
    s,d = x+y,x-y
    positive = 64*d**2+3*s**2*(s*s-4)**2+4*d**6+11*d**4*s**2+32*d**4+2*d**2*s**2*(4-s*s)
    assert sp.expand(2*sp.resultant(g1,g2,z)+(x*x-1)*(y*y-1)*(x*y-1)*positive) == 0
    print('Common-point cases 0, 2, 12, 14 follow from parallelogram geometry and the exact resultant.')


def verify_example():
    points = ((0,0),(0,7),(2,6),(4,3),(6,9))
    def length2(p,q):
        return sum((p[i]-q[i])**2 for i in range(2))
    radii = set()
    for i,j,k in TRIANGLES:
        p,q,r = [points[v] for v in (i,j,k)]
        cross = (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
        radii.add(Fraction(length2(p,q)*length2(p,r)*length2(q,r),4*cross**2))
    for vertices in QUADS:
        assert sp.det(sp.Matrix([[x,y,x*x+y*y,1] for x,y in (points[i] for i in vertices)])) != 0
    assert len(radii) == 4
    print('Five-point construction has four squared radii', sorted(radii))


if __name__ == '__main__':
    classify()
    verify_orthocentric()
    verify_path_cases()
    verify_case_11()
    verify_case_13()
    verify_common_point()
    verify_example()
