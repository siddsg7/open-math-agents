#!/usr/bin/env python3
"""Verify the ten-point obstruction for Erdős Problem 827 over Z[sqrt(55)]."""

from itertools import combinations
from typing import NamedTuple


class Quadratic(NamedTuple):
    # The integer pair (a,b) represents a + b sqrt(55).
    a: int
    b: int = 0

    def __add__(self, other):
        return Quadratic(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Quadratic(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return Quadratic(
            self.a * other.a + 55 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )


ZERO = Quadratic(0)


def vector(a, b):
    return b[0] - a[0], b[1] - a[1]


def norm_squared(v):
    return v[0] * v[0] + v[1] * v[1]


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def verify():
    points = [
        (Quadratic(x), Quadratic(y))
        for x, y in ((0, 0), (2, 3), (3, 5), (3, 6), (6, 6), (6, 7), (7, 9), (9, 12))
    ]
    points.extend([
        (Quadratic(-19, 1), Quadratic(6, -3)),
        (Quadratic(28, -1), Quadratic(6, 3)),
    ])
    assert len(set(points)) == 10

    radii = {}
    triples = list(combinations(range(10), 3))
    quadruples = list(combinations(range(10), 4))
    five_sets = list(combinations(range(10), 5))

    for a, b, c in triples:
        u, v = vector(points[a], points[b]), vector(points[a], points[c])
        area = det(u, v)
        assert area != ZERO, ("collinear", a, b, c)
        radii[a, b, c] = (
            norm_squared(u) * norm_squared(v) * norm_squared(vector(u, v)),
            area * area,
        )

    for a, b, c, d in quadruples:
        u, v, w = (vector(points[a], points[i]) for i in (b, c, d))
        circle_det = (
            norm_squared(u) * det(v, w) - norm_squared(v) * det(u, w)
            + norm_squared(w) * det(u, v)
        )
        assert circle_det != ZERO, ("concyclic", a, b, c, d)

    for labels in five_sets:
        assert any(
            num1 * den2 == num2 * den1
            for (num1, den1), (num2, den2) in
            combinations((radii[t] for t in combinations(labels, 3)), 2)
        ), ("all radii distinct", labels)

    print(f"Checked {len(triples)} triples and {len(quadruples)} quadruples in general position.")
    print(f"Each of the {len(five_sets)} five-point subsets has a repeated circumradius.")


if __name__ == "__main__":
    verify()
