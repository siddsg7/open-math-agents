"""Check both Cayley moments, connected totals, and small labeled histograms."""

import csv
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path

UNLABELED_CONNECTED = (0, 1, 1, 2, 6, 21, 112, 853, 11117, 261080, 11716571)


def partitions(total, minimum=1):
    if total == 0:
        yield ()
    for first in range(minimum, total + 1):
        for remainder in partitions(total - first, first):
            yield (first,) + remainder


def weighted_forest_sum(n):
    """Sum over spanning forests of the square of the number of extensions."""
    total = 0
    for sizes in partitions(n):
        blocks = factorial(n) // (
            prod(factorial(s) for s in sizes)
            * prod(factorial(k) for k in Counter(sizes).values())
        )
        internal_trees = prod(s ** max(s - 2, 0) for s in sizes)
        extensions = Fraction(n) ** (len(sizes) - 2) * prod(sizes)
        assert extensions.denominator == 1
        total += blocks * internal_trees * extensions.numerator ** 2
    return total


def pruefer_histogram(n):
    """Count tree masks in all labeled graphs by Boolean-lattice zeta transform."""
    edge_map = {edge: i for i, edge in enumerate(combinations(range(n), 2))}
    values = [0] * (1 << len(edge_map))
    for word in product(range(n), repeat=max(n - 2, 0)):
        degrees = [1] * n
        for v in word:
            degrees[v] += 1
        mask = 0
        for v in word:
            leaf = degrees.index(1)
            mask |= 1 << edge_map[tuple(sorted((leaf, v)))]
            degrees[leaf] = 0
            degrees[v] -= 1
        if n >= 2:
            last = tuple(i for i, d in enumerate(degrees) if d == 1)
            mask |= 1 << edge_map[last]
        values[mask] += 1
    for j in range(len(edge_map)):
        half = 1 << j
        for base in range(0, len(values), 2 * half):
            for offset in range(half):
                values[base + half + offset] += values[base + offset]
    counts = Counter(values)
    counts.pop(0, None)
    return counts


def check_table(table):
    assert sorted(table) == list(range(1, 11))
    connected = [0] * len(UNLABELED_CONNECTED)
    print("| n | Support size | Connected unlabeled | Connected labeled | Unlabeled mode | Labeled mode |")
    print("|---:|---:|---:|---:|---:|---:|")
    for n in sorted(table):
        by_value = table[n]
        unlabeled = {k: row[0] for k, row in by_value.items()}
        labeled = {k: row[1] for k, row in by_value.items()}
        n_edges = comb(n, 2)
        connected[n] = 2 ** n_edges - sum(
            comb(n - 1, j - 1) * connected[j] * 2 ** comb(n - j, 2)
            for j in range(1, n)
        )
        assert all(k > 0 and 0 < unlabeled[k] <= labeled[k] for k in by_value)
        assert sum(unlabeled.values()) == UNLABELED_CONNECTED[n]
        assert sum(labeled.values()) == connected[n]
        assert labeled[1] == n ** max(n - 2, 0)
        assert max(labeled) == n ** max(n - 2, 0)
        assert labeled[max(labeled)] == 1
        assert sum(k * v for k, v in labeled.items()) == (
            n ** max(n - 2, 0) * 2 ** (n_edges - n + 1)
        )
        assert Fraction(sum(k * k * v for k, v in labeled.items()), 2 ** n_edges) == (
            Fraction(weighted_forest_sum(n), 2 ** (2 * (n - 1)))
        )
        if n <= 7:
            assert labeled == pruefer_histogram(n)

        def modes(hist):
            highest = max(hist.values())
            return ", ".join(f"`{k}` ({v:,})" for k, v in hist.items() if v == highest)

        print(
            f"| {n} | {len(by_value):,} | {sum(unlabeled.values()):,} | "
            f"{connected[n]:,} | {modes(unlabeled)} | {modes(labeled)} |"
        )


if __name__ == "__main__":
    data = Path(__file__).with_name("spanning_tree_spectrum_n10.csv")
    table = defaultdict(dict)
    with data.open() as handle:
        for row in csv.DictReader(handle):
            n, trees, unlabeled, labeled = map(int, row.values())
            assert trees not in table[n]
            table[n][trees] = (unlabeled, labeled)
    check_table(table)
