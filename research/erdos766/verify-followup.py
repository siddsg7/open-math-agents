#!/usr/bin/env python3
"""Check finite instances of the partition formula and the 9-vertex matrices."""
from itertools import combinations
from math import isqrt


def partitions(total, max_part, slots):
    if total == 0:
        yield ()
    elif slots:
        for first in range(min(total, max_part), 0, -1):
            for rest in partitions(total - first, first, slots - 1):
                yield (first,) + rest


def check_partition_formula():
    checks = 0
    for edges in range(1, 43):
        best = [float("inf")] * (edges + 1)
        for parts in partitions(edges, edges, edges):
            score = max(2 * index + size - 1 for index, size in enumerate(parts))
            best[len(parts)] = min(best[len(parts)], score)
        prefix_best = float("inf")
        for slots in range(1, edges + 1):
            prefix_best = min(prefix_best, best[slots])
            s = min(slots, isqrt(edges))
            assert prefix_best == s + (edges + s - 1) // s - 2
            checks += 1
    return checks


def contains_k33(rows, left, right):
    for triple in combinations(range(left), 3):
        for columns in combinations(range(right), 3):
            if all(rows[x][y] for x in triple for y in columns):
                return True
    return False


def check_nine_vertices():
    checks = 0
    for left in range(1, 5):
        right = 9 - left
        edges = [(i, j) for i in range(left) for j in range(right)]
        if len(edges) < 17:
            continue
        for omitted in combinations(edges, len(edges) - 17):
            omitted = set(omitted)
            rows = [[(i, j) not in omitted for j in range(right)] for i in range(left)]
            assert contains_k33(rows, left, right)
            checks += 1
    witness = [[i != j for j in range(5)] for i in range(4)]
    assert not contains_k33(witness, 4, 5)
    assert sum(map(sum, witness)) == 16
    assert sorted(map(sum, zip(*witness))) == [3, 3, 3, 3, 4]
    return checks


if __name__ == "__main__":
    print(f"Verified {check_partition_formula()} partition optima.")
    print(f"Verified {check_nine_vertices()} complete 17-edge cases and the 16-edge witness.")
