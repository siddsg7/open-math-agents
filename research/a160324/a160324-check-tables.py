#!/usr/bin/env python3
"""Compare counts and first attainments against both published OEIS tables."""

import argparse
import mmap
import struct
from pathlib import Path


def rows(path):
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            yield tuple(map(int, line.split()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", type=Path)
    parser.add_argument("first", type=Path)
    parser.add_argument("oeis_terms", type=Path)
    parser.add_argument("oeis_first", type=Path)
    parser.add_argument("extension", type=Path)
    args = parser.parse_args()
    first = dict(rows(args.first))
    with args.terms.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as terms:
        def value(n):
            return struct.unpack_from("=I", terms, n * 4)[0]

        old_terms = list(rows(args.oeis_terms))
        for n, expected in old_terms:
            if value(n) != expected:
                raise ValueError(f"A160324 mismatch at n={n}")
        if first.get(1) == 0:
            # A165141 asks for the first positive index. The conjecture allows zero.
            first[1] = next(n for n in range(1, len(terms) // 4) if value(n) == 1)
    old_first = list(rows(args.oeis_first))
    for k, expected in old_first:
        if first.get(k) != expected:
            raise ValueError(f"A165141 mismatch at k={k}")
    last_published = old_first[-1][0]
    missing = next(k for k in range(1, max(first) + 2) if k not in first)
    args.extension.write_text("".join(f"{k} {first[k]}\n" for k in range(last_published + 1, missing)))
    print(f"Matched {len(old_terms)} A160324 entries and {len(old_first)} positive first attainments")
    print(f"First unobserved positive count: {missing}")
    last_index, count = max((first[k], k) for k in range(1, missing))
    print(f"Last first occurrence in the consecutive range: a({last_index})={count}")
    for k in (5001, 6000, 7000, 7500, missing - 1, missing + 1, max(first)):
        if k in first:
            print(f"a({first[k]})={k}")


if __name__ == "__main__":
    main()
