"""Replay finite legal continuations for the sum-and-product game."""
from collections import defaultdict
from importlib import import_module
from itertools import islice
from math import isqrt
from pathlib import Path
import json

layer_model = import_module('sum-product-layers')


def cells(edges, side):
    by_observation = defaultdict(set)
    for edge in edges:
        by_observation[edge[side]].add(edge)
    return by_observation


def replay(node, current, side, before=None, first_removed=frozenset()):
    assert current
    present = cells(current, side)
    known = {edge for cell in present.values() if len(cell) == 1 for edge in cell}
    mode, branches = node
    if mode == 'K':
        assert not branches and known == current
        return 1, len(current)
    if mode == 'N':
        assert set(branches) == {'ignore'}
        ignored = current - known
        depth, solved = replay(branches['ignore'], ignored, 1 - side, current)
        return depth + 1, solved + len(known)
    assert mode == 'P'
    removed_observations = (first_removed if before is None else
                            {edge[side] for edge in before - current})
    surprise = {edge for edge in current if edge[side] in removed_observations}
    truth = {'anticipated': current - surprise, 'surprised': surprise}
    assert set(branches) == {label for label, eligible in truth.items() if eligible}
    results = [replay(branches[label], eligible, 1 - side, current)
               for label, eligible in truth.items() if eligible]
    return 1 + max(depth for depth, _ in results), sum(solved for _, solved in results)


def all_prior_edges(new_side, current_right):
    for value in current_right:
        if new_side == 1:
            for a in range(1, isqrt(value) + 1):
                if (value % a == 0 and a + value // a >= 6 and value >= 8 and
                    (a != 1 or any(value % i == 0 for i in range(2, isqrt(value) + 1)))):
                    yield a + value // a, value
        else:
            for a in range(1, value // 2 + 1):
                product = a * (value - a)
                if product >= 8 and (a != 1 or any(product % i == 0 for i in range(2, isqrt(product) + 1))):
                    yield product, value


def main():
    prev_vertices = [set(), set()]
    for j, (side, forward) in enumerate(islice(layer_model.layers(), 8)):
        current = {(u, v) for u, ns in forward.items() for v in ns}
        prev_vertices[side].update(forward)
        right = {v for _, v in current}
        # Vertices on prior layers were erased by the positive retrospectives.
        for u, v in current:
            total, product = (u, v) if side == 0 else (v, u)
            delta = total * total - 4 * product
            assert total >= 6 and product >= 8 and delta >= 0
            root = isqrt(delta)
            assert root * root == delta and (total - root) % 2 == 0
            a = (total - root) // 2
            assert a >= 1 and (a >= 2 or any(product % i == 0 for i in range(2, isqrt(product) + 1)))
        affected = {v for v in right if any(
            edge[0] not in prev_vertices[side]
            for edge in all_prior_edges(1 - side, [v])
        )}
        source = Path(__file__).with_name(f'sum-product-layer-{j}.json')
        certificate = json.loads(source.read_text())
        depth, count = replay(certificate['tree'], current, 1, first_removed=affected)
        assert (depth, count) == (certificate['depth'], len(current))
        print(f'layer {j}: verified {count} worlds, deadline {depth}', flush=True)


if __name__ == '__main__':
    main()
