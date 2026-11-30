#!/usr/bin/env python3
"""Find opposite-parity witnesses for absolute outer prime-gap differences."""

import argparse
import array
import csv
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=Path, help="ordered native-endian uint64 prime list")
    parser.add_argument("witnesses", type=Path)
    args = parser.parse_args()

    primes = array.array("Q")
    size = args.primes.stat().st_size
    if size % primes.itemsize:
        raise ValueError("partial prime record")
    with args.primes.open("rb") as stream:
        primes.fromfile(stream, size // primes.itemsize)
    values = memoryview(primes)
    if len(values) < 4 or values[0] < 3 or any(a >= b for a, b in zip(values, values[1:])):
        raise ValueError("expected an increasing list of at least four odd primes")

    # An unknown global rank shifts all local rankings by the same amount.
    # Two witnesses of opposite local parity therefore include one valid start.
    occurrences = ({}, {})
    for i, (p, q, r, s) in enumerate(zip(values, values[1:], values[2:], values[3:])):
        difference = abs((s - r) - (q - p))
        if difference % 2:
            raise ValueError(f"odd difference at local index {i}")
        occurrences[i % 2].setdefault(difference, (i, p, q, r, s))

    both = occurrences[0].keys() & occurrences[1].keys()
    if not both:
        raise ValueError("the list has no opposite-parity witness pair")
    first_missing = next(d for d in range(0, max(both) + 3, 2) if d not in both)
    with args.witnesses.open("w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("difference", "even_local_start", "p0", "q0", "r0", "s0",
                         "odd_local_start", "p1", "q1", "r1", "s1"))
        for d in sorted(both):
            writer.writerow((d, *occurrences[0][d], *occurrences[1][d]))

    print(f"Primes={len(primes)}. Witnesses with both starting parities={len(both)}.")
    print(f"All even values from 0 through {first_missing - 2}. First gap={first_missing}.")
    print(f"Largest even value witnessed in both parities={max(both)}.")


if __name__ == "__main__":
    main()
