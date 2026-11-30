import argparse
from collections import Counter
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from functools import lru_cache
from hashlib import sha256

import gmpy2 as g


LOG = Context(prec=40)
DOWN = Context(prec=40, rounding=ROUND_FLOOR)
UP = Context(prec=40, rounding=ROUND_CEILING)


def candidate_exponents(d):
    rounded = LOG.log10(Decimal(d))
    low_log, high_log = LOG.next_minus(rounded), LOG.next_plus(rounded)
    lo = DOWN.divide(Decimal(d - 1), high_log)
    hi = UP.divide(Decimal(d), low_log)
    return range(int(lo.to_integral_value(rounding=ROUND_CEILING)),
                 int(hi.to_integral_value(rounding=ROUND_CEILING)))


@lru_cache(maxsize=128)
def modulus(k):
    return g.mpz(10) ** k


def digit_sum(digits):
    return sum(digits.encode('ascii')) - 48 * len(digits)


def verify(start, end, block):
    totals = Counter()
    transcript = sha256()
    if start == 1:
        print('fixed 1 1', flush=True)
    for d in range(max(2, start), end + 1):
        for s in candidate_exponents(d):
            if pow(d, s, 9) != s % 9:
                continue
            power = d
            zeroes = 0
            while power % 10 == 0:
                power //= 10
                zeroes += s
            if power == 1:
                if d not in (zeroes, zeroes + 1):
                    raise AssertionError('unexpected power of ten boundary')
                continue
            totals['mod9_candidates'] += 1
            transcript.update(f'{d} {s}\n'.encode('ascii'))
            take = ((s // 3 + 128 + 255) // 256) * 256
            if take < d - zeroes:
                suffix = g.digits(g.powmod(power, s, modulus(take)))
                if digit_sum(suffix) > s:
                    totals['suffix_rejection'] += 1
                    continue
            totals['full_checks'] += 1
            full = g.digits(g.mpz(power) ** s)
            if len(full) + zeroes == d and digit_sum(full) == s:
                totals['nontrivial_length_fixed'] += 1
                print('fixed', d, s, flush=True)
        if block and d % block == 0:
            print('through', d, dict(sorted(totals.items())), flush=True)
    print('range', start, end, flush=True)
    print('totals', dict(sorted(totals.items())), flush=True)
    print('mod9_sha256', transcript.hexdigest(), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('start', type=int)
    parser.add_argument('end', type=int)
    parser.add_argument('--block', type=int, default=100_000)
    args = parser.parse_args()
    if not 1 <= args.start <= args.end <= 10_000_000:
        parser.error('use 1 <= start <= end <= 10000000')
    verify(args.start, args.end, args.block)
