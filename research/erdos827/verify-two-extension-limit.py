#!/usr/bin/env python3
"""Check that at most two candidate points extend the exceptional eight."""

import argparse
from fractions import Fraction as Q
import importlib.util
from itertools import combinations
import json
from pathlib import Path


geometry_path = Path(__file__).with_name("verify-antipodal-extensions.py")
if not geometry_path.exists():
    geometry_path = Path(__file__).with_name("erdos827-verify-antipodal-extensions.py")
spec = importlib.util.spec_from_file_location("exact_circumradii", geometry_path)
geometry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(geometry)


def radius_terms(points):
    result = []
    for a, b, c in combinations(points, 3):
        u, v = geometry.difference(a, b), geometry.difference(a, c)
        area = geometry.determinant(u, v)
        assert area.excludes_zero()
        numerator = (
            geometry.squared_norm(u) * geometry.squared_norm(v)
            * geometry.squared_norm(geometry.difference(u, v))
        )
        result.append((numerator, area * area))
    return result


def no_radii_repeat(points):
    return all(
        (first * other_den - other * first_den).excludes_zero()
        for (first, first_den), (other, other_den) in combinations(radius_terms(points), 2)
    )


def center_ratio(point, a, b, constant):
    a = tuple(map(constant, geometry.BASE[a]))
    b = tuple(map(constant, geometry.BASE[b]))
    u = geometry.difference(a, point)
    v = geometry.difference(b, point)
    edge = geometry.difference(a, b)
    return u[0] * v[0] + u[1] * v[1], geometry.determinant(edge, u)


def same_circle_sign(entry, point, a, b, square):
    poly, y_polynomial = [tuple(map(Q, entry[key])) for key in ("x_polynomial", "y_polynomial")]
    element = geometry.polynomial_in_ring(poly)

    def constant(q):
        return element([Q(q)])

    exact_point = element([0, 1]), element(y_polynomial)
    numerator, denominator = center_ratio(exact_point, a, b, constant)
    assert numerator * numerator == constant(square) * denominator * denominator
    numerator, denominator = center_ratio(point, a, b, geometry.Interval)
    sign = numerator * denominator
    assert sign.excludes_zero()
    return sign.lower > 0


def verify(candidate_proof, certificates):
    necessary = {}
    for description, seed, projection, data in candidate_proof["unresolved"]:
        assert description == "algebraic coordinate unexcluded"
        intervals, x_polynomial, y_polynomial = data
        assert x_polynomial and y_polynomial
        for lower, upper, count in intervals:
            assert count == 1
            key = tuple(x_polynomial), tuple(y_polynomial), Q(lower), Q(upper)
            necessary[key] = 0

    point_data = certificates["points"]
    boxes = []
    for entry in point_data:
        poly, y_polynomial = [tuple(map(Q, entry[key])) for key in ("x_polynomial", "y_polynomial")]
        lower, upper = map(Q, entry["x_interval"])
        assert lower < upper
        assert geometry.horner(poly, lower, Q) * geometry.horner(poly, upper, Q) < 0
        keys = [
            key for key in necessary
            if key[:2] == (tuple(entry["x_polynomial"]), tuple(entry["y_polynomial"]))
            and key[2] <= lower < upper <= key[3]
        ]
        assert len(keys) == 1
        necessary[keys[0]] += 1
        x = geometry.Interval(lower, upper)
        boxes.append((x, geometry.horner(y_polynomial, x, geometry.Interval)))
    assert all(count == 1 for count in necessary.values())

    base = [tuple(geometry.Interval(Q(a)) for a in pair) for pair in geometry.BASE]
    unchecked = set(combinations(range(len(boxes)), 2))
    for i, j, labels in certificates["rainbows"]:
        assert len(labels) == 3 and len(set(labels)) == 3
        assert all(0 <= label < len(base) for label in labels)
        assert no_radii_repeat([base[label] for label in labels] + [boxes[i], boxes[j]])
        unchecked.remove((i, j))
    for i, j, a, b, square in certificates["concyclic"]:
        square = Q(square)
        assert a != b and 0 <= a < len(base) and 0 <= b < len(base) and square > 0
        first_sign = same_circle_sign(point_data[i], boxes[i], a, b, square)
        second_sign = same_circle_sign(point_data[j], boxes[j], a, b, square)
        assert first_sign == second_sign
        unchecked.remove((i, j))

    used = {point for pair in unchecked for point in pair}
    assert len(used) == 2 * len(unchecked)
    print(f"Covered all {len(boxes)} possible ninth points.")
    print(f"Excluded {len(certificates['rainbows'])} pairs by a rainbow five.")
    print(f"Excluded {len(certificates['concyclic'])} pairs by a concyclic quadruple.")
    print(f"The {len(unchecked)} pairs left form a matching.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("algebraic_candidates", type=Path)
    parser.add_argument("pair_certificates", type=Path)
    args = parser.parse_args()
    verify(json.loads(args.algebraic_candidates.read_text()), json.loads(args.pair_certificates.read_text()))
