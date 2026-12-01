#!/usr/bin/env python3
"""Check explicit squarefree-sumset witnesses, including diagonal sums."""
import argparse
import json
from math import isqrt
from pathlib import Path


def verify(records):
    bound = 2 * max(record["maximum"] for record in records)
    prime = bytearray([1]) * (bound + 1)
    prime[0] = prime[1] = 0
    for p in range(2, isqrt(bound) + 1):
        if prime[p]:
            for composite in range(p*p, bound + 1, p):
                prime[composite] = 0
    squarefree = bytearray([1]) * (bound + 1)
    for p in range(2, isqrt(bound) + 1):
        if prime[p]:
            for multiple in range(p*p, bound + 1, p*p):
                squarefree[multiple] = 0
    total = 0
    for record in records:
        values = record["set"]
        assert len(values) == record["size"]
        assert values == sorted(set(values)) and values[0] >= 1
        assert values[-1] == record["maximum"]
        for index, a in enumerate(values):
            for b in values[index:]:
                value = a+b
                assert squarefree[value]
                assert all(value % (d*d) for d in range(2, isqrt(value) + 1))
                total += 1
    print(f"Checked {len(records)} witnesses and {total} sums by two methods.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path)
    args = parser.parse_args()
    verify(json.loads(args.certificates.read_text()))
