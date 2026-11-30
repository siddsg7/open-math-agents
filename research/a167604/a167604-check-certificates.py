#!/usr/bin/env python3
"""Check Chua's least-prime choices using an exact integer prefix product."""

import argparse
import gzip
import math
from pathlib import Path


def primes_through(limit):
    composite = bytearray(limit + 1)
    for p in range(2, math.isqrt(limit) + 1):
        if not composite[p]:
            count = (limit - p * p) // p + 1
            composite[p * p : limit + 1 : p] = b"\x01" * count
    return [p for p in range(2, limit + 1) if not composite[p]]


def records(path):
    open_text = gzip.open if path.suffix == ".gz" else open
    with open_text(path, "rt") as stream:
        for line in stream:
            if line.strip() and not line.startswith("#"):
                yield tuple(map(int, line.split()))


def verify(rows):
    primes = primes_through(max(row[1] for row in rows))
    output = []
    used = set()
    product = 1
    first_unused = 0
    for n, p, *factors in rows:
        if n != len(output) + 1:
            raise ValueError(f"unexpected term index {n}")
        while primes[first_unused] in used:
            first_unused += 1
        for i in range(first_unused, len(primes)):
            candidate = primes[i]
            if candidate in used:
                continue
            if pow((-product) % candidate, (candidate - 1) // 2, candidate) == 1:
                break
        else:
            raise ValueError(f"no quadratic candidate at term {n}")
        if p != candidate:
            raise ValueError(f"term {n}: got {p}, least quadratic candidate is {candidate}")

        if len(set(factors)) != len(factors) or any(i < 0 or i >= len(output) for i in factors):
            raise ValueError(f"invalid divisor subset at term {n}")
        divisor = math.prod(output[i] for i in factors)
        if (divisor * divisor + product) % p != 0:
            raise ValueError(f"invalid divisor congruence at term {n}")
        output.append(p)
        used.add(p)
        product *= p

    # Exactly len(output) distinct primes have been used, so the next prime
    # suffices as a sentinel if none through max(output) is missing.
    missing = next((p for p in primes if p not in used), None)
    print(f"Verified {len(output)} least-prime choices and explicit divisor witnesses")
    print(f"Last term={output[-1]}, largest term={max(output)}, smallest missing through max={missing}")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path)
    parser.add_argument("--oeis-prefix", type=Path)
    args = parser.parse_args()
    output = verify(list(records(args.certificates)))
    if args.oeis_prefix:
        prefix = list(records(args.oeis_prefix))
        if any(n < 1 or n > len(output) or output[n - 1] != p for n, p in prefix):
            raise ValueError("published prefix mismatch")
        print(f"Matched {len(prefix)} published OEIS rows")


if __name__ == "__main__":
    main()
