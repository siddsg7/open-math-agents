#!/usr/bin/env python3
"""Verify fixed 16-set patterns under prime-order point symmetries of J(32,16)."""
from collections import Counter
from itertools import combinations
from math import comb


def order_three(cycles, fixed):
    return (int(len(cycles & set(range(5))) < 3) + int(10 not in fixed)) % 2


def order_five(cycles, fixed):
    selected = [{5, i, (i + 1) % 5} for i in range(5)]
    selected += [{i, (i + 2) % 5, (i + 4) % 5} for i in range(5)]
    return (int(cycles not in selected) + int(6 not in fixed)) % 2


def matching_class(edge):
    return next(i for i, pair in enumerate(({0, 1}, {0, 2}, {0, 3}))
                if edge == pair or edge.isdisjoint(pair))


def order_seven(cycles, fixed):
    return (matching_class(cycles) + matching_class({i - 4 for i in fixed})) % 3


def verify(prime, cycle_count, fixed_count, color_count, color):
    size = cycle_count + fixed_count
    units = frozenset(range(size))
    all_cycles = frozenset(range(cycle_count))
    all_fixed = units - all_cycles
    assert prime * cycle_count + fixed_count == 32

    def weight(chosen):
        return prime * len(chosen & all_cycles) + len(chosen & all_fixed)

    invariant = [frozenset(block) for j in range(size + 1)
                 for block in combinations(range(size), j)]
    colors = {block: color(block & all_cycles, block & all_fixed)
              for block in invariant if weight(block) == 16}
    for block, value in colors.items():
        assert colors[units - block] == value
    for (first, c1), (second, c2) in combinations(colors.items(), 2):
        if weight(first ^ second) == 2:
            assert c1 != c2

    tested = 0
    for subset in invariant:
        t = weight(subset)
        if t >= 16:
            continue
        size_count, residue = divmod(comb(32 - t, 16 - t), 17)
        assert residue == 0
        counts = Counter(c for block, c in colors.items() if subset <= block)
        assert all(counts[c] % prime == size_count % prime for c in range(color_count))
        tested += 1
    print(f"Order {prime}: {len(colors)} invariant 16-sets and {tested} invariant subsets verified.")


if __name__ == "__main__":
    verify(3, 10, 2, 2, order_three)
    verify(5, 6, 2, 2, order_five)
    verify(7, 4, 4, 3, order_seven)
