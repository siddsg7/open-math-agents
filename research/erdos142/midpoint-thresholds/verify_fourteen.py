"""Exhaust the fourteen-point obstruction types using only exact integer arithmetic.

Rows describe affine equations in (x, t, u, 1).  The first fiber is A, the
second is t+u*B, and x is a possible point in the third residue class.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def normalized(row):
    divisor = gcd(*row)
    if not divisor:
        return tuple(row)
    first = next(v for v in row if v)
    if first < 0:
        divisor = -divisor
    return tuple(v // divisor for v in row)


def pivot(row):
    return next(i for i, v in enumerate(row) if v)


def eliminate(row, equation):
    j = pivot(equation)
    if not row[j]:
        return row
    return normalized([a * equation[j] - b * row[j] for a, b in zip(row, equation)])


def reduce_by(row, basis):
    for eq in basis:
        row = eliminate(row, eq)
    return row


def free(subset):
    return all(a + c != 2 * b for a, b, c in combinations(sorted(subset), 3))


def largest_free_subsets(points):
    for size in range(len(points), 0, -1):
        choices = [s for s in combinations(points, size) if free(s)]
        if choices:
            return choices
    return [()]


def blocker_flats(A, B):
    clauses = []
    for left, right in product(largest_free_subsets(A), largest_free_subsets(B)):
        forms = set()
        for a, j in product(left, right):
            # With b=t+u*j, x is 2a-b, 2b-a, or (a+b)/2.
            forms.update(normalized(v) for v in [
                (1, 1, j, -2*a), (1, -2, -2*j, a), (2, -1, -j, -a)])
        clauses.append(forms)
    all_forms = sorted(set().union(*clauses))
    index = {v: i for i, v in enumerate(all_forms)}
    clauses = [tuple(index[v] for v in clause) for clause in clauses]
    forbidden = [(0, 1, j, -a) for a, j in product(A, B)]
    forbidden += [(1, 0, 0, -a) for a in A] + [(1, -1, -j, 0) for j in B]
    visited, output = set(), set()

    def visit(basis):
        if basis in visited:
            return
        visited.add(basis)
        if any(pivot(r) == 3 for r in basis):
            return  # A nonzero constant would have to vanish.
        if any(not any(reduce_by(v, basis)) for v in forbidden):
            return  # Two support points necessarily coincide.
        if any(pivot(r) == 2 and r[3] >= 0 for r in basis):
            return  # u cannot be positive.
        reduced = [reduce_by(v, basis) for v in all_forms]
        branches = None
        for clause in clauses:
            residuals = {reduced[i] for i in clause}
            if (0, 0, 0, 0) in residuals:
                continue
            residuals = {r for r in residuals if pivot(r) < 3}
            if not residuals:
                return
            if branches is None or len(residuals) < len(branches):
                branches = residuals
        if branches is None:
            output.add(basis)
            return
        for r in branches:
            next_basis = [eliminate(old, r) for old in basis] + [r]
            visit(tuple(sorted(next_basis, key=pivot)))

    visit(())
    return output


def blocker_bound(flats):
    # Each flat gives one x for each (t,u) in its projection, a line or point.
    points, lines = set(), defaultdict(int)
    for basis in flats:
        assert pivot(basis[0]) == 0
        if len(basis) == 3:
            _, rt, ru = basis
            assert pivot(rt) == 1 and pivot(ru) == 2
            points.add((Fraction(-rt[3], rt[1]), Fraction(-ru[3], ru[2])))
        else:
            assert len(basis) == 2
            lines[basis[1][1:]] += 1
    for (a,b,c), (d,e,f) in combinations(lines, 2):
        det = a*e - d*b
        if det:
            points.add((Fraction(b*f-c*e, det), Fraction(c*d-a*f, det)))
    # Away from the individual points and intersections, at most the flats
    # projecting to one and the same line can contribute.
    bound = max(lines.values(), default=0)
    for t, u in points:
        if u <= 0:
            continue
        values = set()
        for basis in flats:
            if all(b*t+c*u+d == 0 for _,b,c,d in basis[1:]):
                a,b,c,d = basis[0]
                values.add(-(b*t+c*u+d)/a)
        bound = max(bound, len(values))
    return bound


def reflect(s):
    return tuple(s[-1] - a for a in reversed(s))


def check():
    ranks = [0,1,2,2,3,3,4,4,4,5,5,5,6,6]
    bad = [p for p in combinations_with_replacement(range(14), 3)
           if sum(p) == 14 and ranks[p[1]] + ranks[p[2]] < 7]
    assert bad == [(3,3,8), (4,5,5)]
    assert blocker_bound(blocker_flats(tuple(range(8)), (0,1,2))) == 1
    representatives = [(0,1,2,3,6), (0,1,2,4,7), (0,2,3,4,6), (0,2,4,5,8)]
    shapes = set(representatives) | {reflect(s) for s in representatives}
    charts = sorted({min(tuple(sorted((a,b))), tuple(sorted((reflect(a),reflect(b)))))
                     for a,b in product(shapes, repeat=2)})
    bounds = [blocker_bound(blocker_flats(a,b)) for a,b in charts]
    assert bounds == [2,2,3,2,3,2,2,2,3,2,2,3,3,3,2,3]
    thirteen = sorted([*range(0,24,2), 11])
    sixteen = [0,2,4,6,8,10,11,12,13,14,15,16,17,20,22,24]
    assert len(largest_free_subsets(thirteen)[0]) == 6
    assert len(largest_free_subsets(sixteen)[0]) == 7
    print("Verified all 17 obstruction cases and both sharpness witnesses.")


if __name__ == "__main__":
    check()
