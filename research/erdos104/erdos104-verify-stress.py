#!/usr/bin/env python3
"""Check exact positive-semidefinite certificates for two unit-circle templates."""

import argparse
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path

import sympy as sp


def linear_coordinates(triples, point_count):
    size = point_count + len(triples)
    incident_centers = defaultdict(list)
    for index, triple in enumerate(triples, point_count):
        assert len(triple) == 3 and len(set(triple)) == 3
        assert all(0 <= point < point_count for point in triple)
        for chord in combinations(sorted(triple), 2):
            incident_centers[chord].append(index)
    equations = [[int(index == 0) for index in range(size)]]
    for chord, centers in incident_centers.items():
        assert len(centers) <= 2
        if len(centers) == 2:
            # The two centers are reflections across the chord's midpoint.
            equations.append([int(index in chord) - int(index in centers)
                              for index in range(size)])
    return sp.Matrix.hstack(*sp.Matrix(equations).nullspace())


def positive_semidefinite(matrix):
    """Use positive diagonal pivots and exact Schur complements."""
    assert matrix == matrix.T
    while matrix.rows:
        diagonal = matrix.diagonal()
        if any(pivot < 0 for pivot in diagonal):
            return False
        positive = [index for index, pivot in enumerate(diagonal) if pivot > 0]
        if not positive:
            return matrix.is_zero_matrix
        pivot = positive[0]
        keep = [index for index in range(matrix.rows) if index != pivot]
        column = matrix.extract(keep, [pivot])
        matrix = matrix.extract(keep, keep) - column * column.T / matrix[pivot, pivot]
    return True


def verify(certificate):
    point_count = 10
    triples = certificate['triples']
    positions = linear_coordinates(triples, point_count)
    stress = sp.zeros(positions.cols)
    weights = certificate['weighted_incidences']
    assert sum(weight for _, _, weight in weights) == 0
    for point, circle, weight in weights:
        assert point in triples[circle]
        difference = positions.row(point) - positions.row(point_count + circle)
        stress += weight * difference.T * difference
    assert positive_semidefinite(stress)
    first, second = certificate['forced_collision']
    assert 0 <= first < second < point_count
    difference = positions.row(first) - positions.row(second)
    rank = stress.rank()
    assert sp.Matrix.vstack(stress, difference).rank() == rank
    print(f"Template {certificate['template']}: rank-{rank} certificate forces p{first}=p{second}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificates', nargs='?', type=Path,
                        default=Path(__file__).with_name('erdos104-stress-certificates.json'))
    arguments = parser.parse_args()
    for certificate in json.loads(arguments.certificates.read_text()):
        verify(certificate)


if __name__ == '__main__':
    main()
