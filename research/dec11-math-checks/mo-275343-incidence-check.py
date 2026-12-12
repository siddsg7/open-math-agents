from collections import Counter
from itertools import combinations, permutations


def determinant(matrix):
    n = len(matrix)
    if n == 0:
        return 1
    work = [list(row) for row in matrix]
    sign = 1
    den = 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if work[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            work[k], work[pivot_row] = work[pivot_row], work[k]
            sign = -sign
        pivot = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                outcome, remainder = divmod(pivot * work[i][j] - work[i][k] * work[k][j], den)
                assert remainder == 0
                work[i][j] = outcome
            work[i][k] = 0
        den = pivot
    return sign * work[-1][-1]


def expected_det(n, edges):
    adjacency = [set() for _ in range(n)]
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    colors = {}
    components = 0
    for vertex in range(n):
        if vertex in colors:
            continue
        colors[vertex] = False
        queue = [vertex]
        odd_cycle = False
        while queue:
            a = queue.pop()
            for b in adjacency[a]:
                if b not in colors:
                    colors[b] = not colors[a]
                    queue.append(b)
                elif colors[b] == colors[a]:
                    odd_cycle = True
        if not odd_cycle:
            return 0
        components += 1
    return 2 ** components


def check_graphs():
    answers = Counter()
    for n in range(1, 7):
        for edges in combinations(tuple(combinations(range(n), 2)), n):
            matrix = [[int(v in pair) for pair in edges] for v in range(n)]
            d = abs(determinant(matrix))
            assert d == expected_det(n, edges)
            answers[d] += 1
    return answers


def gram(matrix):
    return tuple(tuple(sum(x * y for x, y in zip(a, b)) for b in matrix) for a in matrix)


def check_gram_example():
    matrix = (
        (1, 1, 0, 0, 1, 0),
        (0, 0, 1, 1, 1, 0),
        (1, 0, 1, 0, 0, 1),
        (0, 1, 0, 1, 0, 1),
        (1, 0, 0, 1, 0, 0),
        (0, 1, 1, 0, 0, 0),
    )
    assert determinant(matrix) == -8
    switched = tuple(matrix[i ^ 1] for i in range(6))
    assert gram(switched) == gram(matrix)
    assert all(tuple(tuple(row[j] for j in p) for row in matrix) != switched
               for p in permutations(range(6)))
    return determinant(matrix)


if __name__ == '__main__':
    answers = check_graphs()
    print(f'{sum(answers.values())} square graph incidence matrices checked: {sorted(answers.items())}')
    print(f'Gram counterexample determinant {check_gram_example()}, checked 720 column permutations')
