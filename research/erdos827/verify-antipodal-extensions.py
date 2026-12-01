#!/usr/bin/env python3
"""Check the exact circumradius obstruction from algebraic antipodal pairs."""

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path


BASE = ((0, 0), (2, 3), (3, 5), (3, 6), (6, 6), (6, 7), (7, 9), (9, 12))
DOUBLE_CENTER = (9, 12)


class Interval:
    def __init__(self, lower, upper=None):
        self.lower = lower
        self.upper = lower if upper is None else upper
        assert self.lower <= self.upper

    def __add__(self, other):
        return Interval(self.lower + other.lower, self.upper + other.upper)

    def __sub__(self, other):
        return Interval(self.lower - other.upper, self.upper - other.lower)

    def __mul__(self, other):
        products = (
            self.lower * other.lower, self.lower * other.upper,
            self.upper * other.lower, self.upper * other.upper,
        )
        return Interval(min(products), max(products))

    def excludes_zero(self):
        return self.lower > 0 or self.upper < 0


def polynomial_in_ring(poly):
    degree = len(poly) - 1
    assert degree >= 2 and poly[-1] == 1

    class Element(tuple):
        def __new__(cls, coefficients):
            padded = list(coefficients)
            while len(padded) < degree:
                padded.append(Q(0))
            for position in range(len(padded) - 1, degree - 1, -1):
                coefficient = padded.pop()
                for index in range(degree):
                    padded[position - degree + index] -= coefficient * poly[index]
            return tuple.__new__(cls, padded)

        def __add__(self, other):
            return Element(a + b for a, b in zip(self, other))

        def __sub__(self, other):
            return Element(a - b for a, b in zip(self, other))

        def __mul__(self, other):
            result = [Q(0)] * (2 * degree - 1)
            for i, a in enumerate(self):
                if a:
                    for j, b in enumerate(other):
                        if b:
                            result[i + j] += a * b
            return Element(result)

    return Element


def horner(coefficients, x, constant):
    acc = constant(0)
    for coefficient in reversed(coefficients):
        acc = acc * x + constant(coefficient)
    return acc


def difference(a, b):
    return b[0] - a[0], b[1] - a[1]


def squared_norm(u):
    return u[0] * u[0] + u[1] * u[1]


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def antipode(point, constant):
    return tuple(constant(a) - b for a, b in zip(DOUBLE_CENTER, point))


def certify_local_radii(poly, y_polynomial):
    # Equality in Q[t]/(poly) implies equality at the selected real root.
    element = polynomial_in_ring(poly)

    def constant(a):
        return element([Q(a)])

    point = element([0, 1]), element(y_polynomial)
    pts = [tuple(map(constant, pair)) for pair in BASE]
    pts += [point, antipode(point, constant)]
    terms = {}
    for i, j, k in combinations(range(10), 3):
        u, v = difference(pts[i], pts[j]), difference(pts[i], pts[k])
        area = determinant(u, v)
        numerator = squared_norm(u) * squared_norm(v) * squared_norm(difference(u, v))
        terms[i, j, k] = numerator, area * area
    for subset in combinations(range(10), 5):
        assert any(
            numerator * other_denominator == other_numerator * denominator
            for (numerator, denominator), (other_numerator, other_denominator)
            in combinations((terms[t] for t in combinations(subset, 3)), 2)
        ), ("distinct radii", subset)


def verify(records):
    points = [tuple(Interval(Q(a)) for a in point) for point in BASE]
    for entry in records:
        poly = tuple(map(Q, entry["x_polynomial"]))
        y_polynomial = tuple(map(Q, entry["y_polynomial"]))
        lower, upper = map(Q, entry["x_interval"])
        assert lower < upper
        assert horner(poly, lower, Q) * horner(poly, upper, Q) < 0
        x = Interval(lower, upper)
        point = x, horner(y_polynomial, x, Interval)
        points += [point, antipode(point, Interval)]
        certify_local_radii(poly, y_polynomial)
    for a, b in combinations(points, 2):
        assert any(x.excludes_zero() for x in difference(a, b))
    for a, b, c in combinations(points, 3):
        u, v = difference(a, b), difference(a, c)
        assert determinant(u, v).excludes_zero()
    for a, b, c, d in combinations(points, 4):
        u, v, w = (difference(a, p) for p in (b, c, d))
        circle_det = (
            squared_norm(u) * determinant(v, w) - squared_norm(v) * determinant(u, w)
            + squared_norm(w) * determinant(u, v)
        )
        assert circle_det.excludes_zero()
    print(f"Verified general position for {len(points)} points.")
    print(f"Verified all 252 five-subsets of the base plus each of the {len(records)} pairs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path)
    args = parser.parse_args()
    verify(json.loads(args.certificates.read_text()))
