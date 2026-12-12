from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def constant(weights):
    best = Q(1)
    attaining = ()
    for size in range(3, len(weights) + 1):
        for indices in combinations(range(len(weights)), size):
            total = sum(weights[i] for i in indices)
            if 2 * max(weights[i] for i in indices) >= total:
                continue
            coefficient = sum(Q(weights[i], total - 2 * weights[i]) for i in indices)
            candidate = 1 + 1 / coefficient
            if candidate > best:
                best, attaining = candidate, indices
    return best, attaining


def dist(x, y):
    return max(abs(a - b) for a, b in zip(x, y))


def check_upper_bound(weights, expansion, centers, radii):
    least = tuple(max(Q(0), *(point[j] - expansion * r for point, r in zip(centers, radii)))
                  for j in range(len(weights)))
    assert sum(w * x for w, x in zip(weights, least)) <= 1
    assert all(dist(point, least) <= expansion * r for point, r in zip(centers, radii))


def check_sharpness(weights, expansion, indices):
    if not indices:
        return
    total = sum(weights[i] for i in indices)
    boundary = Q(1, total)
    scale = boundary / 2
    radii = [scale / (total - 2 * weights[i]) for i in indices]
    centers = [
        tuple(
            boundary + expansion * r if i == j else
            boundary - r + (expansion - 1) * radii[indices.index(j)] if j in indices else
            Q(0)
            for j in range(len(weights))
        )
        for i, r in zip(indices, radii)
    ]
    assert all(min(point) >= 0 for point in centers)
    assert all(sum(w * x for w, x in zip(weights, point)) == 1 for point in centers)
    for (x, r), (y, s) in combinations(zip(centers, radii), 2):
        assert dist(x, y) == r + s
    check_upper_bound(weights, expansion, centers, radii)
    below = (1 + expansion) / 2
    lower_sum = sum(weights[i] * (boundary + (expansion - below) * r)
                    for i, r in zip(indices, radii))
    assert lower_sum > 1


def check():
    fixtures = Q(4, 3), Q(3, 2), Q(8, 5), Q(5, 3)
    for dimension, expected in enumerate(fixtures, 3):
        assert constant((1,) * dimension)[0] == expected
    for dimension in range(1, 9):
        assert constant(tuple(2 ** i for i in range(dimension)))[0] == 1

    random = Random(435157)
    weights_tested = 0
    families_tested = 0
    sharp_witnesses = 0
    for dim in range(1, 6):
        for weights in product(range(1, 5), repeat=dim):
            expansion, indices = constant(weights)
            check_sharpness(weights, expansion, indices)
            sharp_witnesses += bool(indices)
            weights_tested += 1
            for _ in range(8):
                centers = []
                for _ in range(random.randrange(2, 9)):
                    numerators = [random.randrange(15) for _ in weights]
                    denominator = max(1, sum(w * k for w, k in zip(weights, numerators)))
                    centers.append(tuple(Q(k, denominator) for k in numerators))
                radii = [max(dist(x, y) for y in centers) / 2 for x in centers]
                assert all(dist(x, y) <= r + s
                           for (x, r), (y, s) in combinations(zip(centers, radii), 2))
                check_upper_bound(weights, expansion, centers, radii)
                families_tested += 1
    return weights_tested, sharp_witnesses, families_tested


if __name__ == '__main__':
    weights_total, sharp, families = check()
    print(f'{weights_total} weight tuples, {sharp} sharp witnesses, {families} ball families passed')
