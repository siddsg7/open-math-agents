"""Exact early distance layers in the sum/product observation graph."""
from collections import defaultdict
from functools import lru_cache
from itertools import islice
from math import isqrt


@lru_cache(maxsize=None)
def admissible_product(value):
    return value >= 8 and any(value % a == 0 for a in range(2, isqrt(value) + 1))


@lru_cache(maxsize=None)
def neighbors(side, value):
    if side == 0:
        pairs = ((a, value - a) for a in range(1, value // 2 + 1))
        return tuple(a * b for a, b in pairs if a >= 2 or admissible_product(a * b))
    pairs = ((a, value // a) for a in range(1, isqrt(value) + 1) if value % a == 0)
    return tuple(a + b for a, b in pairs if a + b >= 6)


def layers():
    """After five ignorance statements, the first retrospective is at sum 7."""
    side = 0
    current = {7}
    seen = [{7}, set()]
    while current:
        opposite = 1 - side
        edges = {v: tuple(w for w in neighbors(side, v) if w not in seen[opposite])
                 for v in current}
        upcoming = {w for ns in edges.values() for w in ns}
        yield side, edges
        seen[opposite].update(upcoming)
        side, current = opposite, upcoming


def boundary_components(side, edges):
    reverse = defaultdict(list)
    for v, ns in edges.items():
        for w in ns:
            reverse[w].append(v)
    visited = [set(), set()]
    for start, ns in edges.items():
        if not ns or start in visited[0]:
            continue
        component = [[], []]
        stack = [(0, start)]
        visited[0].add(start)
        while stack:
            s, v = stack.pop()
            component[s].append(v)
            adjacency = edges if s == 0 else reverse
            for w in adjacency[v]:
                if w not in visited[1 - s]:
                    visited[1 - s].add(w)
                    stack.append((1 - s, w))
        before, after = component
        leaf = any(len(edges[v]) == 1 for v in before) or any(len(reverse[v]) == 1 for v in after)
        # No need to materialize the huge forward neighborhood of a sum.
        def has_forward(value):
            if side == 0:
                degree = len(neighbors(1, value))
            else:
                degree = value // 2 - 1 + admissible_product(value - 1)
            return degree > len(reverse[value])
        uniform = len({has_forward(v) for v in after}) == 1
        yield before, after, leaf, uniform


def main(limit):
    for j, (side, edges) in enumerate(islice(layers(), limit)):
        count = sum(map(len, edges.values()))
        # The distance labels of neighbors differ by one.
        components = list(boundary_components(side, edges))
        stuck = [(a, b) for a, b, leaf, uniform in components if not leaf and uniform]
        print(f'layer {j}: {count} edges, {len(components)} components, {len(stuck)} immediate obstructions',
              flush=True)
        for a, b in stuck[:3]:
            print(f'  component: side {side}, {a!r}, {b!r}', flush=True)


if __name__ == '__main__':
    import sys
    main(int(sys.argv[1]))
