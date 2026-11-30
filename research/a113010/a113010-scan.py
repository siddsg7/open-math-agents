import argparse
from collections import Counter
from hashlib import sha256

import gmpy2 as g


def exponent_range(length, down, up):
    with down:
        log_low = g.log10(g.mpfr(length))
    with up:
        log_high = g.log10(g.mpfr(length))
        upper = int(g.ceil(g.mpfr(length) / log_low))
    with down:
        lower = int(g.ceil(g.mpfr(length - 1) / log_high))
    return range(max(lower, 1), upper)


def partial_digit_sum(base, exponent, discarded, count):
    bits = ((count + 32) * 10 + 2) // 3
    with g.context(precision=bits, round=g.RoundDown, trap_overflow=True):
        low_power = g.mpfr(base) ** exponent
        low_scale = g.mpfr(10) ** discarded
    with g.context(precision=bits, round=g.RoundUp, trap_overflow=True):
        high_power = g.mpfr(base) ** exponent
        high_scale = g.mpfr(10) ** discarded
        highest = g.floor(high_power / low_scale)
    with g.context(precision=bits, round=g.RoundDown, trap_overflow=True):
        lowest = g.floor(low_power / high_scale)
    if highest != lowest:
        return None
    return digit_sum(g.digits(lowest))


def digit_sum(digits):
    return sum(digits.encode('ascii')) - ord('0') * len(digits)


def scan(start, end, verify_full, block):
    counts = Counter()
    transcript = sha256()
    least_prefix_margin = None
    down = g.context(precision=100, round=g.RoundDown)
    up = g.context(precision=100, round=g.RoundUp)
    if start == 1:
        print('fixed 1 1', flush=True)
    for d in range(max(2, start), end + 1):
        for s in exponent_range(d, down, up):
            counts['length_candidates'] += 1
            if pow(d, s, 9) != s % 9:
                continue
            counts['mod9_candidates'] += 1
            transcript.update(f'{d} {s}\n'.encode('ascii'))
            base, zeros = d, 0
            while base % 10 == 0:
                base //= 10
                zeros += 1
            expected = d - zeros * s
            if base == 1:
                counts['power_of_ten'] += 1
                continue
            take = min(s // 4 + 64, expected)
            if not verify_full and take < expected:
                subtotal = partial_digit_sum(base, s, expected - take, take)
                if subtotal is not None and subtotal > s:
                    counts['prefix_rejection'] += 1
                    margin = subtotal - s
                    if least_prefix_margin is None or margin < least_prefix_margin[0]:
                        least_prefix_margin = margin, d, s, take, subtotal
                    continue
            counts['full_checks'] += 1
            digits = g.digits(g.mpz(base) ** s)
            if len(digits) == expected and digit_sum(digits) == s:
                counts['nontrivial_length_fixed'] += 1
                print('fixed', d, s, flush=True)
        if block and d % block == 0:
            print('through', d, dict(sorted(counts.items())), flush=True)
    print('range', start, end, flush=True)
    print('totals', dict(sorted(counts.items())), flush=True)
    print('least_prefix_margin', least_prefix_margin, flush=True)
    print('mod9_sha256', transcript.hexdigest(), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('start', type=int)
    parser.add_argument('end', type=int)
    parser.add_argument('--full', action='store_true')
    parser.add_argument('--block', type=int, default=100_000)
    args = parser.parse_args()
    if not 1 <= args.start <= args.end <= 10_000_000:
        parser.error('use 1 <= start <= end <= 10000000')
    scan(args.start, args.end, args.full, args.block)
