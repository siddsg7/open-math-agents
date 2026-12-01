#!/usr/bin/env python3
"""Check the restricted profile criterion and produce exact finite counts."""
import argparse
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random


def partitions(total, largest=None):
    if total == 0:
        yield ()
        return
    upper = total if largest is None else min(total, largest)
    for first in range(upper, 2, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def required_leaves(degrees):
    weight = sum(degrees)
    deficit = prefix = 0
    for k, degree in enumerate(degrees, 1):
        prefix += degree
        if k * (k - 1) >= weight:
            break
        deficit = max(deficit, prefix - k * (k - 1) - sum(min(k, d) for d in degrees[k:]))
    return deficit + (weight - deficit) % 2


def realize(degrees):
    """Havel–Hakimi, returning the labeled edges or None."""
    pending = [(d, vertex) for vertex, d in enumerate(degrees) if d]
    edges = []
    while pending:
        pending.sort(reverse=True)
        degree, vertex = pending.pop(0)
        if degree > len(pending):
            return None
        for index in range(degree):
            residual, neighbor = pending[index]
            edges.append((vertex, neighbor))
            pending[index] = (residual - 1, neighbor)
        pending = [entry for entry in pending if entry[0]]
    return edges


def projective(first, second):
    """Primitive integer coordinates for a projective cross product."""
    a, b, c = first
    x, y, z = second
    result = (b*z - c*y, c*x - a*z, a*y - b*x)
    divisor = gcd(gcd(*result[:2]), result[2])
    if divisor == 0:
        raise ValueError("Coincident projective objects")
    if next(item for item in result if item) < 0:
        divisor = -divisor
    return tuple(item // divisor for item in result)


def check_geometry(degrees, extra_points):
    leaves = required_leaves(degrees)
    vertex_count = len(degrees) + leaves
    edges = realize(degrees + (1,) * leaves)
    for i in range(extra_points):
        edges.append((vertex_count + 2*i, vertex_count + 2*i + 1))
    rng = Random(733)
    lines = [(i + 1, -1, rng.randrange(-10**12, 10**12)) for i in range(vertex_count + 2*extra_points)]
    points = sorted({projective(lines[i], lines[j]) for i, j in edges})
    assert len(points) == len(edges)

    pair_counts = Counter(projective(p, q) for p, q in combinations(points, 2))
    expected = Counter(d * (d - 1) // 2 for d in degrees)
    assert Counter(count for count in pair_counts.values() if count > 1) == expected
    rich_lines = [line for line, count in pair_counts.items() if count > 1]
    for point in points:
        assert sum(sum(a*b for a, b in zip(line, point)) == 0 for line in rich_lines) <= 2


def count_profiles(max_points, crosscheck_points):
    by_minimum = [0] * (max_points + 1)
    checked = 0
    for weight in range(2 * max_points + 1):
        for degrees in partitions(weight):
            leaves = required_leaves(degrees)
            if weight <= 2 * crosscheck_points:
                assert realize(degrees + (1,) * leaves) is not None
                if leaves >= 2:
                    assert realize(degrees + (1,) * (leaves - 2)) is None
                checked += 1
            needed = (weight + leaves) // 2
            if needed <= max_points:
                by_minimum[needed] += 1

    print(f"Havel–Hakimi minimality cross-checks: {checked}")
    print("points,restricted_profiles")
    total = 0
    for n, count in enumerate(by_minimum):
        total += count
        print(f"{n},{total}")


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--points", type=int, default=35)
    args.add_argument("--crosscheck-points", type=int, default=24)
    options = args.parse_args()
    for degrees, extra in [((), 8), ((3, 3, 3, 3), 0), ((3, 3, 3), 4), ((12, 8, 7, 3, 3), 6)]:
        check_geometry(degrees, extra)
    count_profiles(options.points, options.crosscheck_points)
