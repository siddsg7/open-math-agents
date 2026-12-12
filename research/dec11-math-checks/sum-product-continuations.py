"""Search shared protocols on finite boundaries of MO-358934."""
import json
import sys
from collections import Counter
from functools import lru_cache
from importlib import import_module
from itertools import islice

layer_model = import_module('sum-product-layers')


def continuation(first_side, forward_edges, limit, balanced=False):
    edges = [(u, v) for u, neighbors in sorted(forward_edges.items()) for v in neighbors]
    right_degrees = Counter(v for _, v in edges)
    if first_side == 0:
        affected = frozenset(v for v, deg in right_degrees.items()
                             if len(layer_model.neighbors(1, v)) > deg)
    else:
        affected = frozenset(v for v, deg in right_degrees.items()
                             if v // 2 - 1 + layer_model.admissible_product(v - 1) > deg)

    active_path = set()
    attempts = [0]
    decisions = {}

    @lru_cache(maxsize=45000)
    def search(side, possible, prior_difference):
        attempts[0] += 1
        if attempts[0] > limit:
            raise RuntimeError(f'visited more than {limit} states')
        key = (side, possible, prior_difference)
        if key in active_path:
            return None
        active_path.add(key)
        try:
            return dispatch(side, possible, prior_difference, key)
        finally:
            active_path.remove(key)

    def dispatch(side, possible, prior_difference, key):
        other = 1 - side
        degree = Counter(edges[e][side] for e in possible)
        known = {v for v, d in degree.items() if d == 1}
        if len(known) == len(degree):
            decisions[key] = ("K", {})
            return 1
        options = []
        if known:
            ignorant = tuple(e for e in possible if edges[e][side] not in known)
            changed = frozenset(edges[e][other] for e in possible if edges[e][side] in known)
            options.append(("N", (("ignore", ignorant, changed),)))

        anticipate = tuple(e for e in possible if edges[e][side] not in prior_difference)
        surprise = tuple(e for e in possible if edges[e][side] in prior_difference)
        if anticipate and surprise:
            options.append(("P", (
                ("anticipated", anticipate, frozenset(edges[e][other] for e in surprise)),
                ("surprised", surprise, frozenset(edges[e][other] for e in anticipate)))))
        if balanced:
            options.sort(key=lambda option: max(len(state) for _, state, _ in option[1]))
        for mode, branches in options:
            # Try the smaller state first to reject infeasible policies early.
            child_depths = []
            for _, state, changed in sorted(branches, key=lambda branch: len(branch[1])):
                result = search(other, state, changed)
                if result is None:
                    break
                child_depths.append(result)
            else:
                decisions[key] = (mode, {label: (other, state, changed)
                                         for label, state, changed in branches})
                return max(child_depths) + 1
        # If the previous truth was uniform in this state, its announcement
        # passes the turn and leaves the public graph intact.
        if not anticipate or not surprise:
            if any(d == 1 for d in Counter(edges[e][other] for e in possible).values()):
                result = search(other, possible, frozenset())
                if result is not None:
                    name = "anticipated" if anticipate else "surprised"
                    decisions[key] = ("P", {name: (other, possible, frozenset())})
                    return result + 1
        return None

    def certificate(key):
        mode, children = decisions[key]
        return [mode, {label: certificate(child) for label, child in children.items()}]

    initial = (1, tuple(range(len(edges))), affected)
    depth = search(*initial)
    return depth, attempts[0], certificate(initial) if depth is not None else None


def main(last_layer, cap, balanced):
    sys.setrecursionlimit(30000)
    for j, (side, edges) in enumerate(islice(layer_model.layers(), last_layer + 1)):
        try:
            depth, attempts, certificate = continuation(side, edges, cap, balanced)
            print(f'layer {j}: depth {depth}, search states {attempts}', flush=True)
            if certificate is not None and "certificate" in sys.argv[3:]:
                with open(f'generated-sum-product-layer-{j}.json', 'w') as output:
                    json.dump({'depth': depth, 'tree': certificate}, output, separators=(',', ':'))
        except RuntimeError as error:
            print(f'layer {j}: {error}', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), "balanced" in sys.argv[3:])
