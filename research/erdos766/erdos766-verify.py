from fractions import Fraction
from itertools import combinations, permutations
import json
from pathlib import Path


def is_connected(n, edges):
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    reached = {0}
    stack = [0]
    while stack:
        for v in neighbors[stack.pop()] - reached:
            reached.add(v)
            stack.append(v)
    return len(reached) == n


def is_cycle(edges):
    vertices = sorted({v for edge in edges for v in edge})
    degree = {v: 0 for v in vertices}
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    index = {v: j for j, v in enumerate(vertices)}
    return all(d == 2 for d in degree.values()) and is_connected(
        len(vertices), [(index[u], index[v]) for u, v in edges])


def cubic_graphs(n):
    remaining = [3] * n
    edges = []

    def extend(u):
        if u == n:
            yield tuple(edges)
            return
        choices = [v for v in range(u + 1, n) if remaining[v]]
        count = remaining[u]
        for neighbors in combinations(choices, count):
            for v in neighbors:
                remaining[v] -= 1
                edges.append((u, v))
            yield from extend(u + 1)
            for _ in neighbors:
                edges.pop()
            for v in neighbors:
                remaining[v] += 1

    yield from extend(0)


def check_rank_five():
    instances = json.loads(Path(__file__).with_name('erdos766-weighted-cycles.json').read_text())
    n = 8
    bit = {e: 1 << i for i, e in enumerate(combinations(range(n), 2))}
    covered = set()
    for row in instances:
        edges = [tuple(e) for e in row['edges']]
        assert len(edges) == 12 and len(set(edges)) == 12
        assert all(e in bit for e in edges) and is_connected(n, edges)
        assert all(sum(v in e for e in edges) == 3 for v in range(n))
        loads = [Fraction(0)] * len(edges)
        total = Fraction(0)
        for weight, circuit in row['cycles']:
            weight = Fraction(weight)
            assert weight > 0 and len(set(circuit)) == len(circuit)
            assert all(0 <= i < len(edges) for i in circuit)
            assert is_cycle([edges[i] for i in circuit])
            total += weight
            for i in circuit:
                loads[i] += weight
        assert total == Fraction(row['weight']) and total >= Fraction(8, 3)
        assert max(loads) <= 1
        relabeled = {sum(bit[tuple(sorted((perm[u], perm[v])))] for u, v in edges)
                     for perm in permutations(range(n))}
        assert covered.isdisjoint(relabeled)
        covered.update(relabeled)

    visited = 0
    for edges in cubic_graphs(n):
        if is_connected(n, edges):
            assert sum(bit[e] for e in edges) in covered
            visited += 1
    assert len(instances) == 5 and visited == len(covered)
    print(f'Exact fractional cycle certificates cover all {visited} labeled connected cubic graphs on eight vertices.')


def has_biclique(s, a, b, omitted):
    return any(all((x, y) not in omitted for x in left for y in right)
               for left in combinations(range(a), s)
               for right in combinations(range(b), s))


def check_small_comparisons():
    s = 3
    for k in range(6, 11):
        balanced = k*k // 4
        threshold = balanced - k + 2*s
        for a in range(1, k//2 + 1):
            b = k - a
            if a*b < threshold:
                continue
            edges = [(x, y) for x in range(a) for y in range(b)]
            for absent in combinations(edges, a*b - threshold):
                assert has_biclique(s, a, b, set(absent))
        a, b = k//2, k-k//2
        matching = {(j, j) for j in range(k - 2*s + 1)}
        assert not has_biclique(s, a, b, matching)

    for a in range(1, 6):
        b = 10 - a
        q, r = divmod(13, b)
        smallest = (b-r)*q*(q-1)//2 + r*q*(q+1)//2
        assert smallest > a*(a-1)//2

    beta = {3: Fraction(2), 4: Fraction(9, 4), 5: Fraction(8, 3)}
    comparisons = {(k, k+t-2)
                   for d in (3, 4, 6) for t in beta
                   for k in range((d-1)*t+2, int(2*d*beta[t])+1)
                   if k+t-1 < 2*d*beta[t]}
    assert comparisons == {
        (8, 9), (9, 10), (10, 12), (11, 12), (12, 13), (13, 14), (14, 16),
        (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (17, 20), (22, 24),
        (23, 25), (27, 30),
    }
    assert all(k < l < k*k//4 for k, l in comparisons)
    print('Biclique thresholds, the C4 threshold at k=10, and the sixteen theta comparisons agree.')


if __name__ == '__main__':
    check_rank_five()
    check_small_comparisons()
