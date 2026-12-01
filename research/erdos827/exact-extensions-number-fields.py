#!/usr/bin/env python3
"""Check for real ninth-point extensions of eight-point lattice configurations."""

import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from math import factorial
import time

from flint import fmpz_mat, fmpz_poly, fmpq_poly
import sympy as sp
from sympy.polys.rings import ring

R, Y, X = ring("y,x", sp.ZZ)
assert (Y - X).resultant(Y - 1).as_expr() == X.as_expr() - 1


def double_area(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def squared_distance(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def circle_equation(a, b, c, d):
    ab = squared_distance(a, b)
    ac = squared_distance(a, c)
    vx = ab * (c[1] - a[1]) - ac * (b[1] - a[1])
    vy = ac * (b[0] - a[0]) - ab * (c[0] - a[0])
    return (
        double_area(a, b, c) * squared_distance(a, d)
        - vx * (d[0] - a[0])
        - vy * (d[1] - a[1])
    )


def radius_terms(a, b, c):
    numerator = squared_distance(a, b) * squared_distance(a, c) * squared_distance(b, c)
    return numerator, double_area(a, b, c) ** 2


def degree(f):
    return max(map(sum, f)) if f else -1


def normalize(f):
    if not f:
        return f
    primitive = f.primitive()[1]
    return -primitive if primitive.LC < 0 else primitive



def coefficients_in_y(poly):
    degree_y = max(y for (y, _), _ in poly)
    coefficients = [dict() for _ in range(degree_y + 1)]
    for (y, x), coefficient in poly:
        coefficients[y][x] = int(coefficient)
    return [fmpz_poly([terms.get(x, 0) for x in range(max(terms, default=-1) + 1)])
            for terms in reversed(coefficients)]


def interpolate_integer_values(values):
    # Newton's forward-difference formula in the falling-factorial basis.
    order = len(values) - 1
    common_denominator = factorial(order)
    basis = fmpz_poly([1])
    result = fmpz_poly()
    for j in range(order + 1):
        result += values[0] * (common_denominator // factorial(j)) * basis
        if j != order:
            values = [after - before for before, after in zip(values, values[1:])]
            basis *= fmpz_poly([-j, 1])
    coefficients = result.coeffs()
    assert all(c % common_denominator == 0 for c in coefficients)
    return fmpz_poly([c // common_denominator for c in coefficients])


@lru_cache(maxsize=32768)
def compute_resultant(f, g):
    first, second = coefficients_in_y(f), coefficients_in_y(g)
    m, n = len(first) - 1, len(second) - 1
    if n == 0:
        return second[0] ** m
    # Each Sylvester term has n coefficients of f and m of g, with total y
    # index mn. This gives the degree bound in x from the total degrees.
    bound = n * max(sum(k) for k, _ in f) + m * max(sum(k) for k, _ in g) - m*n
    values = []
    for x in range(bound + 1):
        a, b = [p(x) for p in first], [p(x) for p in second]
        rows = [[0]*i + a + [0]*(n-i-1) for i in range(n)]
        rows.extend([0]*i + b + [0]*(m-i-1) for i in range(m))
        values.append(fmpz_mat(rows).det())
    return interpolate_integer_values(values)


def fingerprint(f):
    return tuple(sorted(f.to_dict().items()))


def common_candidate_polynomials(seed, blocks):
    current = None
    for block in blocks:
        resultants = set()
        for generator in block:
            resultant = compute_resultant(seed, generator)
            if not resultant:
                break
            if resultant.degree() > 0:
                resultants.add(tuple(resultant.coeffs()))
        else:
            if current is None:
                current = resultants
            else:
                current = {tuple(gcd.coeffs()) for first in current for second in resultants
                           if (gcd := fmpz_poly(list(first)).gcd(fmpz_poly(list(second)))).degree() > 0}
            if len(current) <= 8 and all(len(g) == 2 for g in current):
                break
    return current


def gcd_with_union(current, candidates):
    """Intersect candidate roots, using a union of zero sets for the new list."""
    if current is None:
        current = fmpz_poly([1])
        for other in candidates:
            if not other:
                return None
            if other.degree() > 0:
                current *= other
        return current
    acc = fmpz_poly([1])
    for other in candidates:
        if not other:
            return current
        acc = (fmpq_poly(acc) * fmpq_poly(other) % fmpq_poly(current)).numer()
        if not acc:
            return current
    return current.gcd(acc)



def real_embeddings_with_y_roots(minimal, candidates):
    """Use Sturm sign variations in each real embedding of Q[x]/(minimal)."""
    sturm = [candidates, candidates.diff(candidates.ring.gens[0])]
    while remainder := -(sturm[-2] % sturm[-1]):
        sturm.append(remainder)

    def sign_at(coefficient, lower, upper):
        lo = hi = sp.Rational(0)
        for term in coefficient.to_list():
            products = lo * lower, lo * upper, hi * lower, hi * upper
            exact_term = sp.QQ.to_sympy(term)
            lo = min(products) + exact_term
            hi = max(products) + exact_term
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        return 0

    def variations(signs):
        return sum(a != b for a, b in zip(signs, signs[1:]))

    results = []
    for (lower, upper), multiplicity in minimal.intervals():
        assert multiplicity == 1
        signs = [sign_at(poly.LC, lower, upper) for poly in sturm]
        while 0 in signs:
            lower, upper = minimal.refine_root(lower, upper, steps=4)
            signs = [sign_at(poly.LC, lower, upper) for poly in sturm]
        negative = [sign * (-1)**poly.degree() for sign, poly in zip(signs, sturm)]
        count = variations(negative) - variations(signs)
        if count:
            results.append((str(lower), str(upper), count))
    return results


def check_algebraic_coordinate(coordinates, seed, blocks, geometry):
    """Exclude all embeddings of one irreducible factor in the x-projection."""
    t = sp.Symbol("t")
    minimal = sp.Poly.from_list(list(reversed(coordinates)), t, domain=sp.QQ)
    if minimal.count_roots(-sp.oo, sp.oo) == 0:
        return False
    field = sp.QQ.alg_field_from_poly(minimal, alias="alpha")
    target_ring, _ = ring("y", field)
    alpha = field.unit

    def specialize(polynomial):
        terms = {}
        for (iy, ix), coefficient in polynomial.items():
            terms[(iy,)] = terms.get((iy,), field.zero) + field(int(coefficient)) * alpha**ix
        return target_ring.from_dict({key: value for key, value in terms.items() if value})

    candidates = specialize(seed) or None
    for block in blocks:
        union = target_ring.one
        for equation in block:
            specialized = specialize(equation)
            if not specialized:
                break
            union *= specialized
            if candidates is not None:
                union %= candidates
                if not union:
                    break
        else:
            candidates = union if candidates is None else candidates.gcd(union)
            if candidates.degree() <= 0:
                return False

    if candidates is None:
        return True
    candidates = candidates.sqf_part()
    for forbidden in geometry:
        specialized = specialize(forbidden)
        candidates = candidates.exquo(candidates.gcd(specialized))
        if candidates.degree() <= 0:
            return False
    embeddings = real_embeddings_with_y_roots(minimal, candidates)
    if not embeddings:
        return ()
    if candidates.degree() == 1:
        constant = -candidates.monic().get((0,), field.zero)
        y_coefficients = [str(sp.QQ.to_sympy(c)) for c in reversed(constant.to_list())]
        x_coefficients = [str(c) for c in reversed(minimal.monic().all_coeffs())]
        return embeddings, x_coefficients, y_coefficients
    return embeddings, None, None


def check(points):
    assert len(set(points)) == 8
    z = tuple(points) + ((X, Y),)
    r2 = {tri: radius_terms(*(z[i] for i in tri)) for tri in combinations(range(9), 3)}
    old = {t: Fraction(a, b) for t, (a, b) in r2.items() if 8 not in t}
    assert all(circle_equation(*(z[i] for i in t)) for t in combinations(range(8), 4))
    assert all(
        len({old[t] for t in combinations(q, 3)}) < 10
        for q in combinations(range(8), 5)
    )
    q4 = [
        q
        for q in combinations(range(8), 4)
        if len({old[t] for t in combinations(q, 3)}) == 4
    ]
    assert q4
    bad_geometry = [
        normalize(double_area(z[i], z[j], z[8])) for i, j in combinations(range(8), 2)
    ]
    bad_geometry.extend(
        normalize(circle_equation(z[i], z[j], z[k], z[8]))
        for i, j, k in combinations(range(8), 3)
    )
    geometry = set(bad_geometry)
    generator_cache = {}
    blocks = []
    for q in q4:
        t3 = list(combinations(q + (8,), 3))
        polys = set()
        for a, b in combinations(t3, 2):
            if 8 not in a and 8 not in b:
                continue
            key = a, b
            if key not in generator_cache:
                if len(common := set(a) & set(b)) == 2:
                    i, j = sorted(common)
                    (p,) = set(a) - common
                    (qx,) = set(b) - common
                    l, m, x, y = z[i], z[j], z[p], z[qx]

                    def dot(u):
                        return (u[0] - l[0]) * (u[0] - m[0]) + (u[1] - l[1]) * (
                            u[1] - m[1]
                        )

                    f = normalize(
                        double_area(l, m, x) * dot(y) + double_area(l, m, y) * dot(x)
                    )
                else:
                    num1, den1 = r2[a]
                    num2, den2 = r2[b]
                    f = normalize(num1 * den2 - num2 * den1)
                generator_cache[key] = f
            polys.add(generator_cache[key])
        # An identically zero necessary equation makes this list uninformative.
        if R.zero not in polys:
            blocks.append(
                tuple(sorted((f for f in polys if degree(f) > 0), key=fingerprint))
            )
    blocks.sort(key=lambda block: (sum(degree(f) for f in block), len(block)))
    if not blocks:
        return ("no usable blocks",)
    seed, *others = blocks
    # The same irreducible component need be checked only once.
    factors = {normalize(f) for g in seed for f, _ in g.factor_list()[1]} - geometry
    bsigns = [[fingerprint(f) for f in block] for block in others]
    failures = []
    for f in sorted(factors, key=lambda g: (degree(g), fingerprint(g))):

        if f.degree(Y) == 0:
            possible_x = {tuple(int(f.get((0, n), 0)) for n in range(f.degree(X) + 1))}
        else:
            possible_x = common_candidate_polynomials(fingerprint(f), bsigns)
        if possible_x is None:
            failures.append(("common component", str(f)))
            continue
        x_factors = {tuple(a.coeffs()) for g in possible_x for a, _ in fmpz_poly(list(g)).factor()[1]}
        for coefficients in sorted(x_factors):
            a = fmpz_poly(list(coefficients))
            if a.degree() != 1:
                candidate = check_algebraic_coordinate(tuple(map(int, coefficients)), f, others, geometry)
                if candidate:
                    failures.append(("algebraic coordinate unexcluded", str(f), str(a), candidate))
                continue
            xx = Fraction(-int(a[0]), int(a[1]))
            den = xx.denominator
            num = xx.numerator

            # Scale univariate coefficients by den**(maximum x degree).
            def at_x(p):
                degree = p.degree(X)
                coeff = [0] * (p.degree(Y) + 1)
                for (iy, ix), c in p.items():
                    coeff[iy] += int(c) * num**ix * den ** (degree - ix)
                return fmpz_poly(coeff)

            get_y = at_x(f)
            if not get_y:
                get_y = None
            for block in others:
                get_y = gcd_with_union(get_y, (at_x(g) for g in block))
                if get_y is not None and get_y.degree() <= 0:
                    break
            if get_y is None:
                failures.append(("vertical component", str(f), str(a)))
                continue
            if get_y.degree() <= 0:
                continue
            for g, _ in get_y.factor()[1]:
                if not any(
                    fmpq_poly(at_x(degenerate)) % fmpq_poly(g) == 0
                    for degenerate in geometry
                ):
                    failures.append(("unexcluded", str(f), str(a), str(g)))
    return failures


def canonical(points):
    images = []
    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):
                s = [(sx * p[swap], sy * p[not swap]) for p in points]
                a, b = min(x for x, y in s), min(y for x, y in s)
                images.append(tuple(sorted((x - a, y - b) for x, y in s)))
    return min(images)


def read_shapes(path):
    result = set()
    for line in path.read_text().splitlines():
        coordinates = [int(value) for value in line.split()]
        if len(coordinates) != 16:
            raise ValueError(f"Expected eight points in {line!r}")
        points = tuple(zip(coordinates[::2], coordinates[1::2]))
        result.add(canonical(points))
    return sorted(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shapes", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--stop", type=int)
    arguments = parser.parse_args()
    point_sets = read_shapes(arguments.shapes)
    print(f"{len(point_sets)} distinct grid representatives", flush=True)
    unresolved = 0
    stop = len(point_sets) if arguments.stop is None else arguments.stop
    for index in range(arguments.start, min(len(point_sets), stop)):
        points = point_sets[index]
        started = time.monotonic()
        status = check(points)
        unresolved += bool(status)
        print(
            json.dumps(
                {
                    "id": index,
                    "points": points,
                    "seconds": round(time.monotonic() - started, 3),
                    "unresolved": status,
                }
            ),
            flush=True,
        )
    return bool(unresolved)


if __name__ == "__main__":
    raise SystemExit(main())
