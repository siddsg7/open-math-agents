import json
from itertools import combinations
from math import comb
from pathlib import Path


def check_cycle_types():
    expected = {
        2: {(15, 2, (8,)), (16, 0, ())},
        3: {(10, 2, (5,))},
        5: {(6, 2, (3,))},
        7: {(4, 4, (2,))},
        11: {(2, 10, (1,))},
        13: {(2, 6, (1,))},
        17: {(1, 15, (1,))},
    }
    for p, survivors in expected.items():
        actual = set()
        for cycles in range(1, 32 // p + 1):
            fixed = 32 - p * cycles
            complements = tuple(cycles - j for j in range(cycles + 1)
                                if 0 <= 15 - p*j <= fixed)
            if len(complements) <= 1:
                actual.add((cycles, fixed, complements))
        assert actual == survivors, (p, actual)
    for p, total_fixed, fixed_colors in [(11, 10, 6), (13, 6, 4)]:
        remaining_fixed = total_fixed - (14 - p)
        assert remaining_fixed == 18 - p and remaining_fixed % 2 == 1
        assert fixed_colors > 0
    assert (2**16 - comb(16, 8)) == 17 * 3098
    assert (2**15 - comb(15, 7)) == 17 * 1549
    print('Cycle types and involution counts verified.')


def check_boundary_coloring():
    fixture = Path(__file__).with_name('erdos835-starters.json')
    starters = json.loads(fixture.read_text())
    all_edges = set(combinations(range(1, 17), 2))
    seen_edges = set()
    assert len(starters) == 15
    for starter in starters:
        assert sorted(a for edge in starter for a in edge) == list(range(1, 17))
        differences = []
        for a, b in starter:
            edge = tuple(sorted((a, b)))
            assert edge in all_edges and edge not in seen_edges
            seen_edges.add(edge)
            delta = (a - b) % 17
            differences.append(min(delta, 17 - delta))
        assert sorted(differences) == list(range(1, 9))
    assert seen_edges == all_edges

    moving = (1 << 17) - 1
    whole = (1 << 32) - 1
    fixed = whole ^ moving
    color = {fixed | (1 << x): x for x in range(17)}
    for i, starter in enumerate(starters):
        fixed_base = fixed ^ (1 << (17 + i))
        for translation in range(17):
            for a, b in starter:
                moving_edge = (1 << ((a + translation) % 17)) | (1 << ((b + translation) % 17))
                mask = fixed_base | moving_edge
                assert mask not in color
                color[mask] = translation
    for mask, c in tuple(color.items()):
        assert mask ^ whole not in color
        color[mask ^ whole] = c
    assert len(color) == 4114

    edges = 0
    for mask, c in color.items():
        shifted = (mask & fixed) | ((mask << 1) & moving) | ((mask >> 16) & 1)
        assert color[shifted] == (c + 1) % 17
        points = [1 << d for d in range(32)]
        present = [p for p in points if p & mask]
        absent = [p for p in points if not p & mask]
        for outgoing in present:
            for incoming in absent:
                neighbor = mask ^ outgoing ^ incoming
                if neighbor > mask and neighbor in color:
                    assert color[neighbor] != c
                    edges += 1
    assert edges == 98192
    print(f'Equivariant boundary coloring verified on {len(color)} vertices and {edges} edges.')


if __name__ == '__main__':
    check_cycle_types()
    check_boundary_coloring()
