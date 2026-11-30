from itertools import product
from math import gcd
from pathlib import Path


def check_small_prefix():
    limit = 121
    phi = [0] + [sum(gcd(n, j) == 1 for j in range(1, n + 1))
                 for n in range(1, limit + 1)]
    length = [0] * (limit + 1)
    chains = [[()]] + [[] for _ in range(limit)]
    best = 0
    composite_ends = []
    for n in range(1, limit + 1):
        eligible = [j for j in range(n) if phi[j] < phi[n]]
        prior = max(length[j] for j in eligible)
        length[n] = prior + 1
        chains[n] = [chain + (n,) for j in eligible if length[j] == prior for chain in chains[j]]
        best = max(best, length[n])
        if n > 1 and phi[n] != n - 1 and length[n] == best:
            composite_ends.append(n)
    assert composite_ends == [4, 9, 25, 121]

    small = [chain for n in range(1, 10) if length[n] == 4 for chain in chains[n]]
    fixed = tuple(n for n in range(11, 110) if phi[n] == n - 1 and n != 23)
    predicted = {prefix + fixed[:4] + (mid,) + fixed[4:] + (end,)
                 for prefix, mid, end in product(small, (23, 25), (113, 121))}
    actual = {chain for n in range(1, limit + 1) if length[n] == best for chain in chains[n]}
    assert best == 30 and len(small) == 14 and len(actual) == 56 and actual == predicted
    print('The four composite endpoints and all 56 optimum chains through 121 agree.')


def check_large_logs():
    root = Path(__file__).parent
    scan = (root / 'erdos49-scan-32.txt').read_text().splitlines()
    verify = (root / 'erdos49-verify-32.txt').read_text().splitlines()
    assert scan == verify
    last = scan[-1].split()
    assert last[:16] == [
        'through', '4294967295', 'lis', '203280221', 'primes', '203280221',
        'top', '4294967290', 'composite_top', '4', 'last_at', '121',
        'lowered_top', '2', 'last_lowered_at', '121',
    ]
    print('All checkpoint records match through 2^32-1.')


if __name__ == '__main__':
    check_small_prefix()
    check_large_logs()
